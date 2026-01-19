import paho.mqtt.client as mqtt
import json

from config import TOPIC, BROKER, PORT


def on_connect(client, userdata, flags, reason_code, properties):
    print(f"Connection accomplished! Result code: {reason_code}")
    client.subscribe(TOPIC)


def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
        print(f"RECEIVED: Temp={data.get('temp')}C at {data.get('ts')}")
    except Exception as e:
        print("Failed to handle message: ", e)


def main() -> None:
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message

    print(f"Connecting to {BROKER}...")
    client.connect(BROKER, PORT, 60)
    client.loop_forever()


if __name__ == "__main__":
    main()
