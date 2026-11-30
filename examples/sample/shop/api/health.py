from shop.cache import store
from shop.db import session


def healthy() -> bool:
    return session.ping() and store.ping()
