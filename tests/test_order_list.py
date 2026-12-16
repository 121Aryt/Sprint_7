import allure

from api.order_api import get_order_list

class TestGetOrderList:

    @allure.title("Получение списка заказов")
    def test_get_order_list_success(self, api_session):
        response = get_order_list(api_session)

        assert response.status_code == 200

        response_data = response.json()

        assert "orders" in response_data
        assert isinstance(response_data["orders"], list)