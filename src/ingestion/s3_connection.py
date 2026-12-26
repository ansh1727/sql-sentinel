import boto3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

config = json.loads(
    (ROOT / "config/aws_config.json").read_text()
)

session = boto3.Session(
    profile_name=config["profile"],
    region_name=config["region"]
)

def get_s3_client():
    return session.client("s3")

if __name__ == "__main__":
    sts = session.client("sts")
    identity = sts.get_caller_identity()

    print("AWS connection successful")
    print("Identity:", identity["Arn"])

    s3 = get_s3_client()

    response = s3.list_objects_v2(
        Bucket=config["bucket"],
        Delimiter="/"
    )

    for folder in response.get("CommonPrefixes", []):
        print(folder["Prefix"])
