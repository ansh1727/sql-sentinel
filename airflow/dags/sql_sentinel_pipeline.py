from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime, timedelta, timezone

with DAG(
    dag_id="sql_sentinel_pipeline",
    start_date=datetime(2026, 12, 27, tzinfo=timezone.utc),
    schedule="0 1 * * *",
    catchup=False,
    max_active_runs=1,
    default_args={
        "retries": 2,
        "retry_delay": timedelta(minutes=1)
    },
    tags=["sql-sentinel"]
) as dag:

    def task(name, script):
        return BashOperator(
            task_id=name,
            bash_command=f"cd /opt/sql-sentinel && python {script}",
            env={
                "DB_HOST": "host.docker.internal",
                "AWS_PROFILE": "sql-sentinel"
            },
            append_env=True
        )

    collect = task("collect_telemetry",
                   "src/generation/workload_executor.py")

    validate = task("validate_telemetry",
                    "src/generation/validate_telemetry.py")

    upload = task("upload_to_s3",
                  "src/ingestion/s3_uploader.py")

    verify = task("validate_s3",
                  "src/ingestion/validate_s3.py")

    collect >> validate >> upload >> verify
