"""CASE-4 | Socket — Sort Min to Max (Server)"""
import socket, json

HOST, PORT = "127.0.0.1", 65435

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT)); s.listen(1)
    print(f"[App-2] Listening on {HOST}:{PORT} ...")
    conn, _ = s.accept()
    with conn:
        nums = json.loads(conn.recv(4096).decode())
        result = {"sorted": sorted(nums)}
        conn.sendall(json.dumps(result).encode())
        print(f"[App-2] Sorted: {result['sorted']}")
