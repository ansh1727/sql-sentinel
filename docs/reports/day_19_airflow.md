# Day 19 — Apache Airflow Orchestration

## Objective
Automate SQL telemetry collection, validation and AWS S3 ingestion.

## Technologies
Apache Airflow 3.1.0, Docker, Python, MySQL, AWS S3, PostgreSQL and Redis.

## Pipeline
MySQL → Telemetry Collection → Data Validation → S3 Upload → S3 Validation

## Configuration
- DAG: sql_sentinel_pipeline
- Schedule: Daily at 1 AM UTC
- Retries: 2
- Retry delay: 1 minute
- Maximum active runs: 1
- Catchup: Disabled

## Validation Results
- MySQL source records: 2,811,520
- Telemetry records validated: 30,052
- Successful DAG tasks: 4/4
- AWS connectivity: Passed
- Automatic retry mechanism: Verified
- Downstream failure prevention: Verified

## Issues Resolved
- Docker YAML indentation
- Host MySQL connectivity
- AWS credential mounting
- DAG version updates
- Pandas DataFrame validation condition

## Limitations
- Local Docker development environment.
- Python dependencies installed manually in the worker.
- Existing batch snapshots are overwritten.
- Synthetic datasets are reused.
- Databricks processing is not yet orchestrated by Airflow.
- Scheduled execution has not yet been independently tested.

## Status
Manual end-to-end DAG execution successful. Day 19 implementation completed.
