"""CASE-3 | Socket — Mean & Median Calculator (Server)"""
import socket, json

HOST, PORT = "127.0.0.1", 65434

def compute_mean(nums): return round(sum(nums)/len(nums), 4)
def compute_median(nums):
    s = sorted(nums); n = len(s)
    return (s[n//2-1]+s[n//2])/2.0 if n%2==0 else s[n//2]

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT)); s.listen(1)
    print(f"[App-2] Listening on {HOST}:{PORT} ...")
    conn, _ = s.accept()
    with conn:
        nums = json.loads(conn.recv(4096).decode())
        result = {"mean": compute_mean(nums), "median": compute_median(nums)}
        conn.sendall(json.dumps(result).encode())
        print(f"[App-2] Result: {result}")
