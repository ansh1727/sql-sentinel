# 🛡️ SQL Sentinel

### Big Data-Powered SQL Performance, Reliability and Governance Platform

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white)
![Databricks](https://img.shields.io/badge/Databricks-FF3621?logo=databricks&logoColor=white)
![Spark](https://img.shields.io/badge/Apache_Spark-E25A1C?logo=apachespark&logoColor=white)
![Kafka](https://img.shields.io/badge/Apache_Kafka-231F20?logo=apachekafka&logoColor=white)
![Airflow](https://img.shields.io/badge/Apache_Airflow-017CEE?logo=apacheairflow&logoColor=white)
![AWS](https://img.shields.io/badge/AWS_S3-569A31)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![CI](https://github.com/ansh1727/sql-sentinel/actions/workflows/ci.yml/badge.svg)

## Project Overview

SQL Sentinel is a data engineering platform designed to monitor SQL workloads, identify performance anomalies, detect governance risks and provide query optimization recommendations.

The platform combines batch processing, real-time event processing, cloud storage, Lakehouse architecture and automated testing.

## Business Problem

Organizations execute large volumes of SQL queries across their databases. Inefficient queries, unexpected failures and unsafe database operations can negatively impact application performance, operational reliability and infrastructure costs.

SQL Sentinel addresses these challenges through centralized SQL telemetry collection, processing and analytics.

## Key Features

- SQL workload monitoring.
- Query execution plan collection.
- Hybrid batch and streaming pipelines.
- Statistical anomaly detection.
- AST-based SQL governance analysis.
- Rule-based query optimization.
- Incremental Delta Lake processing.
- Streaming event deduplication.
- Automated batch orchestration.
- Interactive six-module analytics dashboard.
- Automated testing and continuous integration.

## System Architecture

```mermaid
flowchart TD
    A[MySQL] --> B[Python Telemetry Engine]

    B --> C[Airflow Batch Workflow]
    C --> D[Data Validation]
    D --> E[AWS S3]
    E -->|Manual Transfer| F[Databricks Bronze]
    F --> G[Silver Data Quality]
    G --> H[SQL Intelligence Engine]
    H --> I[Gold Analytics]

    B --> J[Kafka]
    J --> K[Spark Structured Streaming]
    K --> L[Validation and Deduplication]
    L --> M[Hadoop HDFS]
    M --> N[Streaming Benchmarks]

    I -->|CSV Snapshots| O[Streamlit Dashboard]
    N -->|Benchmark CSV| O

    P[GitHub Actions] --> Q[Pytest]
    Q -.-> O
```

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python, SQL |
| Data Generation | Faker, NumPy, Pandas |
| Database | MySQL |
| Cloud | AWS S3, IAM |
| Big Data | Apache Spark, PySpark, Hadoop HDFS |
| Lakehouse | Databricks, Delta Lake, Unity Catalog |
| Streaming | Apache Kafka, Spark Structured Streaming |
| Orchestration | Apache Airflow |
| SQL Intelligence | SQLGlot, Z-score, rule-based analysis |
| Visualization | Streamlit, Plotly |
| Infrastructure | Docker |
| Testing | Pytest |
| DevOps | Git, GitHub, GitHub Actions |

## Project Results

| Metric | Result |
|---|---:|
| Business database records | 2,811,520 |
| Relational database tables | 10 |
| Validated batch telemetry records | 30,052 |
| Gold-layer query records | 11,013 |
| Measured query records | 13 |
| Synthetic query records | 11,000 |
| Slow queries | 333 |
| Detected anomalies | 292 |
| Evaluated queries | 10,482 |
| Anomaly detection rate | 2.79% |
| Successful Airflow tasks | 4/4 |
| Automated tests passed | 8/8 |
| Dashboard modules | 6 |

## Performance Benchmarking

| Experiment | Baseline | Optimized | Observed Reduction |
|---|---:|---:|---:|
| Streaming latency | 21.132 s | 5.44 s | 74.26% |
| Spark filtering | 0.5497 s | 0.3877 s | 29.47% |

These results represent preliminary experiments conducted under specific configurations. Streaming experiments used five queries per configuration and do not establish production-scale performance.

## Dashboard

### Overview

![Overview](docs/screenshots/overview.png)

### SQL Performance

![Performance](docs/screenshots/performance.png)

### Governance

![Governance](docs/screenshots/governance.png)

### Anomaly Detection

![Anomalies](docs/screenshots/anomalies.png)

### SQL Optimization

![Optimization](docs/screenshots/optimization.png)

### Pipeline Monitoring

![Pipeline](docs/screenshots/pipeline.png)

## Data Engineering Architecture

### Bronze Layer

Raw SQL query logs, query events, execution plans and database metadata.

### Silver Layer

Data cleaning, schema validation, deduplication, incremental processing, SQL parsing, governance analysis and anomaly detection.

### Gold Layer

Business KPIs, workload summaries, database health metrics, optimization reports and pipeline monitoring.

## SQL Intelligence Engine

### Statistical Anomaly Detection

Uses Z-score analysis to identify unusually slow query executions within comparable workload groups.

### SQL Governance

Uses Abstract Syntax Tree parsing to identify potentially unsafe SQL operations and sensitive column access.

### Query Optimization

Generates rule-based optimization recommendations and validates supported query rewrites using result equivalence checks.

## Apache Airflow Pipeline

```text
collect_telemetry
        |
validate_telemetry
        |
upload_to_s3
        |
validate_s3
```

- Daily schedule.
- Automatic retries.
- Task dependency management.
- Data validation before ingestion.
- S3 file integrity verification.

![Airflow](docs/screenshots/airflow.png)

## Repository Structure

```text
sql-sentinel/
├── airflow/
├── aws/
├── config/
├── dashboard/
├── data/
├── docker/
├── docs/
│   ├── architecture/
│   ├── diagrams/
│   ├── reports/
│   └── screenshots/
├── kafka/
├── notebooks/
│   ├── foundation/
│   ├── bronze/
│   ├── silver/
│   └── gold/
├── sql/
├── src/
│   ├── generation/
│   ├── ingestion/
│   ├── processing/
│   ├── streaming/
│   ├── validation/
│   └── analysis/
├── tests/
├── .github/workflows/
├── .env.example
├── requirements.txt
└── README.md
```

## Getting Started

### Clone the Repository

```bash
git clone https://github.com/ansh1727/sql-sentinel.git
cd sql-sentinel
```

### Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Dashboard Dependencies

```bash
pip install -r dashboard/requirements.txt
```

### Run the Dashboard

```bash
python -m streamlit run dashboard/app.py
```

Open http://localhost:8501.

The dashboard uses exported analytics snapshots and can run without connecting to the complete data infrastructure.

Full pipeline execution requires separate MySQL, AWS, Databricks, Kafka, Spark, Hadoop and Airflow configuration.

## Automated Testing

```bash
python -m pytest tests/test_dashboard.py -v
```

GitHub Actions automatically executes dashboard tests on pushes and pull requests to the main branch.

![CI](docs/screenshots/ci.png)

## Research Focus

**Scalable Real-Time SQL Workload Monitoring and Anomaly Detection Using Apache Kafka, Apache Spark and Lakehouse Architecture**

The project explores:

- Hybrid data processing architectures.
- Streaming latency optimization.
- Statistical anomaly detection.
- SQL governance and optimization.
- Incremental processing and data reliability.

Academic novelty and production-scale performance require further evaluation.

## Documentation

- [System Architecture](docs/architecture/final_architecture.md)
- [Technology Stack](docs/architecture/technology_stack.md)
- [Research Methodology](docs/reports/research_methodology.md)
- [Performance Benchmark Report](docs/reports/final_benchmark_report.md)
- [Limitations and Future Scope](docs/reports/limitations_future_scope.md)
- [Airflow Implementation](docs/reports/day_19_airflow.md)
- [Dashboard and CI](docs/reports/day_20_dashboard_ci.md)

## Current Limitations

- Predominantly synthetic SQL telemetry.
- MySQL-specific workload generation.
- Manual S3-to-Databricks transfer.
- Independent batch and streaming pipelines.
- Snapshot-based dashboard.
- Limited experimental benchmark samples.
- Continuous integration without automatic deployment.

## Future Enhancements

- Automated cloud ingestion.
- Live SQL monitoring dashboard.
- Multi-database integration.
- Machine learning-based anomaly detection.
- LLM-powered SQL optimization.
- Production-grade distributed infrastructure.
- Continuous deployment.

## Author

**Ansh Pathak**

Data Engineering | Big Data | Python | SQL | Cloud Computing

[GitHub Profile](https://github.com/ansh1727)

## License

Refer to the LICENSE file in this repository.
