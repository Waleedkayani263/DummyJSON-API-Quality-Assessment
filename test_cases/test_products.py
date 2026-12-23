
import requests

BASE_URL = "https://dummyjson.com"


def test_get_all_products():
    response = requests.get(f"{BASE_URL}/products")
    assert response.status_code == 200
    assert len(response.json()["products"]) > 0


def test_get_single_product():
    response = requests.get(f"{BASE_URL}/products/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_search_products():
    response = requests.get(f"{BASE_URL}/products/search?q=phone")
    assert response.status_code == 200
    assert len(response.json()["products"]) > 0


def test_limit_products():
    response = requests.get(f"{BASE_URL}/products?limit=5")
    assert response.status_code == 200
    assert len(response.json()["products"]) == 5



def test_zero_limit():
    response = requests.get(f"{BASE_URL}/products?limit=0")

    assert response.status_code == 200
    assert len(response.json()["products"]) == response.json()["total"]



def test_skip_products():
    response = requests.get(f"{BASE_URL}/products?limit=5&skip=5")
    assert response.status_code == 200
    assert response.json()["skip"] == 5
    assert response.json()["products"][0]["id"] == 6
