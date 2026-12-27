# SQL Sentinel — Technology Stack

## Data Generation
Python, NumPy, Pandas and Faker.

## Database
MySQL, SQL and MySQL Connector.

## Cloud Infrastructure
AWS S3 and IAM.

## Big Data Processing
Apache Spark, PySpark, Databricks, Delta Lake and Hadoop HDFS.

## Data Governance and Intelligence
Unity Catalog, SQLGlot, statistical anomaly detection and rule-based optimization.

## Streaming and Orchestration
Apache Kafka, Spark Structured Streaming and Apache Airflow.

## Dashboard
Streamlit and Plotly.

## DevOps and Testing
Docker, Git, GitHub, Pytest, GitHub Actions and shell commands.

## Processing Workflow
1. Generate synthetic business datasets.
2. Load relational datasets into MySQL.
3. Execute SQL workloads and collect telemetry.
4. Ingest batch telemetry into AWS S3.
5. Process data through Databricks Bronze, Silver and Gold layers.
6. Analyze query performance, governance and anomalies.
7. Process real-time events through Kafka and Spark.
8. Store streaming outputs and checkpoints in HDFS.
9. Visualize exported analytics through Streamlit.
10. Validate dashboard functionality through automated tests and CI.

## Implementation Scope
The platform implements separate batch and streaming pipelines. The dashboard consumes exported analytics snapshots. Direct S3-to-Databricks automation, live dashboard integration and continuous deployment remain future enhancements.
