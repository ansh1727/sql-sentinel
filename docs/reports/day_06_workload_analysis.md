
# Day 6 - SQL Workload Analysis

## Objective
Build a controlled SQL workload executor and
evaluate SQL performance using MySQL.

## Implementation
- Python MySQL connectivity
- Database metadata discovery
- Predefined SQL query catalog
- Parameterized workload execution
- SQL optimization techniques
- Execution plan analysis
- Performance benchmarking

## Database
- 10 business tables
- 2,811,520 business records
- 69 physical columns

## Workload
- 15 SQL templates
- 13 active SELECT templates
- 2 inactive governance templates

## Benchmarking
Three optimization pairs were evaluated
using five measured runs per query.

The benchmark report contains average
execution durations, improvement percentages
and row count comparisons.

## Deliverables
- query_catalog.csv
- db_connection.py
- test_connection.py
- metadata_discovery.py
- workload_executor.py
- query_optimization.sql
- execution_plans.sql
- query_benchmark.py
- day_06_benchmark.csv

## Scope
The project uses the existing e-commerce
database without universal query generation.

## Limitations
Performance results depend on the local
database environment. Full result equivalence
validation will be implemented later.

## Next Step
SQL telemetry collection and log generation.

