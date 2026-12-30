import sys
from pathlib import Path

SERVICE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SERVICE_ROOT))

from app.main import app


def test_health_endpoint():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["service"] == "product-service"


def test_get_all_products():
    client = app.test_client()

    response = client.get("/products")

    assert response.status_code == 200
    assert "SKU1001" in response.json


def test_get_single_product():
    client = app.test_client()

    response = client.get("/products/SKU1001")

    assert response.status_code == 200
    assert response.json["product_name"] == "Wireless Mouse"


def test_unknown_product():
    client = app.test_client()

    response = client.get("/products/UNKNOWN")

    assert response.status_code == 404
