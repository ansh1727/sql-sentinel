import hashlib
import pandas as pd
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

expected = {prefix + file.name for file, prefix in files.items()}

actual = set()

for page in s3.get_paginator("list_objects_v2").paginate(Bucket=bucket):
    for obj in page.get("Contents", []):
        if not obj["Key"].endswith("/"):
            actual.add(obj["Key"])

print("Expected files:", len(expected))
print("Actual files:", len(actual))
print("Missing files:", expected - actual)
print("Unexpected files:", actual - expected)

def checksum(stream):
    h = hashlib.sha256()

    for chunk in iter(lambda: stream.read(1048576), b""):
        h.update(chunk)

    return h.hexdigest()

results = []

for file, prefix in files.items():
    key = prefix + file.name

    if not file.is_file() or key not in actual:
        results.append([key, None, None, False, False, "FAIL"])
        continue

    local_size = file.stat().st_size

    obj = s3.get_object(Bucket=bucket, Key=key)
    cloud_size = obj["ContentLength"]

    with file.open("rb") as f:
        local_hash = checksum(f)

    with obj["Body"] as body:
        cloud_hash = checksum(body)

    size_match = local_size == cloud_size
    hash_match = local_hash == cloud_hash

    status = "PASS" if size_match and hash_match else "FAIL"

    results.append([
        key, local_size, cloud_size,
        size_match, hash_match, status
    ])

    print(file.name, status)


report = pd.DataFrame(results, columns=[
    "object_key",
    "local_size_bytes",
    "s3_size_bytes",
    "size_match",
    "checksum_match",
    "status"
])

path = ROOT / "docs/reports/day_08_ingestion_report.csv"

path.parent.mkdir(parents=True, exist_ok=True)
report.to_csv(path, index=False)

print(report.to_string(index=False))
print("\n", report["status"].value_counts())

success = expected == actual and report["status"].eq("PASS").all()

print("Overall status:", "PASS" if success else "FAIL")
print("Report saved:", path)
if not success:
    raise SystemExit(1)
