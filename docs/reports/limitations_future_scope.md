# SQL Sentinel — Limitations and Future Scope

## Current Limitations

- Limited measured SQL workload and predominantly synthetic telemetry.
- MySQL-specific workload generation.
- Manual S3-to-Databricks data transfer.
- Independent batch and streaming pipelines.
- Snapshot-based dashboard.
- Statistical anomaly detection with retrospective baselines.
- Rule-based SQL governance and optimization.
- Local single-broker Kafka and Docker infrastructure.
- Manually installed Airflow worker dependencies.
- Limited streaming benchmark sample size.
- No continuous deployment.
- No independent anomaly ground truth evaluation.

## Future Enhancements

### Data Engineering
- Automated incremental cloud ingestion.
- Unified batch and streaming Lakehouse.
- Multi-database telemetry collection.
- Scalable distributed infrastructure.

### Artificial Intelligence
- Machine learning-based anomaly detection.
- Adaptive workload baselines.
- LLM-powered SQL analysis.
- Context-aware optimization recommendations.
- Read-only query validation and human approval.

### Production Infrastructure
- Containerized and reproducible dependencies.
- Kubernetes deployment.
- Terraform infrastructure management.
- Secure credential management.
- Real-time monitoring and alerting.
- Continuous delivery and deployment.

### Research
- Larger controlled performance experiments.
- Independent anomaly ground truth.
- Precision, recall and F1-score evaluation.
- Cross-database compatibility testing.
- Comparative optimization experiments.
- Formal literature review.

## Conclusion

SQL Sentinel V1.0 demonstrates a functional SQL monitoring, governance and analytics prototype. Future versions will focus on scalability, automation, intelligent optimization and production reliability.
