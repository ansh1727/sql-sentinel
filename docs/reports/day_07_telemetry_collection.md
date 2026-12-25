# Day 7 — SQL Telemetry Collection

## Objective

Implement a structured SQL telemetry collection system that captures actual MySQL execution metrics and generates scalable synthetic telemetry for Big Data pipeline testing.

## Implementation

- Reused the existing MySQL connection and e-commerce query catalog.
- Captured unique query IDs and UTC timestamps.
- Measured client-side execution durations and returned row counts.
- Implemented SQL exception handling and sanitized error collection.
- Generated SHA-256 query template fingerprints.
- Generated structured query logs and lifecycle events.
- Collected estimated MySQL execution plans using EXPLAIN FORMAT=JSON.
- Implemented memory-efficient synthetic telemetry generation.
- Validated dataset structure and relationships.

## Expected Dataset Summary

| Dataset | Records | Format |
|---|---:|---|
| Measured query logs | 13 | CSV |
| Measured query events | 26 | JSONL |
| Estimated execution plans | 13 | JSONL |
| Synthetic query logs | 10,000 | CSV |
| Synthetic query events | 20,000 | JSONL |
| Total | 30,052 | CSV/JSONL |

## Architecture

MySQL → Python Workload Executor → Telemetry Collection → Synthetic Generation → Local Storage → Data Validation

## Technologies

Python, MySQL, Pandas, NumPy, UUID, Hashlib, CSV and JSON.

## Data Quality

Validated primary keys, record counts, column counts, query-event relationships, query-plan relationships, execution durations and lifecycle consistency.

## Research Relevance

The telemetry generator provides a controlled dataset for future benchmarking of distributed processing, batch ingestion, streaming throughput and anomaly detection.

Measured and synthetic records are explicitly distinguished to maintain research integrity.

## Limitations

- Small measured workload baseline.
- Simulated durations and failure probabilities.
- Estimated optimizer plans rather than actual execution plans.
- Full-scale generation and distributed validation remain pending.

## Next Milestone

AWS S3 storage, IAM security and cloud ingestion.