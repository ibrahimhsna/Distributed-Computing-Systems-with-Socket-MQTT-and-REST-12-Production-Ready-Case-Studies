"""
CASE-6 | MQTT — Min & Max Calculator (Processor/Server)
========================================================
Subscribes to request topic, computes min/max, publishes result.
Install: pip install paho-mqtt
Run this FIRST.
"""
import json
import paho.mqtt.client as mqtt

BROKER       = "broker.hivemq.com"
PORT         = 1883
TOPIC_REQ    = "kkd/case06/numbers"
TOPIC_RES    = "kkd/case06/results"

def on_connect(client, userdata, flags, reason_code, properties):
    client.subscribe(TOPIC_REQ)
    print(f"[App-2] Connected to {BROKER}. Waiting for data on '{TOPIC_REQ}' ...")

def on_message(client, userdata, msg):
    try:
        numbers = json.loads(msg.payload.decode())
        print(f"[App-2] Received: {numbers}")
        result = {"min": min(numbers), "max": max(numbers)}
        client.publish(TOPIC_RES, json.dumps(result))
        print(f"[App-2] Published result: {result}")
    except Exception as e:
        print(f"[App-2] Error: {e}")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORT, 60)
client.loop_forever()
