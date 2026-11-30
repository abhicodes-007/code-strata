from shop.accounts import profile
from shop.db import session
from shop.orders import service


def run(args: list[str]) -> int:
    session.connect()
    service.place_order(profile.load(args[0]), [])
    return 0
