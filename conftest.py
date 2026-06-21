import pytest
import requests
from constants import BASE_URL
from utils import generate_random_email


@pytest.fixture
def user_payload():
    email = generate_random_email()
    payload = {
        "email": email,
        "password": "123",
        "name": "ТестовТестин"
    }
    yield payload
    login_payload = {"email": email, "password": "123"}
    login_response = requests.post(f'{BASE_URL}/api/auth/login', data=login_payload)
    token = login_response.json().get("accessToken")
    if token:
        headers = {"Authorization": token}
        requests.delete(f'{BASE_URL}/api/auth/user', headers=headers)


@pytest.fixture
def registered_user():
    email = generate_random_email()
    payload = {
        "email": email,
        "password": "123",
        "name": "ТестовТестин"
    }
    requests.post(f'{BASE_URL}/api/auth/register', data=payload)
    yield payload
    login_payload = {"email": email, "password": "123"}
    login_response = requests.post(f'{BASE_URL}/api/auth/login', data=login_payload)
    token = login_response.json().get("accessToken")
    if token:
        headers = {"Authorization": token}
        requests.delete(f'{BASE_URL}/api/auth/user', headers=headers)


@pytest.fixture
def ingredient_ids():
    response = requests.get(f'{BASE_URL}/api/ingredients')
    ingredients = response.json()["data"]
    return [ingredients[0]["_id"], ingredients[1]["_id"]]
