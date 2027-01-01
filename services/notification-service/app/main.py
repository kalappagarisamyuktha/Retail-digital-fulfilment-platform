from datetime import datetime, timezone

from flask import Flask, jsonify, request

app = Flask(__name__)

# Temporary in-memory notification storage.
# We will move this to PostgreSQL later.
notifications = []


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "notification-service"
    }), 200


@app.route("/notifications", methods=["POST"])
def create_notification():

    data = request.get_json(silent=True) or {}

    required_fields = [
        "order_id",
        "sku",
        "quantity",
        "status"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"Missing required field: {field}"
            }), 400

    notification = {
        "notification_id": len(notifications) + 1,
        "order_id": data["order_id"],
        "sku": data["sku"],
        "quantity": data["quantity"],
        "message": (
            f"Your order {data['order_id']} "
            f"has been {data['status']}."
        ),
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    notifications.append(notification)

    print(f"NOTIFICATION GENERATED: {notification}", flush=True)

    return jsonify({
        "message": "Notification generated successfully",
        "notification": notification
    }), 201


@app.route("/notifications", methods=["GET"])
def get_notifications():
    return jsonify({
        "notifications": notifications,
        "total": len(notifications)
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)
