"""CASE-2 | Socket — Even Number Filter (Client)"""
import socket, json

HOST, PORT = "127.0.0.1", 65433
numbers = []
print("=== CASE-2: Even Number Filter via Socket ===")
for i in range(5):
    while True:
        try:
            numbers.append(int(input(f"Enter integer #{i+1}: "))); break
        except ValueError: print("[!] Enter a whole number.")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    s.sendall(json.dumps(numbers).encode())
    result = json.loads(s.recv(4096).decode())

print(f"\n  Input        : {numbers}")
print(f"  Even Numbers : {result['even_numbers']}")
