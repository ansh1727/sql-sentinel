import random
import time
import pandas as pd
from db_connection import get_connection
from telemetry_utils import (
    generate_query_id, utc_now, generate_fingerprint)
from mysql.connector import Error
import json
from event_generator import create_event
from execution_plan_collector import collect_plan

USER_ID = 1

catalog = pd.read_csv("config/query_catalog.csv")
catalog = catalog[
    (catalog["is_active"] == True) & (catalog["query_type"] == "SELECT")
]


def get_params(query_id):
  limits = {
      1: (1, 50000),
      2: (1, 500000),
      3: (1, 10000),
      4: (1, 50000),
      8: (1, 50000),
      9: (1, 10000),
      13: (2020, 2025),
  }
  if query_id in limits:
    return (random.randint(*limits[query_id]),)
  return ()


def execute_query(conn, row, plan_id):
    cursor = conn.cursor()
    query_id = generate_query_id()
    event_time = utc_now()
    start = time.perf_counter()

    count = 0
    status = "Success"
    error = None

    try:
        params = get_params(row.query_template_id)
        cursor.execute(row.query_template, params)

        while True:
            rows = cursor.fetchmany(1000)
            if not rows:
                break
            count += len(rows)

    except Error as e:
        status = "Failed"
        error = f"MySQL error {e.errno}: {e.sqlstate}"
        count = None

    finally:
        duration = (time.perf_counter() - start) * 1000
        end_time = utc_now()
        cursor.close()

        log = {
            "query_id": query_id,
            "query_template_id": row.query_template_id,
            "user_id": USER_ID,
            "database_name": conn.database,
            "query_text": row.query_template,
            "query_type": row.query_type,
            "query_fingerprint": generate_fingerprint(row.query_template),
            "event_time": event_time,
            "duration_ms": round(duration, 3),
            "rows_returned": count,
            "rows_affected": None,
            "status": status,
            "error_message": error,
            "data_source": "Measured"
        }

        terminal = "Completed" if status == "Success" else "Failed"

        events = [
            create_event(log, "Started", event_time),
            create_event(log, terminal, end_time)
        ]

        plan = None

    if status == "Success":
        plan = collect_plan(
        conn, row.query_template,
        params, query_id, plan_id
    )

    return log, events, plan


if __name__ == "__main__":
    conn = get_connection()
    results = []
    all_events = []
    plans = []

    try:
        for i, row in enumerate(
            catalog.itertuples(index=False), 1
        ):
            log, events, plan = execute_query(conn, row, i)

            results.append(log)
            all_events.extend(events)

            if plan is not None:
                plans.append(plan)

    finally:
        conn.close()

    path = "data/generated/telemetry/"

    df = pd.DataFrame(results)
    df.to_csv(path + "query_logs.csv", index=False)

    for name, records in [
        ("query_events", all_events),
        ("execution_plans", plans)
    ]:
        with open(path + name + ".jsonl", "w") as f:
            for record in records:
                f.write(json.dumps(record) + "\n")

    print("Query logs:", df.shape)
    print("Query events:", pd.DataFrame(all_events).shape)
    print("Execution plans:", pd.DataFrame(plans).shape)
    plans_df = pd.DataFrame(plans)

    print(plans_df[[
        "execution_plan_id",
        "root_node_type",
        "estimated_cost",
        "estimated_rows"
    ]])
    print(json.dumps(plans[0]["plan_json"], indent=2))
    plans_df = pd.read_json(
        path + "execution_plans.jsonl", lines=True
    )

    print(plans_df.shape)