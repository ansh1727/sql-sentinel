# SQL Sentinel — Executive Summary

## Project Overview

SQL Sentinel is a Big Data-powered SQL Performance, Reliability and Governance Platform designed to identify inefficient SQL queries, abnormal execution patterns and potential database governance risks.

## Business Problem

Organizations depend on databases for critical business operations. Poorly optimized SQL queries, unexpected execution failures and unsafe database operations can increase operational costs, reduce application performance and affect business reliability.

## Proposed Solution

SQL Sentinel combines SQL telemetry collection, batch processing, real-time streaming, statistical anomaly detection, governance analysis and query optimization recommendations within a centralized analytics platform.

The system uses MySQL, Python, AWS S3, Databricks, Apache Kafka, Apache Spark, Hadoop HDFS and Apache Airflow. An interactive Streamlit dashboard presents exported analytical results.

## Key Achievements

- Generated and integrated 2,811,520 business records.
- Processed 11,013 SQL query telemetry records in the Gold layer.
- Identified 292 statistical anomalies.
- Observed a 74.26% reduction in streaming latency during a preliminary experiment.
- Automated four batch ingestion and validation tasks.
- Developed six interactive dashboard modules.
- Successfully passed eight automated tests locally and through GitHub Actions.

## Business Value

The platform demonstrates how organizations could improve SQL workload visibility, identify performance bottlenecks, monitor governance risks and support data-driven optimization decisions.

## Conclusion

SQL Sentinel demonstrates a functional hybrid data engineering prototype. Future enhancements include live monitoring, automated cloud integration, multi-database support and AI-powered SQL intelligence.
