import json
from confluent_kafka import Consumer

consumer = Consumer({
    "bootstrap.servers": "localhost:9092",
    "group.id": "sql-sentinel-monitor",
    "auto.offset.reset": "earliest",
    "enable.auto.commit": False
})

consumer.subscribe(["sql_query_events"])

try:
    while True:
        msg = consumer.poll(1)

        if msg is None:
            continue

        if msg.error():
            raise RuntimeError(msg.error())

        event = json.loads(msg.value())

        print(event["query_id"], event["event_type"],
              event["duration_ms"], flush=True)

        consumer.commit(message=msg, asynchronous=False)

except KeyboardInterrupt:
    pass
finally:
    consumer.close()
