# Day 17–18: Real-Time SQL Streaming Analytics

## Objective
Build a real-time SQL workload monitoring pipeline using Apache Kafka, Spark Structured Streaming and Hadoop HDFS.

## Technologies Used
- Python
- MySQL
- Apache Kafka
- PySpark 4.0.0
- Hadoop HDFS
- Apache Parquet
- Docker

## Implementation
- Captured live SQL execution events.
- Consumed Kafka messages using Spark Structured Streaming.
- Parsed JSON and applied data quality rules.
- Implemented event deduplication using a 10-minute watermark.
- Calculated real-time performance metrics.
- Stored events, metrics and checkpoints in HDFS.
- Optimized Spark shuffle partitions.
- Tested checkpoint recovery.

## Benchmark Results

| Metric | Before | After |
|---|---:|---:|
| Shuffle partitions | 200 (assumed default) | 3 |
| Queries processed | 5 | 5 |
| Average streaming latency | 21.13 sec | 5.44 sec |
| Failed queries | 0 | 0 |
| Slow queries | 0 | 0 |

Observed latency reduction: approximately 74.25%.

## Validation Results

| Test | Result |
|---|---|
| Measured Started events | 6 |
| Measured Completed events | 6 |
| Synthetic test events retained | 1 |
| Total stored events | 13 |
| Duplicate event IDs | 0 |
| HDFS persistent storage | PASS |
| Checkpoint recovery | PASS |

## Limitations
- Benchmark conducted using five queries per configuration.
- Streaming latency excludes final storage completion time.
- Deduplication is bounded by the watermark.
- Invalid events are filtered rather than quarantined.
- Streaming and Databricks batch pipelines are not yet integrated.
- Exactly-once delivery across both output sinks is not guaranteed.

## Learning Outcomes
- Real-time data processing
- Spark micro-batch architecture
- Stateful streaming
- Watermarking and deduplication
- Checkpoint-based fault recovery
- HDFS storage
- Spark performance tuning

## Final Status
Day 17–18 completed.
