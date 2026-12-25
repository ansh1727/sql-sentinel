import pandas as pd
import random
from db_connection import get_connection

catalog = pd.read_csv("config/query_catalog.csv")

catalog = catalog[
    (catalog["is_active"] == True) &
    (catalog["query_type"] == "SELECT")
]

def get_params(query_id):
    limits = {
        1: (1, 50000),
        2: (1, 500000),
        3: (1, 10000),
        4: (1, 50000),
        8: (1, 50000),
        9: (1, 10000),
        13: (2020, 2025)
    }

    if query_id in limits:
        return (random.randint(*limits[query_id]),)

    return ()

def execute_query(conn, row):
    cursor = conn.cursor()

    try:
        cursor.execute(
            row.query_template,
            get_params(row.query_template_id)
        )

        count = 0

        while True:
            rows = cursor.fetchmany(1000)
            if not rows:
                break
            count += len(rows)

        print(row.query_name, "| Success | Rows:", count)

    finally:
        cursor.close()

if __name__ == "__main__":
    conn = get_connection()

    try:
        for row in catalog.itertuples(index=False):
            execute_query(conn, row)
    finally:
        conn.close()