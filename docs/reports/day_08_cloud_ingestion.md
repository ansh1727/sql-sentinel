# Day 8 — AWS Cloud Integration and Data Ingestion

## Project
SQL Sentinel — Big Data-Powered SQL Performance, Reliability and Governance Platform

## Objective
Establish secure cloud storage and automate SQL telemetry and metadata ingestion using AWS S3 and Python.

## Technologies Used
- Amazon S3
- AWS IAM
- AWS CLI
- AWS STS
- Python
- Boto3
- Pandas
- Hashlib
- Git and GitHub

## Implementation
1. Configured AWS billing alerts and budget monitoring.
2. Created a restricted IAM policy and application user.
3. Created a private S3 bucket in the Mumbai region.
4. Organized S3 prefixes for telemetry and metadata.
5. Configured and verified a named AWS CLI profile.
6. Developed a reusable Boto3 connection module.
7. Automated ingestion of ten existing dataset files.
8. Implemented file count, object key, size and SHA-256 validation.
9. Generated a cloud ingestion audit report.

## Dataset Summary
| Dataset type | Files |
|---|---:|
| Query logs | 2 |
| Query events | 2 |
| Execution plans | 1 |
| Metadata and query catalog | 5 |
| Total | 10 |

## Security Practices
- Private S3 bucket
- Block public access
- Server-side encryption
- Least-privilege IAM permissions
- Named AWS credentials profile
- No hardcoded access keys
- No root credentials in application code

## Validation Results
Refer to day_08_ingestion_report.csv for actual file-level validation results.

## Learning Outcomes
- AWS cloud storage fundamentals
- IAM authentication and authorization
- Programmatic cloud connectivity
- Automated batch ingestion
- S3 object management
- File-level data integrity
- Checksum-based validation
- Ingestion audit reporting

## Current Limitations
- Full-file batch ingestion rather than incremental ingestion.
- Existing objects are overwritten when the same keys are uploaded.
- File-level validation does not establish business-rule correctness.
- Direct S3-to-Databricks integration is pending.

## Conclusion
Implemented a secure and reusable cloud ingestion and validation workflow for SQL Sentinel.

## Next Phase
Apache Spark distributed processing using existing Databricks Bronze Delta tables.