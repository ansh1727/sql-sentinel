# Spark Processing Architecture

```mermaid
flowchart TD
    A[Bronze Delta Tables] --> B[PySpark and Spark SQL]
    B --> C[Spark Driver]
    C --> D[Catalyst Optimizer]
    D --> E[Physical Plan]
    E --> F[DAG Scheduler]
    F --> G[Executor Tasks]
    G --> H[Partition Processing]
    H --> I[Shuffle if Required]
    I --> J[Processed Results]
    J --> K[Silver Layer - Planned]
```