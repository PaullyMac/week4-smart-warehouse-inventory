from flask import Flask, request, jsonify
from flask_cors import CORS
from .db import fetch_inventory, insert_scan

app = Flask(__name__)
CORS(app)          # allows localhost:3000 → 5001 calls

@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/inventory", methods=["GET"])
def inventory():
    """Return all inventory rows as JSON."""
    return jsonify(fetch_inventory())

@app.route("/rfid-scan", methods=["POST"])
def rfid_scan():
    """
    Expected JSON:
    {
      "sku": "SKU00042",
      "status": "IN" | "OUT",
      "quantity": 5          # optional, default 1
    }
    """
    data = request.get_json(force=True)
    sku     = data.get("sku")
    status  = data.get("status", "IN")
    qty     = int(data.get("quantity", 1))

    if not sku or status.upper() not in ("IN", "OUT"):
        return {"error": "Invalid payload"}, 400

    insert_scan(sku, status, qty)
    return {"result": "logged"}, 201
