"""
CASE-11 | REST-API — Mean of Odd Numbers (Client / App-1)
=========================================================
Collects 5 integers from the user and POSTs them to App-2 (Flask).
Displays the mean of odd numbers returned by the server.
Install: pip install requests
"""

import requests

API_URL = "http://127.0.0.1:5011/compute"

print("=== CASE-11: Mean of Odd Numbers via REST-API ===")
numbers = []
for i in range(5):
    while True:
        try:
            numbers.append(int(input(f"Enter integer #{i+1}: ")))
            break
        except ValueError:
            print("[!] Enter a whole number.")

response = requests.post(API_URL, json={"numbers": numbers}, timeout=5)
result   = response.json()

print(f"\n  Input        : {result['input']}")
print(f"  Odd Numbers  : {result['odd_numbers']}")
print(f"  Mean of Odd  : {result['mean_of_odd']}")
