# SQL Sentinel

### Big Data-Powered SQL Performance, Reliability and Governance Platform

## Project Overview

SQL Sentinel is an end-to-end Data Engineering project designed to collect, process, monitor and analyze large volumes of SQL execution logs using batch and real-time Big Data technologies.

## Business Problem

Organizations face database performance issues, inefficient SQL queries, incorrect business calculations, unsafe database operations and repeated query failures.

SQL Sentinel aims to provide centralized monitoring, performance analysis, governance and automated data quality validation.

## Proposed Solution

- Batch data ingestion using AWS S3
- Real-time event ingestion using Apache Kafka
- Distributed data processing using Apache Spark and PySpark
- Medallion Architecture using Databricks and Delta Lake
- Rule-based SQL performance and risk analysis
- Statistical anomaly detection
- Automated pipeline orchestration using Apache Airflow
- Centralized analytics dashboards

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python, Pandas, NumPy |
| Database | PostgreSQL, SQL |
| Big Data | Apache Spark, PySpark |
| Streaming | Apache Kafka, Spark Structured Streaming |
| Orchestration | Apache Airflow |
| Lakehouse | Databricks, Delta Lake, Unity Catalog |
| Cloud | AWS S3, IAM |
| SQL Analysis | SQLGlot |
| DevOps | Docker, Linux, GitHub Actions |
| Testing | Pytest |
| Visualization | Databricks SQL |

## Project Architecture

PostgreSQL → Python → AWS S3 / Kafka → Bronze → Silver → Gold → Dashboard

Apache Airflow orchestrates scheduled data pipelines.

## Project Objectives

- Process millions of SQL telemetry records
- Detect inefficient and unsafe SQL queries
- Monitor database performance
- Identify workload anomalies
- Ensure data quality and reliability
- Automate batch and streaming workflows

## Project Status

Under Development

## Future Enhancements

- AI-powered SQL optimization
- Support for additional databases
- Advanced governance and monitoring

## License

MIT License


## Development Progress

- [x] Day 1 - Project Foundation
- [x] Day 2 - Data Modeling and Dataset Design
- [ ] Day 3 - Master Dataset Generation
- [ ] Day 4 - Transaction Dataset Generation
- [ ] Day 5 - PostgreSQL Implementation

## Data Model

- 21 core datasets
- 17 foreign key relationships
- 2.81 million planned business records
- 5 million planned telemetry events

## Documentation

- [Day 2 Report](docs/reports/day_02_data_modeling.md)
- [Business ER Diagram](docs/diagrams/business_erd.md)
- [Telemetry ER Diagram](docs/diagrams/telemetry_erd.md)


## Day 3 - Master Data Generation

Completed synthetic master data generation
and automated data quality validation.

### Datasets
- Customers: 50,000
- Suppliers: 500
- Departments: 20
- Products: 10,000
- Employees: 1,000

Total Records: 61,520

### Features Implemented
- Configuration-driven data generation
- Reproducible random seeds
- Primary and foreign key validation
- Financial rule validation
- Cross-table date consistency
- Consolidated data quality reporting
- Databricks Unity Catalog storage

### Technologies
Python, NumPy, Pandas, Faker, Databricks

### Next Milestone
Transaction dataset generation.