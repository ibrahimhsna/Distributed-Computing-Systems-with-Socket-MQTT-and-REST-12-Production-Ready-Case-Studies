"""
CASE-1 | Socket Programming — Min & Max Calculator (Client)
============================================================
App-1 collects up to 5 integers from the user, sends them to App-2
via TCP socket, and displays the min/max result returned by App-2.

Run App-2 (server) FIRST, then run this.
"""

import socket
import json

HOST = "127.0.0.1"
PORT = 65432
MAX_NUMBERS = 5


def collect_input() -> list:
    numbers = []
    print("=== CASE-1: Min & Max via Socket ===")
    for i in range(MAX_NUMBERS):
        while True:
            try:
                val = int(input(f"Enter integer #{i + 1}: "))
                numbers.append(val)
                break
            except ValueError:
                print("[!] Invalid input. Please enter a whole number.")
    return numbers


def send_and_receive(numbers: list) -> dict:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        s.sendall(json.dumps(numbers).encode())
        raw = s.recv(4096)
    return json.loads(raw.decode())


def main() -> None:
    numbers = collect_input()
    print(f"\n[App-1] Sending {numbers} to App-2 ...")
    result = send_and_receive(numbers)
    print("\n========== RESULT FROM APP-2 ==========")
    print(f"  Input   : {numbers}")
    print(f"  Minimum : {result['min']}")
    print(f"  Maximum : {result['max']}")
    print("========================================")


if __name__ == "__main__":
    main()
