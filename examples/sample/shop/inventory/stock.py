from shop.cache import store
from shop.db import session
from shop.models import product


def reserve(items: list[product.Product]) -> None:
    store.set("reserved", len(items))
    session.connect()
