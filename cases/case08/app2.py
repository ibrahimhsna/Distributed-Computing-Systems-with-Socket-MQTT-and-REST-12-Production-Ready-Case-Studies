"""
CASE-8 | MQTT — Mean & Median Calculator (Processing Engine / App-2)
=====================================================================
Subscribes to uts/ibrahim/numbers, computes Mean & Median,
publishes result back to uts/ibrahim/results.

Architecture: Dual-Topic RPC over MQTT
Run this FIRST — App-2 must be listening before App-1 publishes.
"""

import json
import paho.mqtt.client as mqtt

BROKER       = "broker.hivemq.com"
PORT         = 1883
TOPIC_TERIMA = "uts/ibrahim/numbers"   # Incoming request from App-1
TOPIC_KIRIM  = "uts/ibrahim/results"   # Outgoing response to App-1


def calculate_mean(data: list) -> float:
    """Arithmetic mean of a list of numbers."""
    return round(sum(data) / len(data), 4)


def calculate_median(data: list) -> float:
    """
    Median of a list of numbers.
    Works for both even-length and odd-length lists.
    """
    n = len(data)
    s = sorted(data)
    if n % 2 == 0:
        return (s[n // 2 - 1] + s[n // 2]) / 2.0
    return float(s[n // 2])


def on_connect(client, userdata, flags, reason_code, properties):
    client.subscribe(TOPIC_TERIMA)
    print(f"[App-2] Connected. Subscribed to '{TOPIC_TERIMA}'. Waiting ...")


def on_message(client, userdata, msg):
    try:
        payload     = json.loads(msg.payload.decode())
        angka_list  = payload["numbers"]
        print(f"[App-2] Received numbers: {angka_list}")

        mean_val   = calculate_mean(angka_list)
        median_val = calculate_median(angka_list)

        result = json.dumps({
            "original_list": angka_list,
            "mean":   mean_val,
            "median": median_val
        })
        client.publish(TOPIC_KIRIM, result)
        print(f"[App-2] Published → Mean={mean_val}, Median={median_val}")

    except Exception as e:
        print(f"[App-2] ERROR: {e}")


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORT, 60)
client.loop_forever()   # blocking — keeps server alive indefinitely
