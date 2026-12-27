# Day 15–16: Apache Kafka Integration

## Objective
Implement real-time SQL query telemetry collection and event streaming using Apache Kafka.

## Technologies Used
- Apache Kafka 4.0.0
- Docker and Docker Compose
- Python and Confluent Kafka
- MySQL
- Git and GitHub

## Implementation
- Configured a Kafka broker using KRaft mode.
- Created the sql_query_events topic with three partitions and replication factor one.
- Tested Kafka message production and consumption.
- Published existing SQL telemetry using a Python producer.
- Integrated live MySQL query execution with Kafka.
- Published Started, Completed and Failed events.
- Implemented a Python consumer with manual offset commits.
- Validated event delivery and consumer lag.
- Resolved Kafka storage permission issues.

## Learning Outcomes
- Kafka architecture and event streaming.
- Topics, partitions, offsets and consumer groups.
- Python producer and consumer development.
- Real-time SQL telemetry collection.
- Docker container management and troubleshooting.

## Limitations
- Single Kafka broker running locally.
- Live integration currently covers one read-only SQL query.
- Consumer persistence and deduplication are pending.
- Replication factor one does not provide broker-level fault tolerance.

## Status
Practical implementation completed. Spark Structured Streaming integration is next.
