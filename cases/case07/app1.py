"""CASE-7 | MQTT — Even Number Filter (Client)"""
import json, time
import paho.mqtt.client as mqtt

BROKER, PORT = "broker.hivemq.com", 1883
TOPIC_REQ, TOPIC_RES = "kkd/case07/numbers", "kkd/case07/results"

def on_connect(c, u, f, rc, p): c.subscribe(TOPIC_RES)
def on_message(c, u, msg):
    r = json.loads(msg.payload.decode())
    print(f"\n  Even Numbers : {r['even_numbers']}")

c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
c.on_connect, c.on_message = on_connect, on_message
c.connect(BROKER, PORT, 60); c.loop_start()

print("=== CASE-7: Even Filter via MQTT ===")
nums = []
for i in range(5):
    while True:
        try: nums.append(int(input(f"Enter integer #{i+1}: "))); break
        except ValueError: print("[!] Enter a whole number.")

c.publish(TOPIC_REQ, json.dumps(nums)); time.sleep(3)
c.loop_stop(); c.disconnect()
