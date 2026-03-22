
from kafka import KafkaProducer
import json

producer = KafkaProducer(bootstrap_servers='localhost:9092')

def send_event(data):
    producer.send('events', json.dumps(data).encode())
