import pytest
import allure

class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(
        self, api_session, base_url, courier_data
    ):
        response = api_session.post(
            f"{base_url}/api/v1/courier",
            json=courier_data
        )

        assert response.status_code == 201
        assert response.json() == {"ok": True}

        login_response = api_session.post(
            f"{base_url}/api/v1/courier/login",
            json={
                "login": courier_data["login"],
                "password": courier_data["password"]
            }
        )

        assert login_response.status_code == 200

        courier_id = login_response.json()["id"]

        api_session.delete(
            f"{base_url}/api/v1/courier/{courier_id}"
        )

    @allure.title("Нельзя создать двух курьеров с одинаковым логином")
    def test_create_two_couriers_with_same_login(
        self, api_session, base_url, registered_courier
    ):
        courier = {
            "login": registered_courier["login"],
            "password": "anotherpassword",
            "firstName": "AnotherName"
        }

        response = api_session.post(
            f"{base_url}/api/v1/courier",
            json=courier
        )

        assert response.status_code == 409
        assert "message" in response.json()

    @allure.title("Нельзя создать курьера без обязательного поля")
    @pytest.mark.parametrize(
        "missing_field",
        ["login", "password"]
    )
    def test_create_courier_without_required_field(
        self, api_session, base_url, courier_data, missing_field
    ):
        courier_data.pop(missing_field)

        response = api_session.post(
            f"{base_url}/api/v1/courier",
            json=courier_data
        )

        assert response.status_code == 400
        assert "message" in response.json()