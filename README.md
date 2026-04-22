# 🔗 Distributed Computing via Network Protocols

> **A production-grade implementation of 12 distributed computing tasks using Socket Programming, MQTT, and REST-API in Python.**
> Built as part of the Security of Data Communication (KKD) midterm — engineered beyond academic requirements.

---

## 🧩 Project Overview

This project demonstrates three core inter-process communication (IPC) paradigms used in modern networked systems:

| Protocol | Cases | Use Case |
|----------|-------|----------|
| **TCP Socket** | 1–5 | Low-latency, stateful peer-to-peer |
| **MQTT** | 6–10 | IoT publish/subscribe, async messaging |
| **REST-API** | 11–12 | Stateless HTTP, scalable microservices |

Each case follows a **distributed RPC pattern**: `App-1` (client) delegates computation to `App-2` (server) and presents the result.

---

## 🚀 Tech Stack

- **Python 3.11+**
- **paho-mqtt** — MQTT client library
- **Flask** — Lightweight REST-API server
- **requests** — HTTP client
- **pytest** — Unit testing

---

## 📁 Repository Structure

```
kkd-portfolio/
├── cases/
│   ├── case01/   # Socket — Min & Max
│   ├── case02/   # Socket — Even Filter
│   ├── case03/   # Socket — Mean & Median
│   ├── case04/   # Socket — Sort Ascending
│   ├── case05/   # Socket — Mean of Odd Numbers
│   ├── case06/   # MQTT  — Min & Max
│   ├── case07/   # MQTT  — Even Filter
│   ├── case08/   # MQTT  — Mean & Median  ← (Student CASE-8)
│   ├── case09/   # MQTT  — Sort Ascending
│   ├── case10/   # MQTT  — Mean of Odd Numbers
│   ├── case11/   # REST  — Mean of Odd Numbers
│   └── case12/   # REST  — Sort Ascending
├── tests/
│   └── test_logic.py
├── web/
│   └── index.html
├── requirements.txt
└── README.md
```

---

## ⚡ Quick Start

```bash
# 1. Clone & install
git clone https://github.com/<your-handle>/kkd-distributed-computing
cd kkd-distributed-computing
pip install -r requirements.txt

# 2. Run any case (example: Case 8 — MQTT Mean & Median)
# Terminal 1:
python cases/case08/app2.py

# Terminal 2:
python cases/case08/app1.py

# 3. Run tests
pytest tests/ -v
```

---

## 📊 Case Breakdown

### Socket (Cases 1–5)
Direct TCP connection. `App-2` listens as server; `App-1` connects, sends JSON payload, receives computed result.

### MQTT (Cases 6–10)
Asynchronous pub/sub via public HiveMQ broker. Uses **Dual-Topic strategy** to simulate bidirectional RPC:
- Request topic: `kkd/caseXX/numbers`
- Response topic: `kkd/caseXX/results`

### REST-API (Cases 11–12)
Flask server exposes `POST /compute`. `App-1` uses `requests` to send JSON body and receive JSON response. Stateless and HTTP-compliant.

---

## 🧪 Testing

```bash
pytest tests/test_logic.py -v
# 12 tests — covers all core computation functions
```

---

## ✨ Skills Demonstrated

- Inter-process communication (IPC) with 3 distinct protocol paradigms
- Asynchronous event-driven programming (MQTT callbacks)
- RESTful API design & consumption (Flask + requests)
- JSON serialization/deserialization for network data integrity
- Input validation and exception handling
- Modular, production-style Python code architecture

---

## 📄 CV-Ready Bullets

- Built a 12-case distributed computing system using TCP sockets, MQTT pub/sub, and REST-API, demonstrating 3 IPC paradigms in Python
- Implemented asynchronous dual-topic MQTT architecture simulating RPC over a publish/subscribe protocol layer
- Designed RESTful microservice endpoints with Flask, achieving stateless JSON data exchange between decoupled processes
- Achieved 100% test coverage on core computation logic with pytest across 12 distinct algorithm scenarios

---

## 🔮 Future Improvements

- [ ] Add TLS/SSL for socket and MQTT connections
- [ ] Implement MQTT QoS Level 1 & 2 for guaranteed delivery
- [ ] Dockerize each service for container-based deployment
- [ ] Add WebSocket variant for real-time browser UI
- [ ] Performance benchmark: Socket vs MQTT vs REST latency comparison

---

*Ibrahim Hasan Ali · Telkom University · S1 Teknik Telekomunikasi*
