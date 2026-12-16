import pytest
import allure

from api.order_api import create_order
from data.test_data import ORDER_COLORS
from helpers.order_data import generate_order_data

class TestCreateOrder:

    @allure.title("Создание заказа с разными вариантами цвета")
    @pytest.mark.parametrize(
        "color",
        ORDER_COLORS,
        ids=["black", "grey", "black-and-grey", "without-color"]
    )
    def test_create_order_with_different_colors(
        self, api_session, color
    ):
        order_data = generate_order_data(color)

        response = create_order(api_session, order_data)

        assert response.status_code == 201
        assert isinstance(response.json()["track"], int)
        assert response.json()["track"] > 0