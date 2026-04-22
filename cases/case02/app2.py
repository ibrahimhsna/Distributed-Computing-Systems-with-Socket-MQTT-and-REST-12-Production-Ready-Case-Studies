"""CASE-2 | Socket — Even Number Filter (Server)"""
import socket, json

HOST, PORT = "127.0.0.1", 65433

def filter_even(numbers: list) -> list:
    return [n for n in numbers if n % 2 == 0]

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT)); s.listen(1)
    print(f"[App-2] Listening on {HOST}:{PORT} ...")
    conn, addr = s.accept()
    with conn:
        numbers = json.loads(conn.recv(4096).decode())
        print(f"[App-2] Received: {numbers}")
        result = {"even_numbers": filter_even(numbers)}
        conn.sendall(json.dumps(result).encode())
        print(f"[App-2] Sent: {result}")
