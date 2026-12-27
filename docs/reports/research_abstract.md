# Scalable Real-Time SQL Workload Monitoring and Anomaly Detection Using Apache Kafka, Apache Spark and Lakehouse Architecture

## Abstract

The increasing volume and complexity of SQL workloads present challenges in database performance monitoring, operational reliability and data governance. Inefficient queries, abnormal execution patterns and unsafe database operations can negatively impact application performance and infrastructure utilization.

This study proposes SQL Sentinel, a hybrid data engineering platform integrating batch processing, real-time event streaming, statistical anomaly detection and rule-based SQL governance. The architecture utilizes MySQL, Apache Kafka, Apache Spark, Hadoop HDFS, AWS S3 and Databricks Lakehouse technologies. SQL execution telemetry is analyzed using Z-score-based anomaly detection and Abstract Syntax Tree-based SQL parsing.

The experimental implementation uses a relational business database containing approximately 2.81 million records and an analytical workload comprising 11,013 measured and synthetic SQL query records. Statistical analysis identified 292 anomalies among 10,482 evaluated queries. Preliminary streaming experiments demonstrated a reduction in average event processing latency from 21.132 seconds to 5.44 seconds under the tested configurations.

The results demonstrate the functional feasibility of integrating SQL monitoring, governance and optimization within a hybrid data engineering platform. Further research involving larger workloads, independent anomaly ground truth and comparative evaluation is required to establish scalability, detection accuracy and generalizable performance improvements.

**Keywords:** Big Data, SQL Optimization, Apache Kafka, Apache Spark, Anomaly Detection, Lakehouse Architecture, Data Governance, Real-Time Analytics.
