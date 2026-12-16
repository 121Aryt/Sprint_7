import allure

from data.urls import BASE_URL, CREATE_ORDER, GET_ORDERS

@allure.step("Создание заказа")
def create_order(session, order_data):
    return session.post(
        f"{BASE_URL}{CREATE_ORDER}",
        json=order_data
    )

@allure.step("Получение списка заказов")
def get_order_list(session):
    return session.get(
        f"{BASE_URL}{GET_ORDERS}"
    )