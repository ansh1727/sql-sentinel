import pandas as pd

path = "data/generated/telemetry/"

logs = pd.read_csv(path + "query_logs.csv")
events = pd.read_json(path + "query_events.jsonl", lines=True)
plans = pd.read_json(path + "execution_plans.jsonl", lines=True)

s_logs = pd.read_csv(path + "synthetic_query_logs.csv")
s_events = pd.read_json(path + "synthetic_query_events.jsonl", lines=True)

datasets = [
    ("query_logs", logs, 13, 14, "query_id"),
    ("query_events", events, 26, 10, "event_id"),
    ("execution_plans", plans, 13, 10, "execution_plan_id"),
    ("synthetic_query_logs", s_logs, 10000, 14, "query_id"),
    ("synthetic_query_events", s_events, 20000, 10, "event_id")
]

def valid_events(logs, events):
    return (
        events["query_id"].isin(logs["query_id"]).all()
        and events.groupby("query_id").size()
        .reindex(logs["query_id"]).eq(2).all()
    )

relationships = {
    "query_events": valid_events(logs, events),
    "execution_plans": plans["query_id"].isin(
        logs["query_id"]).all(),
    "synthetic_query_events": valid_events(s_logs, s_events)
}

report = []

for name, df, rows, cols, pk in datasets:
    checks = {
        "record_count_valid": len(df) == rows,
        "column_count_valid": len(df.columns) == cols,
        "primary_key_valid": df[pk].is_unique and df[pk].notna().all(),
        "relationship_valid": relationships.get(name, True)
    }

    report.append({
        "dataset": name,
        "records": len(df),
        "columns": len(df.columns),
        **checks,
        "status": "Passed" if all(checks.values()) else "Failed"
    })

report = pd.DataFrame(report)

print(report.to_string(index=False))

report.to_csv(
    path + "telemetry_validation_report.csv",
    index=False
)
if report.empty or not report["status"].eq("Passed").all():
    raise SystemExit(1)
