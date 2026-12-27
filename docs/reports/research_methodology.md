# SQL Sentinel — Research Methodology

## Research Title
Scalable Real-Time SQL Workload Monitoring and Anomaly Detection Using Apache Kafka, Apache Spark and Lakehouse Architecture.

## Research Approach
Experimental and quantitative research using measured MySQL telemetry and synthetic SQL workloads.

## Objectives
- Develop a hybrid batch and streaming architecture.
- Evaluate SQL workload performance.
- Detect abnormal execution patterns.
- Identify SQL governance risks.
- Validate query optimization recommendations.
- Evaluate incremental processing and streaming recovery.

## Algorithms
- Z-score statistical anomaly detection.
- Abstract Syntax Tree-based SQL analysis.
- Rule-based governance scoring.
- Event-time watermarking.
- Stateful event deduplication.
- SQL result equivalence validation.

## Evaluation Metrics
- Average query duration.
- P95 query duration.
- Streaming processing latency.
- Query failure rate.
- Anomaly detection rate.
- Data quality score.
- Duplicate record count.
- Automated test pass rate.

## Preliminary Results
- Business database records: 2,811,520.
- Gold-layer query records: 11,013.
- Evaluated queries: 10,482.
- Detected anomalies: 292.
- Anomaly detection rate: 2.79%.
- Streaming baseline latency: 21.132 seconds.
- Optimized streaming latency: 5.44 seconds.
- Observed latency reduction: approximately 74.26%.
- Automated tests: 8/8 passed.

## Research Limitations
- Limited measured SQL workload.
- Synthetic data does not fully represent production workloads.
- Small streaming benchmark sample.
- Retrospective anomaly baseline.
- No independent anomaly ground truth evaluation.
- Academic novelty requires a formal literature review.

## Proposed Contribution
An integrated experimental data engineering platform combining SQL workload monitoring, statistical anomaly detection, governance analysis, query optimization and hybrid data processing.

