import pytest
import requests

from api.courier_api import create_courier, login_courier, delete_courier
from helpers.generators import generate_courier_data

@pytest.fixture
def api_session():
    session = requests.Session()
    yield session
    session.close()

@pytest.fixture
def courier_data():
    return generate_courier_data()

@pytest.fixture
def registered_courier(api_session):
    courier = generate_courier_data()

    response = create_courier(api_session, courier)

    if response.status_code != 201:
        raise RuntimeError(
            f"Не удалось создать тестового курьера: "
            f"{response.status_code}, {response.text}"
        )

    yield courier

    login_response = login_courier(
        api_session,
        {
            "login": courier["login"],
            "password": courier["password"]
        }
    )

    if login_response.status_code == 200:
        courier_id = login_response.json().get("id")

        if courier_id:
            delete_courier(api_session, courier_id)