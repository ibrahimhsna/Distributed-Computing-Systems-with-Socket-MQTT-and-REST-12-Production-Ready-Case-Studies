"""
CASE-8 | MQTT — Mean & Median Calculator (Client Interface / App-1)
====================================================================
Collects up to 5 integers from the user, publishes them to App-2 via
MQTT, and displays the Mean & Median result returned by App-2.

Run App-2 first, then run this.
"""

import json
import time
import paho.mqtt.client as mqtt

BROKER    = "broker.hivemq.com"
PORT      = 1883
TOPIC_REQ = "uts/ibrahim/numbers"    # Publish numbers here
TOPIC_RES = "uts/ibrahim/results"    # Subscribe for results


def on_connect(client, userdata, flags, reason_code, properties):
    client.subscribe(TOPIC_RES)


def on_message(client, userdata, msg):
    try:
        payload = json.loads(msg.payload.decode())
        print("\n" + "=" * 42)
        print("  HASIL PERHITUNGAN DARI APP-2")
        print("=" * 42)
        print(f"  Daftar Angka : {payload['original_list']}")
        print(f"  Nilai Mean   : {payload['mean']}")
        print(f"  Nilai Median : {payload['median']}")
        print("=" * 42)
    except Exception as e:
        print(f"[App-1] ERROR reading result: {e}")


# ── Setup MQTT client (non-blocking so input still works) ──
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORT, 60)
client.loop_start()   # background thread

# ── Input loop ──
while True:
    print("\n--- Input Data Angka (5 integers) ---")
    numbers = []
    for i in range(5):
        while True:
            try:
                val = int(input(f"  Masukkan angka ke-{i + 1}: "))
                numbers.append(val)
                break
            except ValueError:
                print("  [!] Masukkan angka bulat (integer) saja!")

    payload = json.dumps({"numbers": numbers})
    client.publish(TOPIC_REQ, payload)
    print(f"\n[App-1] Published {numbers} → waiting for App-2 ...")
    time.sleep(2)   # wait for response before next prompt
