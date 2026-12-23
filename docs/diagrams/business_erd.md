# Business Database ER Diagram

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    SUPPLIERS ||--o{ PRODUCTS : supplies
    DEPARTMENTS ||--o{ EMPLOYEES : contains
    ORDERS ||--|{ ORDER_ITEMS : contains
    PRODUCTS ||--o{ ORDER_ITEMS : appears_in
    ORDERS ||--o{ PAYMENTS : receives
    PAYMENTS ||--o{ REFUNDS : generates
    PRODUCTS ||--o{ INVENTORY : stored_in
```