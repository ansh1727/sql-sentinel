# Day 20 — Dashboard and Continuous Integration

## Objective
Build an interactive SQL monitoring dashboard and automate application testing.

## Technologies
Streamlit, Plotly, Pandas, Pytest and GitHub Actions.

## Dashboard Modules
- Overview
- SQL Performance
- Governance
- Anomaly Detection
- SQL Optimization
- Pipeline Monitoring

## Business Metrics
- Total queries: 11,013
- Successful queries: 10,495
- Success rate: 95.30%
- Slow queries: 333
- Failed queries: 518
- Detected anomalies: 292
- Measured database health score: 96.58/100

## Automated Testing
- Total tests: 8
- Passed: 8
- Failed: 0
- Execution time: 1.36 seconds
- Local test pass rate: 100%

## Continuous Integration
GitHub Actions workflow configured to install dependencies and execute automated tests on pushes and pull requests.

## Limitations
- Dashboard uses exported CSV snapshots.
- Measured and synthetic workloads are classified separately.
- Database health is a custom scoring metric.
- Tests cover dashboard functionality and snapshot data quality.
- Automatic deployment is not implemented.
- GitHub Actions execution is pending verification.
- Python environment requires a future upgrade.

## Learning Outcomes
- Interactive dashboard development
- Business KPI visualization
- Automated application testing
- Continuous integration
- Regression testing
- Dependency management

## Final CI Verification
- GitHub Actions: Successful
- Runner: Ubuntu 24.04
- Python: 3.12
- CI execution time: 27 seconds
- Initial Python compatibility issue: Resolved
