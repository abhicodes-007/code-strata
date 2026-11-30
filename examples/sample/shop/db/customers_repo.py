from shop.db import session
from shop.models import customer


def find(name: str) -> customer.Customer:
    session.connect()
    return customer.Customer(name)
