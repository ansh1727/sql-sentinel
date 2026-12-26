import hashlib
import time
import pandas as pd

from collections import Counter
from statistics import median
from src.generation.db_connection import get_connection

original = """
SELECT * FROM orders
WHERE order_status = 'Delivered'
AND YEAR(order_date) = %s
"""

optimized = """
SELECT * FROM orders
WHERE order_status = 'Delivered'
AND order_date >= %s
AND order_date < %s
"""

def execute(cursor, query, params):
    start = time.perf_counter()

    cursor.execute(query, params)
    rows = cursor.fetchall()

    duration = (time.perf_counter() - start) * 1000

    return rows, duration


def result_hash(rows):
    data = sorted(repr(row) for row in rows)

    return hashlib.sha256(
        repr(data).encode()
    ).hexdigest()


def validate(rows1, rows2):
    return Counter(rows1) == Counter(rows2)



conn = get_connection()

conn.start_transaction(
    isolation_level="REPEATABLE READ",
    readonly=True,
    consistent_snapshot=True
)

cursor = conn.cursor()
reports = []

try:
    for year in [2022, 2023, 2024, 2025]:

        p1 = (year,)
        p2 = (f"{year}-01-01", f"{year+1}-01-01")

        rows1, _ = execute(cursor, original, p1)
        rows2, _ = execute(cursor, optimized, p2)

        valid = validate(rows1, rows2)

        times1, times2 = [], []

        for i in range(5):
            if i % 2 == 0:
                _, t1 = execute(cursor, original, p1)
                _, t2 = execute(cursor, optimized, p2)
            else:
                _, t2 = execute(cursor, optimized, p2)
                _, t1 = execute(cursor, original, p1)

            times1.append(t1)
            times2.append(t2)

        old = median(times1)
        new = median(times2)

        reports.append({
            "test_year": year,
            "original_row_count": len(rows1),
            "optimized_row_count": len(rows2),
            "original_result_hash": result_hash(rows1),
            "optimized_result_hash": result_hash(rows2),
            "original_duration_ms": round(old, 3),
            "optimized_duration_ms": round(new, 3),
            "improvement_percent": round((old-new)/old*100, 2)
                if valid and old > 0 else None,
            "benchmark_runs": 5,
            "validation_status": "PASS" if valid else "FAIL"
        })

finally:
    cursor.close()
    conn.rollback()
    conn.close()


report = pd.DataFrame(reports)

print(report[[
    "test_year",
    "original_row_count",
    "optimized_row_count",
    "improvement_percent",
    "validation_status"
]])

report.to_csv(
    "docs/reports/day_13_query_validation.csv",
    index=False
)