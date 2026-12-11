import pytest
import allure


class TestLoginCourier:

    @allure.title("Успешная авторизация курьера")
    def test_login_courier_success(
        self, api_session, base_url, registered_courier
    ):
        response = api_session.post(
            f"{base_url}/api/v1/courier/login",
            json={
                "login": registered_courier["login"],
                "password": registered_courier["password"]
            }
        )

        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)

    @allure.title("Авторизация с неправильным логином")
    def test_login_with_wrong_login(
        self, api_session, base_url, registered_courier
    ):
        response = api_session.post(
            f"{base_url}/api/v1/courier/login",
            json={
                "login": "wronglogin123",
                "password": registered_courier["password"]
            }
        )

        assert response.status_code == 404
        assert "message" in response.json()

    @allure.title("Авторизация с неправильным паролем")
    def test_login_with_wrong_password(
        self, api_session, base_url, registered_courier
    ):
        response = api_session.post(
            f"{base_url}/api/v1/courier/login",
            json={
                "login": registered_courier["login"],
                "password": "wrongpassword123"
            }
        )

        assert response.status_code == 404
        assert "message" in response.json()

    @allure.title("Авторизация без обязательного поля")
    @pytest.mark.parametrize(
        "missing_field",
        ["login", "password"]
    )
    def test_login_without_required_field(
        self, api_session, base_url, missing_field
    ):
        login_data = {
            "login": "testlogin12345",
            "password": "testpassword12345"
        }

        login_data.pop(missing_field)

        response = api_session.post(
            f"{base_url}/api/v1/courier/login",
            json=login_data
        )

        assert response.status_code == 400
        assert "message" in response.json()

    @allure.title("Авторизация несуществующего курьера")
    def test_login_nonexistent_courier(
        self, api_session, base_url
    ):
        response = api_session.post(
            f"{base_url}/api/v1/courier/login",
            json={
                "login": "nonexistent12345",
                "password": "password12345"
            }
        )

        assert response.status_code == 404
        assert "message" in response.json()
