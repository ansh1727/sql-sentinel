# Telemetry and Governance ER Diagram

```mermaid
erDiagram
    EMPLOYEES |o--o{ DATABASE_USERS : associated_with
    DATABASE_USERS ||--o{ QUERY_LOGS : executes
    DATABASE_USERS ||--o{ QUERY_EVENTS : generates
    QUERY_CATALOG |o--o{ QUERY_LOGS : defines
    QUERY_LOGS ||--o{ QUERY_EVENTS : produces
    QUERY_LOGS ||--o{ EXECUTION_PLANS : contains
    QUERY_LOGS ||--o{ OPTIMIZATION_RESULTS : analyzed_by
    OPTIMIZATION_RESULTS ||--o{ VALIDATION_RESULTS : tested_by
    BUSINESS_RULES |o--o{ VALIDATION_RESULTS : validates

    SCHEMA_METADATA {
        bigint column_metadata_id PK
    }

    INDEX_METADATA {
        bigint index_id PK
    }

    GOVERNANCE_POLICIES {
        bigint policy_id PK
    }
```