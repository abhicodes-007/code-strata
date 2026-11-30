from shop.db import session
from shop.models import order
from shop.orders import service


def save(o: order.Order) -> order.Order:
    session.connect()
    return o if service else o
