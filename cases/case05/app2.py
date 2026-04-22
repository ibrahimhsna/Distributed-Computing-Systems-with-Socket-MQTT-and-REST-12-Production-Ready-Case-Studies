"""CASE-5 | Socket — Mean of Odd Numbers (Server)"""
import socket, json

HOST, PORT = "127.0.0.1", 65436

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT)); s.listen(1)
    print(f"[App-2] Listening on {HOST}:{PORT} ...")
    conn, _ = s.accept()
    with conn:
        nums = json.loads(conn.recv(4096).decode())
        odds = [n for n in nums if n % 2 != 0]
        mean_odd = round(sum(odds)/len(odds), 4) if odds else None
        result = {"odd_numbers": odds, "mean_of_odd": mean_odd}
        conn.sendall(json.dumps(result).encode())
        print(f"[App-2] Result: {result}")
