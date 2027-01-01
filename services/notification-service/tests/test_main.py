import sys
from pathlib import Path

SERVICE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SERVICE_ROOT))

from app.main import app, notifications


def setup_function():
    notifications.clear()


def test_health_endpoint():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["service"] == "notification-service"


def test_create_notification():
    client = app.test_client()

    response = client.post(
        "/notifications",
        json={
            "order_id": "ORD1001",
            "sku": "SKU1001",
            "quantity": 2,
            "status": "CONFIRMED"
        }
    )

    assert response.status_code == 201
    assert response.json["notification"]["order_id"] == "ORD1001"


def test_get_notifications():
    client = app.test_client()

    client.post(
        "/notifications",
        json={
            "order_id": "ORD1002",
            "sku": "SKU1002",
            "quantity": 1,
            "status": "CONFIRMED"
        }
    )

    response = client.get("/notifications")

    assert response.status_code == 200
    assert response.json["total"] == 1


def test_missing_order_id():
    client = app.test_client()

    response = client.post(
        "/notifications",
        json={
            "sku": "SKU1001",
            "quantity": 2,
            "status": "CONFIRMED"
        }
    )

    assert response.status_code == 400
