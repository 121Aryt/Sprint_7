import pytest
import allure
from datetime import date, timedelta

class TestCreateOrder:

    @allure.title("Создание заказа с разными вариантами цвета")
    @pytest.mark.parametrize(
        "color",
        [
            pytest.param(["BLACK"], id="black"),
            pytest.param(["GREY"], id="grey"),
            pytest.param(["BLACK", "GREY"], id="black-and-grey"),
            pytest.param(None, id="without-color")
        ]
    )
    def test_create_order_with_different_colors(
        self, api_session, base_url, color
    ):

        order_data = {
            "firstName": "Иван",
            "lastName": "Иванов",
            "address": "Москва, улица Пушкина, 10",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": (
                date.today() + timedelta(days=1)
            ).isoformat(),
            "comment": "Тестовый заказ"
        }

        if color is not None:
            order_data["color"] = color

        response = api_session.post(
            f"{base_url}/api/v1/orders",
            json=order_data
        )

        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)
        assert response.json()["track"] > 0