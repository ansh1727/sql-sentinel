import pandas as pd

path = "data/generated/telemetry/"

logs = pd.read_csv(path + "synthetic_query_logs.csv")

events = pd.read_json(
    path + "synthetic_query_events.jsonl", lines=True
)

print("Logs:", logs.shape)
print("Events:", events.shape)