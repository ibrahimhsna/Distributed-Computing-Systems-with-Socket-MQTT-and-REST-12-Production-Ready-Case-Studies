"""CASE-10 | MQTT — Mean of Odd Numbers (Client)"""
import json, time
import paho.mqtt.client as mqtt

BROKER, PORT = "broker.hivemq.com", 1883
TOPIC_REQ, TOPIC_RES = "kkd/case10/numbers", "kkd/case10/results"

def on_connect(c, u, f, rc, p): c.subscribe(TOPIC_RES)
def on_message(c, u, msg):
    r = json.loads(msg.payload.decode())
    print(f"\n  Odd Numbers : {r['odd_numbers']}")
    print(f"  Mean of Odd : {r['mean_of_odd']}")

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
