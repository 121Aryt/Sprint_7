import pytest
import allure

from api.courier_api import create_courier
from data.test_data import COURIER_LOGIN, COURIER_PASSWORD

class TestCourier:

    @allure.title("Создание курьера с корректными данными")
    def test_create_courier_success(self, api_session, courier_data):
        response = create_courier(api_session, courier_data)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Создание двух курьеров с одинаковым логином")
    def test_create_duplicate_courier(
        self, api_session, registered_courier
    ):
        response = create_courier(api_session, registered_courier)

        assert response.status_code == 409
        assert response.json()["message"] == (
            "Этот логин уже используется. Попробуйте другой."
        )

    @allure.title("Создание курьера без обязательного поля")
    @pytest.mark.parametrize(
        "missing_field",
        ["login", "password"]
    )
    def test_create_courier_without_required_field(
        self, api_session, courier_data, missing_field
    ):
        courier_data.pop(missing_field)

        response = create_courier(api_session, courier_data)

        assert response.status_code == 400
        assert response.json()["message"] == (
            "Недостаточно данных для создания учетной записи"
        )