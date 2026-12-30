
import sys
from pathlib import Path

SERVICE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SERVICE_ROOT))

from app.main import app


def test_health_endpoint():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_product_in_stock():
    client = app.test_client()

    response = client.get("/inventory/SKU1001")

    assert response.status_code == 200
    assert response.json["in_stock"] is True
    assert response.json["available_quantity"] == 25


def test_product_out_of_stock():
    client = app.test_client()

    response = client.get("/inventory/SKU1003")

    assert response.status_code == 200
    assert response.json["in_stock"] is False


def test_unknown_product():
    client = app.test_client()

    response = client.get("/inventory/UNKNOWN")

    assert response.status_code == 404
