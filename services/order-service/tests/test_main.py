import sys
from pathlib import Path
from unittest.mock import patch

SERVICE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SERVICE_ROOT))

from app.main import app


@patch("app.main.requests.post")
@patch("app.main.requests.get")
def test_successful_order(mock_get, mock_post):

    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "available_quantity": 25
    }

    mock_post.return_value.status_code = 201

    client = app.test_client()

    response = client.post(
        "/orders",
        json={"sku": "SKU1001", "quantity": 2}
    )

    assert response.status_code == 201
    assert response.json["status"] == "CONFIRMED"
    assert response.json["notification_status"] == "GENERATED"

    mock_post.assert_called_once()


@patch("app.main.requests.get")
def test_insufficient_stock(mock_get):

    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "available_quantity": 1
    }

    client = app.test_client()

    response = client.post(
        "/orders",
        json={"sku": "SKU1001", "quantity": 5}
    )

    assert response.status_code == 409


def test_invalid_quantity():

    client = app.test_client()

    response = client.post(
        "/orders",
        json={"sku": "SKU1001", "quantity": -2}
    )

    assert response.status_code == 400


@patch("app.main.requests.get")
def test_unknown_product(mock_get):

    import requests

    mock_get.return_value.status_code = 404
    mock_get.return_value.raise_for_status.side_effect = (
        requests.HTTPError("Product not found")
    )

    client = app.test_client()

    response = client.post(
        "/orders",
        json={"sku": "UNKNOWN", "quantity": 1}
    )

    assert response.status_code == 503
