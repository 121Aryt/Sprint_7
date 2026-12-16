from copy import deepcopy
from datetime import date, timedelta

from data.test_data import ORDER_DATA

def generate_order_data(color):
    order_data = deepcopy(ORDER_DATA)

    order_data["deliveryDate"] = (
        date.today() + timedelta(days=1)
    ).isoformat()

    if color:
        order_data["color"] = color

    return order_data