from kafka import KafkaProducer
import json, time, random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

services = ["auth", "payment", "order"]

while True:
    log = {
        "service": random.choice(services),
        "level": random.choice(["INFO", "ERROR", "WARN"]),
        "response_time": random.randint(50, 900),
        "timestamp": int(time.time())
    }
    producer.send("logs-topic", log)
    print(log)
    time.sleep(0.5)
