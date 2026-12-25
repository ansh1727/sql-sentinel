import pandas as pd
import time
from src.generation.db_connection import get_connection

queries = {
    "Date Filter": (
        """SELECT * FROM orders
        WHERE order_status = 'Delivered'
        AND YEAR(order_date) = 2025""",

        """SELECT * FROM orders
        WHERE order_status = 'Delivered'
        AND order_date >= '2025-01-01'
        AND order_date < '2026-01-01'"""
    ),

    "Distinct": (
        "SELECT DISTINCT customer_id, customer_name FROM customers",

        "SELECT customer_id, customer_name FROM customers"
    ),

    "Join vs Exists": (
        """SELECT DISTINCT c.customer_id
        FROM customers c JOIN orders o
        ON c.customer_id = o.customer_id""",

        """SELECT c.customer_id FROM customers c
        WHERE EXISTS (
            SELECT 1 FROM orders o
            WHERE o.customer_id = c.customer_id
        )"""
    )
}

def benchmark(cursor, query):
    start = time.perf_counter()

    cursor.execute(query)
    count = 0

    while True:
        rows = cursor.fetchmany(1000)
        if not rows:
            break
        count += len(rows)

    duration = (time.perf_counter() - start) * 1000

    return duration, count


conn = get_connection()
cursor = conn.cursor()
results = []

try:
    for name, (original, optimized) in queries.items():

        benchmark(cursor, original)
        benchmark(cursor, optimized)

        old_times = []
        new_times = []

        for i in range(5):
            old, old_rows = benchmark(cursor, original)
            new, new_rows = benchmark(cursor, optimized)

            old_times.append(old)
            new_times.append(new)

        old_avg = sum(old_times) / 5
        new_avg = sum(new_times) / 5

        improvement = (old_avg - new_avg) / old_avg * 100

        results.append({
            "query_name": name,
            "original_duration_ms": old_avg,
            "optimized_duration_ms": new_avg,
            "improvement_percent": improvement,
            "original_rows": old_rows,
            "optimized_rows": new_rows,
            "benchmark_runs": 5,
            "row_count_match": old_rows == new_rows
        })

finally:
    cursor.close()
    conn.close()

df = pd.DataFrame(results).round(3)

print(df.to_string(index=False))

df.to_csv("docs/reports/day_06_benchmark.csv", index=False)