from s3_connection import get_s3_client, config, ROOT

s3 = get_s3_client()
bucket = config["bucket"]

telemetry = ROOT / "data/generated/telemetry"
metadata = ROOT / "data/generated/metadata"

files = {
    telemetry / "query_logs.csv": "raw/query_logs/",
    telemetry / "synthetic_query_logs.csv": "raw/query_logs/",
    telemetry / "query_events.jsonl": "raw/query_events/",
    telemetry / "synthetic_query_events.jsonl": "raw/query_events/",
    telemetry / "execution_plans.jsonl": "raw/execution_plans/",
    ROOT / "config/query_catalog.csv": "metadata/"
}

for name in ["schema_metadata", "index_metadata",
             "key_relationships", "table_metadata"]:
    files[metadata / f"{name}.csv"] = "metadata/"

for file in files:
    if not file.is_file():
        raise FileNotFoundError(file)

print("All", len(files), "files found")

for file, prefix in files.items():
    key = prefix + file.name
    s3.upload_file(str(file), bucket, key)
    print("Uploaded:", key)

print("Total files uploaded:", len(files))

