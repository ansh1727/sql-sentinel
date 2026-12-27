# SQL Sentinel

## Big Data-Powered SQL Performance, Reliability and Governance Platform

**Developed by:** Ansh Pathak

## 1. Introduction

SQL Sentinel is an experimental data engineering platform for SQL workload monitoring, performance analytics, governance analysis and statistical anomaly detection.

## 2. Project Objectives

- Collect SQL execution telemetry.
- Implement batch and streaming data pipelines.
- Monitor SQL execution performance.
- Detect abnormal query behavior.
- Identify potentially unsafe SQL operations.
- Generate and validate optimization recommendations.
- Implement automated testing and workflow orchestration.

## 3. Dataset Design

The relational business database consists of five master tables and five transaction tables.

| Dataset | Records |
|---|---:|
| Customers | 50,000 |
| Suppliers | 500 |
| Departments | 20 |
| Products | 10,000 |
| Employees | 1,000 |
| Orders | 500,000 |
| Order Items | 1,500,000 |
| Payments | 600,000 |
| Refunds | 50,000 |
| Inventory | 100,000 |
| Total | 2,811,520 |

Additional datasets contain SQL query logs, query events, execution plans and database metadata.

## 4. System Architecture

The platform implements independent batch and streaming processing pipelines.

### Batch Pipeline

MySQL → Python → Airflow → AWS S3 → Manual Transfer → Databricks → Analytics Snapshots.

### Streaming Pipeline

MySQL Query Events → Kafka → Spark Structured Streaming → Hadoop HDFS → Benchmark Reports.

### Presentation Layer

Exported analytical reports are consumed by a Streamlit dashboard.

## 5. Data Processing

### Bronze Layer

Raw telemetry and database metadata ingestion.

### Silver Layer

Data cleaning, schema validation, deduplication, incremental processing, SQL parsing and statistical analysis.

### Gold Layer

Business KPIs, database health metrics, governance summaries, anomaly reports, workload analysis and optimization summaries.

## 6. SQL Intelligence Engine

### Performance Monitoring

Tracks execution duration, P95 latency, query failures and slow query counts.

### Governance Analysis

Uses SQLGlot Abstract Syntax Tree parsing to identify potentially unsafe SQL operations.

### Anomaly Detection

Uses Z-score analysis with comparable query fingerprints and separate measured and synthetic baselines.

### Query Optimization

Provides rule-based recommendations and validates supported query rewrites using result equivalence checks.

## 7. Streaming Implementation

- Apache Kafka event transportation.
- Spark Structured Streaming.
- Five-second processing trigger.
- Ten-minute event-time watermark.
- Stateful event deduplication.
- Persistent HDFS checkpoints.
- Parquet output storage.

## 8. Workflow Orchestration

Apache Airflow orchestrates telemetry collection, data validation, AWS S3 ingestion and file integrity verification.

The DAG supports daily scheduling, retries and task dependency management. Manual end-to-end execution was verified successfully.

## 9. Dashboard

The Streamlit dashboard contains six modules:

- Overview.
- Performance.
- Governance.
- Anomalies.
- Optimization.
- Pipeline monitoring.

The dashboard supports measured and synthetic workload filtering for applicable reports.

## 10. Testing and Continuous Integration

Eight automated Pytest tests validate snapshot data quality, query reconciliation, dashboard execution and filtering.

GitHub Actions executes the tests automatically on code changes.

## 11. Experimental Results

| Metric | Result |
|---|---:|
| Business records | 2,811,520 |
| Gold-layer queries | 11,013 |
| Measured queries | 13 |
| Synthetic queries | 11,000 |
| Slow queries | 333 |
| Detected anomalies | 292 |
| Anomaly detection rate | 2.79% |
| Baseline streaming latency | 21.132 seconds |
| Optimized streaming latency | 5.44 seconds |
| Observed latency reduction | 74.26% |
| Spark filtering time reduction | 29.47% |
| Successful Airflow tasks | 4/4 |
| Automated tests passed | 8/8 |

## 12. Security and Governance

- Read-only MySQL telemetry access.
- IAM-based AWS access control.
- Private S3 bucket.
- Environment-based credential management.
- SQL risk classification.
- Query result equivalence validation.

## 13. Limitations

- Predominantly synthetic telemetry.
- Limited measured workload.
- Manual S3-to-Databricks transfer.
- Snapshot-based dashboard.
- Independent batch and streaming pipelines.
- Small experimental benchmark samples.
- No independent anomaly ground truth.
- No automated production deployment.

## 14. Future Scope

- Multi-database integration.
- Automated cloud ingestion.
- Unified streaming and batch Lakehouse.
- Machine learning-based anomaly detection.
- LLM-powered SQL recommendations.
- Live dashboards and alerts.
- Production-grade infrastructure.

## 15. Conclusion

SQL Sentinel demonstrates the practical integration of relational databases, distributed processing, cloud storage, event streaming, SQL intelligence, workflow orchestration and automated testing within a functional data engineering prototype.

The preliminary experimental results provide a foundation for further research into SQL workload monitoring and optimization.
