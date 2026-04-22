"""
CASE-1 | Socket Programming — Min & Max Calculator (Server)
============================================================
App-2 acts as the TCP server. Receives JSON payload of up to 5 integers,
computes min and max, then sends the result back to App-1.

Run this FIRST before App-1.
"""

import socket
import json

HOST = "127.0.0.1"
PORT = 65432


def compute_min_max(numbers: list) -> dict:
    """Return min and max of a non-empty list of integers."""
    return {"min": min(numbers), "max": max(numbers)}


def start_server() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(1)
        print(f"[App-2] Server listening on {HOST}:{PORT} ...")

        conn, addr = server.accept()
        with conn:
            print(f"[App-2] Connection from {addr}")
            raw = conn.recv(4096)
            numbers = json.loads(raw.decode())
            print(f"[App-2] Received: {numbers}")

            result = compute_min_max(numbers)
            conn.sendall(json.dumps(result).encode())
            print(f"[App-2] Sent result: {result}")


if __name__ == "__main__":
    start_server()
