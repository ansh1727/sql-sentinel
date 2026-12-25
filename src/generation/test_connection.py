from db_connection import get_connection
import pandas as pd

conn = get_connection()
cursor = conn.cursor()

tables = [
    "customers", "suppliers", "departments",
    "products", "employees", "orders",
    "order_items", "payments", "refunds",
    "inventory"
]

total = 0

for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    n = cursor.fetchone()[0]
    total += n
    print(table, n)

print("Total:", total)

df = pd.DataFrame(
    cursor.fetchall(),
    columns=cursor.column_names
)

print(df)

cursor.close()
conn.close()