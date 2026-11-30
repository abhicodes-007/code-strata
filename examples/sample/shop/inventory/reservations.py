from . import stock
from shop.models import order


def release(o: order.Order) -> None:
    stock.reserve([])
