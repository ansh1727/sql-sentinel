import sys
import time
from pathlib import Path
from uuid import uuid4
from datetime import datetime, timezone

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.generation.db_connection import get_connection
from query_producer import send_event, producer

conn = get_connection()
cur = conn.cursor()

query_id = "Q-" + str(uuid4())
query = "SELECT COUNT(*) FROM orders"

def publish(event_type, duration=None, payload=None):
    send_event({
        "event_id": "E-" + str(uuid4()),
        "query_id": query_id,
        "event_type": event_type,
        "event_time": datetime.now(timezone.utc).isoformat(),
        "user_id": 1,
        "database_name": "sql_sentinel",
        "query_type": "SELECT",
        "duration_ms": duration,
        "event_payload": payload or {},
        "data_source": "Measured"
    })

publish("Started")
start = time.perf_counter()

try:
    cur.execute(query)
    rows = cur.fetchall()
    publish("Completed", (time.perf_counter()-start)*1000,
            {"status": "Success", "rows_returned": len(rows)})
except Exception as e:
    publish("Failed", (time.perf_counter()-start)*1000,
            {"status": "Failed", "error_message": type(e).__name__})
finally:
    cur.close()
    conn.close()
    assert producer.flush(30) == 0

print("Query ID:", query_id)
