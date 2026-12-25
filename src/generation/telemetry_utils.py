import uuid
from datetime import datetime, timezone
import hashlib

def generate_fingerprint(query):
    return hashlib.sha256(query.encode()).hexdigest()

def generate_query_id():
    return "Q-" + str(uuid.uuid4())

def generate_event_id():
    return "E-" + str(uuid.uuid4())

def utc_now():
    return datetime.now(timezone.utc).isoformat()

if __name__ == "__main__":
    print("Query ID:", generate_query_id())
    print("Event ID:", generate_event_id())
    print("Timestamp:", utc_now())