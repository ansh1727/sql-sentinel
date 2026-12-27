from uuid import uuid4
from datetime import datetime, timezone
from query_producer import send_event, producer

event = {
    "event_id": "E-TEST-" + str(uuid4()),
    "query_id": "Q-TEST-" + str(uuid4()),
    "event_type": "Completed",
    "event_time": datetime.now(timezone.utc).isoformat(),
    "user_id": 1,
    "database_name": "sql_sentinel",
    "query_type": "SELECT",
    "duration_ms": 100.0,
    "event_payload": {"status": "Success", "rows_returned": 1},
    "data_source": "Synthetic"
}

for i in range(5):
    send_event(event)

assert producer.flush(30) == 0
print(event["event_id"])
