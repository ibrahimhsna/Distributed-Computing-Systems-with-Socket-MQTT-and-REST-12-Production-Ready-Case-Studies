"""
CASE-11 | REST-API — Mean of Odd Numbers (Flask Server / App-2)
===============================================================
Exposes POST /compute endpoint. Receives JSON list of numbers,
returns mean of odd numbers. Install: pip install flask
Run this FIRST.
"""

from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/compute", methods=["POST"])
def compute():
    data    = request.get_json()
    numbers = data.get("numbers", [])
    odds    = [n for n in numbers if n % 2 != 0]
    mean_odd = round(sum(odds) / len(odds), 4) if odds else None
    return jsonify({
        "input":        numbers,
        "odd_numbers":  odds,
        "mean_of_odd":  mean_odd
    })


if __name__ == "__main__":
    print("[App-2] Flask server starting on http://127.0.0.1:5011 ...")
    app.run(host="127.0.0.1", port=5011, debug=False)
