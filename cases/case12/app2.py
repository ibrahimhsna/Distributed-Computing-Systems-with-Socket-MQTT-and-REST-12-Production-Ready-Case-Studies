"""
CASE-12 | REST-API — Sort Min to Max (Flask Server / App-2)
===========================================================
Exposes POST /compute endpoint. Receives JSON list of numbers,
returns sorted list from minimum to maximum.
"""

from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/compute", methods=["POST"])
def compute():
    data    = request.get_json()
    numbers = data.get("numbers", [])
    return jsonify({
        "input":  numbers,
        "sorted": sorted(numbers)
    })


if __name__ == "__main__":
    print("[App-2] Flask server starting on http://127.0.0.1:5012 ...")
    app.run(host="127.0.0.1", port=5012, debug=False)
