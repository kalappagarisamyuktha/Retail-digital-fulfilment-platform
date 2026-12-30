from flask import Flask, jsonify

app = Flask(__name__)

# Temporary product catalogue.
# We will connect this to PostgreSQL later.

products = {
    "SKU1001": {
        "product_name": "Wireless Mouse",
        "category": "Electronics",
        "price": 799
    },
    "SKU1002": {
        "product_name": "Mechanical Keyboard",
        "category": "Electronics",
        "price": 2499
    },
    "SKU1003": {
        "product_name": "USB-C Cable",
        "category": "Accessories",
        "price": 299
    }
}


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "product-service"
    }), 200


@app.route("/products", methods=["GET"])
def get_all_products():
    return jsonify(products), 200


@app.route("/products/<sku>", methods=["GET"])
def get_product(sku):
    product = products.get(sku)

    if product is None:
        return jsonify({
            "error": "Product not found",
            "sku": sku
        }), 404

    return jsonify({
        "sku": sku,
        **product
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
