from shop.db import session
from shop.models import customer


def load(key: str) -> customer.Customer:
    session.connect()
    return customer.Customer(key)
