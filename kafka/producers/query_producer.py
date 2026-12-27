import json
from confluent_kafka import Producer

producer = Producer({
    "bootstrap.servers": "localhost:9092",
    "enable.idempotence": True
})

def send_event(event):
    producer.produce(
        "sql_query_events",
        key=event["query_id"],
        value=json.dumps(event)
    )
    producer.poll(0)
if __name__ == "__main__":
    import sys

    with open(sys.argv[1]) as f:
        for line in f:
            send_event(json.loads(line))

    assert producer.flush(30) == 0
    print("Events sent")
