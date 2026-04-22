"""CASE-9 | MQTT — Sort Min to Max (Processor)"""
import json
import paho.mqtt.client as mqtt

BROKER, PORT = "broker.hivemq.com", 1883
TOPIC_REQ, TOPIC_RES = "kkd/case09/numbers", "kkd/case09/results"

def on_connect(c, u, f, rc, p): c.subscribe(TOPIC_REQ); print("[App-2] Ready.")
def on_message(c, u, msg):
    nums = json.loads(msg.payload.decode())
    result = {"sorted": sorted(nums)}
    c.publish(TOPIC_RES, json.dumps(result))
    print(f"[App-2] Sorted: {result['sorted']}")

c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
c.on_connect, c.on_message = on_connect, on_message
c.connect(BROKER, PORT, 60); c.loop_forever()
