from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder \
    .appName("SQL Sentinel Streaming") \
    .master("local[2]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")
spark.conf.set("spark.sql.session.timeZone", "UTC")
spark.conf.set("spark.sql.shuffle.partitions", "3")
# Read Kafka
df = spark.readStream.format("kafka") \
    .option("kafka.bootstrap.servers", "127.0.0.1:9092") \
    .option("subscribe", "sql_query_events") \
    .option("startingOffsets", "latest") \
    .load()

# Telemetry schema
schema = """
event_id STRING,
query_id STRING,
event_type STRING,
event_time TIMESTAMP,
user_id LONG,
database_name STRING,
query_type STRING,
duration_ms DOUBLE,
event_payload STRUCT<
    rows_returned: LONG,
    status: STRING,
    error_message: STRING
>,
data_source STRING
"""

# Parse JSON
events = df.select(
    F.from_json(F.col("value").cast("string"), schema).alias("data")
).select("data.*")

# Data quality validation
clean = events.filter(
    (F.trim("event_id") != "") &
    (F.trim("query_id") != "") &
    F.col("event_time").isNotNull() &
    F.col("data_source").isin("Measured", "Synthetic") &
    (
        ((F.col("event_type") == "Started") &
         F.col("duration_ms").isNull()) |
        (F.col("event_type").isin("Completed", "Failed", "Cancelled") &
         F.col("duration_ms").between(0, 1.7976931348623157e308))
    )
)

# Deduplication
unique_events = clean \
    .withWatermark("event_time", "10 minutes") \
    .dropDuplicatesWithinWatermark(["event_id"])

# Streaming latency
stream = unique_events.withColumn(
    "latency_sec",
    F.current_timestamp().cast("double") -
    F.col("event_time").cast("double")
)

# Process each micro-batch
def process_batch(batch, batch_id):
    batch.persist()

    try:
        if batch.isEmpty():
            return

        metrics = batch.filter(
            F.col("event_type") != "Started"
        ).groupBy("data_source").agg(
            F.count("*").alias("total_queries"),
            F.round(F.avg("duration_ms"), 2).alias("avg_ms"),
            F.percentile_approx("duration_ms", 0.95).alias("p95_ms"),
            F.sum((F.col("duration_ms") > 5000).cast("int")).alias("slow_queries"),
            F.sum((F.col("event_type") == "Failed").cast("int")).alias("failed_queries"),
            F.round(F.avg("latency_sec"), 2).alias("avg_latency_sec")
        )

        metrics.show(truncate=False)

        batch.write.mode("overwrite").parquet(
            f"data/processed/streaming_v3/events/batch_{batch_id}"
        )

        metrics.write.mode("overwrite").parquet(
            f"data/processed/streaming_v3/metrics/batch_{batch_id}"
        )

    finally:
        batch.unpersist()

# Start streaming
query = stream.writeStream \
    .foreachBatch(process_batch) \
    .option("checkpointLocation", "checkpoints/sql_stream_v3") \
    .trigger(processingTime="5 seconds") \
    .start()

query.awaitTermination()
