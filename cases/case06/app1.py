"""
CASE-6 | MQTT — Min & Max Calculator (Client)
==============================================
Collects 5 integers, publishes to request topic,
waits for min/max result from App-2.
"""
import json, time
import paho.mqtt.client as mqtt

BROKER    = "broker.hivemq.com"
PORT      = 1883
TOPIC_REQ = "kkd/case06/numbers"
TOPIC_RES = "kkd/case06/results"

def on_connect(client, userdata, flags, reason_code, properties):
    client.subscribe(TOPIC_RES)

def on_message(client, userdata, msg):
    result = json.loads(msg.payload.decode())
    print("\n========== RESULT FROM APP-2 ==========")
    print(f"  Minimum : {result['min']}")
    print(f"  Maximum : {result['max']}")
    print("========================================")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORT, 60)
client.loop_start()

print("=== CASE-6: Min & Max via MQTT ===")
numbers = []
for i in range(5):
    while True:
        try: numbers.append(int(input(f"Enter integer #{i+1}: "))); break
        except ValueError: print("[!] Enter a whole number.")

print(f"\n[App-1] Publishing {numbers} ...")
client.publish(TOPIC_REQ, json.dumps(numbers))
time.sleep(3)
client.loop_stop()
client.disconnect()
