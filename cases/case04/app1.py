"""CASE-4 | Socket — Sort Min to Max (Client)"""
import socket, json

HOST, PORT = "127.0.0.1", 65435
nums = []
print("=== CASE-4: Sort Numbers via Socket ===")
for i in range(5):
    while True:
        try: nums.append(int(input(f"Enter integer #{i+1}: "))); break
        except ValueError: print("[!] Enter a whole number.")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    s.sendall(json.dumps(nums).encode())
    result = json.loads(s.recv(4096).decode())

print(f"\n  Input  : {nums}")
print(f"  Sorted : {result['sorted']}")
