import time
import random
import json
import paho.mqtt.client as mqtt

from config import BROKER, PORT, TOPIC

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)


def connect():
    while True:
        try:
            client.connect(BROKER, PORT, 60)
            print(f"Connected to {BROKER}:{PORT}")
            return
        except Exception as e:
            print(f"Connection failed: {e}. Retrying in 5s...")
            time.sleep(5)


def produce_data() -> str:
    temp = random.randint(20, 100)
    payload = json.dumps({"temp": temp, "ts": time.time()})
    client.publish(TOPIC, payload)
    return payload


def main() -> None:
    connect()
    while True:
        payload = produce_data()
        print(f"Sent: {payload} to {TOPIC}")
        time.sleep(1)
