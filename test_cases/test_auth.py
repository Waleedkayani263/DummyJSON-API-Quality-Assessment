
import requests
import pytest

BASE_URL = "https://dummyjson.com"


def test_valid_login():
    data = {
        "username": "emilys",
        "password": "emilyspass"
    }

    response = requests.post(
        f"{BASE_URL}/auth/login",
        json=data
    )

    assert response.status_code == 200
    assert "accessToken" in response.json()


@pytest.mark.parametrize("data", [
    {"username": "emilys", "password": "wrong123"},
    {"username": "emilys"}
])
def test_invalid_login(data):
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json=data
    )

    assert response.status_code == 400
