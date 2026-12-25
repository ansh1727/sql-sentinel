# Day 9 — Bronze Layer and Delta Lake

## Project Overview

SQL Sentinel is a Big Data-powered SQL performance, reliability and governance platform designed to monitor database workloads, identify performance issues and support reliable SQL operations.

## Objective

Implement a scalable Bronze ingestion layer using Apache Spark, PySpark, Delta Lake and Databricks Unity Catalog.

## Business Problem

SQL monitoring systems generate large volumes of structured and semi-structured telemetry. Storing these records without consistent schemas, source tracking and validation can result in unreliable downstream analytics.

## Implemented Solution

The Bronze ingestion pipeline processes CSV and JSONL telemetry, applies explicit schemas, preserves source information and stores records in managed Delta tables.

Measured and synthetic telemetry are combined using compatible schemas while retaining their original source identifiers.

## Architecture

MySQL → Python Telemetry Collection → Raw CSV/JSONL Files → Unity Catalog Volume → PySpark Ingestion → Bronze Delta Tables → Validation Report.

## Technologies

- Apache Spark
- PySpark
- Databricks
- Delta Lake
- Unity Catalog
- Spark SQL
- Pandas
- Git and GitHub

## Bronze Tables

| Table | Expected records |
|---|---:|
| raw_query_logs | 10,013 |
| raw_query_events | 20,026 |
| raw_execution_plans | 13 |
| raw_query_catalog | 15 |
| raw_schema_metadata | 69 |
| raw_index_metadata | See validation results |
| raw_key_relationships | See validation results |
| raw_table_metadata | 10 |

## Ingestion Strategy

- Full-snapshot batch ingestion.
- Explicit schemas for telemetry.
- UTC timestamp handling.
- Managed Delta table storage.
- Overwrite mode to prevent repeated batch accumulation.
- Original source file preservation.
- Ingestion timestamp and source filename tracking.

## Data Quality Validation

The pipeline performs automated checks for record counts, primary key uniqueness, duplicate records, mandatory fields, referential integrity, query lifecycle completeness, source labels and ingestion metadata.

Validation results are recorded in `day_09_bronze_validation.csv`.

## Implementation Limitations

- AWS S3 integration remains postponed.
- Synthetic telemetry represents simulated workloads rather than actual database executions.
- Full-snapshot overwrite is currently used instead of incremental ingestion.
- Complete business rule validation will be implemented in the Silver layer.
- Execution plan availability depends on successful plan collection.
- Record counts listed above are expected values.

## Learning Outcomes

Developed practical knowledge of Lakehouse architecture, Delta Lake, Unity Catalog, explicit PySpark schemas, nested JSON processing, managed tables and automated ingestion validation.

## Next Phase

Day 10 will focus on Apache Spark distributed processing, transformations, actions, partitions, execution plans and performance fundamentals.