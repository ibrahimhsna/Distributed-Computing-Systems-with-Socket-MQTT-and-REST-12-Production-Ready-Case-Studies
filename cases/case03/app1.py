"""CASE-3 | Socket — Mean & Median Calculator (Client)"""
import socket, json

HOST, PORT = "127.0.0.1", 65434
nums = []
print("=== CASE-3: Mean & Median via Socket ===")
for i in range(5):
    while True:
        try: nums.append(int(input(f"Enter integer #{i+1}: "))); break
        except ValueError: print("[!] Enter a whole number.")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    s.sendall(json.dumps(nums).encode())
    result = json.loads(s.recv(4096).decode())

print(f"\n  Input  : {nums}")
print(f"  Mean   : {result['mean']}")
print(f"  Median : {result['median']}")
