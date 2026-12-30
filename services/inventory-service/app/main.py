
from flask import Flask, jsonify

app = Flask(__name__)

# Temporary in-memory inventory data.
# We will replace this with PostgreSQL in a later phase.
inventory = {
    "SKU1001": {
        "product_name": "Wireless Mouse",
        "available_quantity": 25
    },
    "SKU1002": {
        "product_name": "Mechanical Keyboard",
        "available_quantity": 10
    },
    "SKU1003": {
        "product_name": "USB-C Cable",
        "available_quantity": 0
    }
}


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "inventory-service"
    }), 200


@app.route("/inventory/<sku>", methods=["GET"])
def get_inventory(sku):
    product = inventory.get(sku)

    if product is None:
        return jsonify({
            "error": "Product not found",
            "sku": sku
        }), 404

    return jsonify({
        "sku": sku,
        "product_name": product["product_name"],
        "available_quantity": product["available_quantity"],
        "in_stock": product["available_quantity"] > 0
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
