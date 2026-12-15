import pytest
import allure

from api.courier_api import login_courier
from data.test_data import COURIER_LOGIN, COURIER_PASSWORD

class TestLoginCourier:

    @allure.title("Успешная авторизация курьера")
    def test_login_courier_success(
        self, api_session, registered_courier
    ):
        response = login_courier(
            api_session,
            {
                "login": registered_courier["login"],
                "password": registered_courier["password"]
            }
        )

        assert response.status_code == 200
        assert isinstance(response.json()["id"], int)

    @allure.title("Авторизация с неправильным логином")
    def test_login_with_wrong_login(
        self, api_session, registered_courier
    ):
        response = login_courier(
            api_session,
            {
                "login": "wronglogin123",
                "password": registered_courier["password"]
            }
        )

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Авторизация с неправильным паролем")
    def test_login_with_wrong_password(
        self, api_session, registered_courier
    ):
        response = login_courier(
            api_session,
            {
                "login": registered_courier["login"],
                "password": "wrongpassword123"
            }
        )

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Авторизация без обязательного поля")
    @pytest.mark.parametrize(
        "missing_field",
        ["login", "password"]
    )
    def test_login_without_required_field(
        self, api_session, registered_courier, missing_field
    ):
        login_data = {
            "login": registered_courier["login"],
            "password": registered_courier["password"]
        }
        login_data.pop(missing_field)

        response = login_courier(api_session, login_data)

        assert response.status_code == 400
        assert response.json()["message"] == (
            "Недостаточно данных для входа"
        )

    @allure.title("Авторизация несуществующего курьера")
    def test_login_nonexistent_courier(self, api_session):
        response = login_courier(
            api_session,
            {
                "login": "nonexistent12345",
                "password": "password12345"
            }
        )

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"