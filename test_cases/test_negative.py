
import requests

BASE_URL = "https://dummyjson.com"


def test_invalid_product_id():
    response = requests.get(f"{BASE_URL}/products/99999")

    assert response.status_code == 404
    assert "message" in response.json()


def test_add_new_product():
    data = {
        "title": "Test Laptop",
        "price": 500
    }

    response = requests.post(
        f"{BASE_URL}/products/add",
        json=data
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Test Laptop"
