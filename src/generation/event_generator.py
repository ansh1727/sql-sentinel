from telemetry_utils import generate_event_id

def create_event(log, event_type, timestamp):
    started = event_type == "Started"

    return {
        "event_id": generate_event_id(),
        "query_id": log["query_id"],
        "event_type": event_type,
        "event_time": timestamp,
        "user_id": log["user_id"],
        "database_name": log["database_name"],
        "query_type": log["query_type"],
        "duration_ms": None if started else log["duration_ms"],
        "event_payload": {} if started else {
            "rows_returned": log["rows_returned"],
            "status": log["status"],
            "error_message": log["error_message"]
        },
        "data_source": log["data_source"]
    }