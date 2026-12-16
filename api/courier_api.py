import allure

from data.urls import (
    BASE_URL,
    CREATE_COURIER,
    LOGIN_COURIER,
    DELETE_COURIER
)

@allure.step("Создание курьера")
def create_courier(session, courier_data):
    return session.post(
        f"{BASE_URL}{CREATE_COURIER}",
        json=courier_data
    )

@allure.step("Авторизация курьера")
def login_courier(session, login_data):
    return session.post(
        f"{BASE_URL}{LOGIN_COURIER}",
        json=login_data
    )

@allure.step("Удаление курьера")
def delete_courier(session, courier_id):
    return session.delete(
        f"{BASE_URL}{DELETE_COURIER}{courier_id}"
    )