class MockKafkaProducer:
    def __init__(self, topic: str):
        self.topic = topic
        print(f"Mock Kafka Producer ready for {topic}")

    def send(self, message: dict):
        print(f"[KAFKA PRODUCE -> {self.topic}] {message}")
        return True
