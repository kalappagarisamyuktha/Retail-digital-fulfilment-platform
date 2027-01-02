import os
import uuid

import requests
from flask import Flask, jsonify, request

app = Flask(__name__)

INVENTORY_SERVICE_URL = os.getenv(
    "INVENTORY_SERVICE_URL",
    "http://localhost:5000"
)

NOTIFICATION_SERVICE_URL = os.getenv(
    "NOTIFICATION_SERVICE_URL",
    "http://localhost:5003"
)

orders = {}


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "order-service"
    }), 200


@app.route("/orders", methods=["POST"])
def create_order():

    data = request.get_json(silent=True) or {}

    sku = data.get("sku")
    quantity = data.get("quantity")

    if not sku or not isinstance(sku, str):
        return jsonify({"error": "Valid SKU is required"}), 400

    if (
        isinstance(quantity, bool)
        or not isinstance(quantity, int)
        or quantity <= 0
    ):
        return jsonify({
            "error": "Quantity must be a positive integer"
        }), 400

    try:
        response = requests.get(
            f"{INVENTORY_SERVICE_URL}/inventory/{sku}",
            timeout=3
        )
        response.raise_for_status()
        inventory_data = response.json()

    except requests.RequestException:
        return jsonify({
            "error": "Inventory service is unavailable"
        }), 503

    available_quantity = inventory_data["available_quantity"]

    if available_quantity < quantity:
        return jsonify({
            "error": "Insufficient stock",
            "available_quantity": available_quantity
        }), 409

    order_id = str(uuid.uuid4())[:8].upper()

    order = {
        "order_id": order_id,
        "sku": sku,
        "quantity": quantity,
        "status": "CONFIRMED"
    }

    orders[order_id] = order

    # Generate a notification after confirming the order.
    notification_status = "GENERATED"

    try:
        notification_response = requests.post(
            f"{NOTIFICATION_SERVICE_URL}/notifications",
            json=order,
            timeout=3
        )
        notification_response.raise_for_status()

    except requests.RequestException:
        # Do not cancel a confirmed order just because
        # the notification service is unavailable.
        notification_status = "FAILED"

    order["notification_status"] = notification_status

    return jsonify(order), 201


@app.route("/orders/<order_id>", methods=["GET"])
def get_order(order_id):

    order = orders.get(order_id)

    if order is None:
        return jsonify({"error": "Order not found"}), 404

    return jsonify(order), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
import uuid

import requests
from flask import Flask, jsonify, request

app = Flask(__name__)

INVENTORY_SERVICE_URL = os.getenv(
    "INVENTORY_SERVICE_URL",
    "http://localhost:5000"
)

NOTIFICATION_SERVICE_URL = os.getenv(
    "NOTIFICATION_SERVICE_URL",
    "http://localhost:5003"
)

orders = {}


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "order-service"
    }), 200


@app.route("/orders", methods=["POST"])
def create_order():

    data = request.get_json(silent=True) or {}

    sku = data.get("sku")
    quantity = data.get("quantity")

    if not sku or not isinstance(sku, str):
        return jsonify({"error": "Valid SKU is required"}), 400

    if (
        isinstance(quantity, bool)
        or not isinstance(quantity, int)
        or quantity <= 0
    ):
        return jsonify({
            "error": "Quantity must be a positive integer"
        }), 400

    try:
        response = requests.get(
            f"{INVENTORY_SERVICE_URL}/inventory/{sku}",
            timeout=3
        )
        response.raise_for_status()
        inventory_data = response.json()

    except requests.RequestException:
        return jsonify({
            "error": "Inventory service is unavailable"
        }), 503

    available_quantity = inventory_data["available_quantity"]

    if available_quantity < quantity:
        return jsonify({
            "error": "Insufficient stock",
            "available_quantity": available_quantity
        }), 409

    order_id = str(uuid.uuid4())[:8].upper()

    order = {
        "order_id": order_id,
        "sku": sku,
        "quantity": quantity,
        "status": "CONFIRMED"
    }

    orders[order_id] = order

    # Generate a notification after confirming the order.
    notification_status = "GENERATED"

    try:
        notification_response = requests.post(
            f"{NOTIFICATION_SERVICE_URL}/notifications",
            json=order,
            timeout=3
        )
        notification_response.raise_for_status()

    except requests.RequestException:
        # Do not cancel a confirmed order just because
        # the notification service is unavailable.
        notification_status = "FAILED"

    order["notification_status"] = notification_status

    return jsonify(order), 201


@app.route("/orders/<order_id>", methods=["GET"])
def get_order(order_id):

    order = orders.get(order_id)

    if order is None:
        return jsonify({"error": "Order not found"}), 404

    return jsonify(order), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
