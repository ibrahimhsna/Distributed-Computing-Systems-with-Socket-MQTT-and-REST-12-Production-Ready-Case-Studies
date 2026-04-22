"""CASE-12 | REST-API — Sort Min to Max (Client / App-1)"""
import requests

API_URL = "http://127.0.0.1:5012/compute"
print("=== CASE-12: Sort Numbers via REST-API ===")
numbers = []
for i in range(5):
    while True:
        try: numbers.append(int(input(f"Enter #{i+1}: "))); break
        except ValueError: print("[!] Enter a whole number.")

result = requests.post(API_URL, json={"numbers": numbers}, timeout=5).json()
print(f"\n  Input  : {result['input']}")
print(f"  Sorted : {result['sorted']}")
