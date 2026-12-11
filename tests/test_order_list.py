import allure

class TestGetOrderList:

    @allure.title("Получение списка заказов")
    def test_get_order_list_success(
        self, api_session, base_url
    ):
        response = api_session.get(
            f"{base_url}/api/v1/orders"
        )

        assert response.status_code == 200

        response_data = response.json()

        assert "orders" in response_data
        assert isinstance(response_data["orders"], list)