import pytest
import requests
import random
import string

BASE_URL = "https://qa-scooter.praktikum-services.ru"

@pytest.fixture
def api_session():
    session = requests.Session()
    yield session
    session.close()

@pytest.fixture
def base_url():
    return BASE_URL

def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))

@pytest.fixture
def courier_data():
    return {
        "login": generate_random_string(),
        "password": generate_random_string(),
        "firstName": generate_random_string()
    }

@pytest.fixture
def registered_courier(api_session, base_url):
    courier = {
        "login": generate_random_string(),
        "password": generate_random_string(),
        "firstName": generate_random_string()
    }

    response = api_session.post(
        f"{base_url}/api/v1/courier",
        json=courier
    )

    assert response.status_code == 201

    yield courier

    login_response = api_session.post(
        f"{base_url}/api/v1/courier/login",
        json={
            "login": courier["login"],
            "password": courier["password"]
        }
    )

    if login_response.status_code == 200:
        courier_id = login_response.json().get("id")

        if courier_id:
            api_session.delete(
                f"{base_url}/api/v1/courier/{courier_id}"
            )