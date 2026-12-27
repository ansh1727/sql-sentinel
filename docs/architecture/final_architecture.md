# SQL Sentinel — Final Architecture

```mermaid
flowchart TD
    A[MySQL Database] --> B[Python Telemetry Engine]

    B --> C[Apache Airflow]
    C --> D[Data Validation]
    D --> E[AWS S3]
    E --> F[S3 Verification]
    F -->|Manual Transfer| G[Databricks Bronze]
    G --> H[Silver Data Quality]
    H --> I[SQL Intelligence Engine]
    I --> J[Databricks Gold]

    B --> K[Apache Kafka]
    K --> L[Spark Structured Streaming]
    L --> M[Validation and Deduplication]
    M --> N[Hadoop HDFS]
    N --> O[Streaming Benchmarks]

    J -->|CSV Export| P[Streamlit Dashboard]
    O -->|CSV Export| P

    Q[Docker] -.-> C
    Q -.-> K
    R[Pytest] -.-> P
    S[GitHub Actions] --> R
```

## Architecture Components

- Source: MySQL
- Collection: Python
- Cloud storage: AWS S3
- Batch orchestration: Apache Airflow
- Lakehouse: Databricks and Delta Lake
- SQL intelligence: SQLGlot and PySpark
- Streaming: Apache Kafka and Apache Spark
- Distributed storage: Hadoop HDFS
- Visualization: Streamlit and Plotly
- Testing: Pytest
- Continuous integration: GitHub Actions

## Architecture Limitations

- Batch and streaming pipelines operate separately.
- S3 to Databricks transfer is manual.
- Dashboard uses exported analytics snapshots.
- Anomaly detection uses statistical rules.
- Streaming benchmarks use small experimental workloads.
- Automatic production deployment is not implemented.
