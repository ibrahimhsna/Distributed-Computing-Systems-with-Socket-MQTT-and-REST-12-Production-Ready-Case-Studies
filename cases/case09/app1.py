"""CASE-9 | MQTT — Sort Min to Max (Client)"""
import json, time
import paho.mqtt.client as mqtt

BROKER, PORT = "broker.hivemq.com", 1883
TOPIC_REQ, TOPIC_RES = "kkd/case09/numbers", "kkd/case09/results"

def on_connect(c, u, f, rc, p): c.subscribe(TOPIC_RES)
def on_message(c, u, msg):
    r = json.loads(msg.payload.decode())
    print(f"\n  Sorted : {r['sorted']}")

c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
c.on_connect, c.on_message = on_connect, on_message
c.connect(BROKER, PORT, 60); c.loop_start()

nums = []
for i in range(5):
    while True:
        try: nums.append(int(input(f"Enter #{i+1}: "))); break
        except ValueError: pass

c.publish(TOPIC_REQ, json.dumps(nums)); time.sleep(3)
c.loop_stop(); c.disconnect()
