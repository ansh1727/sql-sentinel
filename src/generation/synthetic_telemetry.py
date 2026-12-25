import pandas as pd
import numpy as np
import csv
import json

from datetime import datetime, timedelta, timezone
from telemetry_utils import generate_query_id
from event_generator import create_event

N = 10000
rng = np.random.default_rng(42)

path = "data/generated/telemetry/"

logs = pd.read_csv(path + "query_logs.csv")
catalog = pd.read_csv("config/query_catalog.csv")

active = catalog[catalog["is_active"] == True]

base = logs[
    logs["status"].eq("Success") &
    logs["query_template_id"].isin(active["query_template_id"])
].to_dict("records")

assert base, "No successful measured logs available"
start = datetime(2026, 1, 1, tzinfo=timezone.utc)

def generate_log():
    log = base[rng.integers(len(base))].copy()

    duration = max(log["duration_ms"], 0.1)
    duration *= rng.uniform(0.5, 2)

    if rng.random() < 0.03:
        duration += rng.uniform(5000, 15000)

    failed = rng.random() < 0.05

    timestamp = start + timedelta(
        seconds=int(rng.integers(86400))
    )

    log.update({
        "query_id": generate_query_id(),
        "event_time": timestamp.isoformat(),
        "duration_ms": round(float(duration), 3),
        "rows_returned": None if failed else int(log["rows_returned"]),
        "rows_affected": None,
        "status": "Failed" if failed else "Success",
        "error_message": "Simulated failure" if failed else None,
        "data_source": "Synthetic"
    })

    return log
def generate_events(log):
    start_time = datetime.fromisoformat(log["event_time"])

    end_time = start_time + timedelta(
        milliseconds=log["duration_ms"]
    )

    terminal = "Completed" if log["status"] == "Success" else "Failed"

    return [
        create_event(log, "Started", log["event_time"]),
        create_event(log, terminal, end_time.isoformat())
    ]

if __name__ == "__main__":

    with open(path + "synthetic_query_logs.csv", "w", newline="") as f1, \
         open(path + "synthetic_query_events.jsonl", "w") as f2:

        writer = csv.DictWriter(f1, fieldnames=logs.columns)
        writer.writeheader()

        for i in range(N):
            log = generate_log()
            writer.writerow(log)

            for event in generate_events(log):
                f2.write(json.dumps(event) + "\n")

            if (i + 1) % 10000 == 0:
                print("Generated:", i + 1)

    print("Query logs:", N)
    print("Query events:", N * 2)