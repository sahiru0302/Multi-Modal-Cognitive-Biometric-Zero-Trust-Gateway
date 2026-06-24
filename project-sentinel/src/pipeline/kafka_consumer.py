class MockKafkaConsumer:
    def __init__(self, topic: str):
        self.topic = topic
        print(f"Mock Kafka Consumer connected to {topic}")

    def consume(self):
        # Yield mock messages
        import time
        import random
        while True:
            time.sleep(2)
            yield {
                "id": f"msg-{random.randint(1000,9999)}",
                "type": self.topic,
                "payload": "mock_data_payload"
            }
