from data.urls import (
    BASE_URL,
    CREATE_COURIER,
    LOGIN_COURIER,
    DELETE_COURIER
)

def create_courier(session, courier_data):
    return session.post(
        f"{BASE_URL}{CREATE_COURIER}",
        json=courier_data
    )

def login_courier(session, login_data):
    return session.post(
        f"{BASE_URL}{LOGIN_COURIER}",
        json=login_data
    )

def delete_courier(session, courier_id):
    return session.delete(
        f"{BASE_URL}{DELETE_COURIER}{courier_id}"
    )