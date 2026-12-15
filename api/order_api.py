from data.urls import BASE_URL, CREATE_ORDER, GET_ORDERS

def create_order(session, order_data):
    return session.post(
        f"{BASE_URL}{CREATE_ORDER}",
        json=order_data
    )

def get_order_list(session):
    return session.get(
        f"{BASE_URL}{GET_ORDERS}"
    )