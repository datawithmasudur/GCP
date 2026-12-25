import json
import random
import time
from google.cloud import pubsub_v1

project_id = "YOUR-OWN-PROJECT-ID"
topic_id = "sales-events-tf"

publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(project_id, topic_id)

products = ["Laptop", "Mouse", "Keyboard", "Monitor"]
count = 0

while True:
    count += 1

    if count % 10 == 0:
        # every 10th message is broken on purpose, to test our dead letter path
        data = b"this is not valid json"
    else:
        event = {
            "product": random.choice(products),
            "sales": round(random.uniform(10, 1000), 2)
        }
        data = json.dumps(event).encode("utf-8")

    future = publisher.publish(topic_path, data)
    future.result()
    print(f"Published message {count}")
    time.sleep(1)
