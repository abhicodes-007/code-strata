from __future__ import annotations

from typing import TYPE_CHECKING

from shop.billing import pricing
from shop.db import orders_repo
from shop.inventory import stock
from shop.models import order, product
from shop.orders import events

if TYPE_CHECKING:
    from shop.api import schemas


def place_order(customer, items: list[product.Product]) -> order.Order:
    total = sum(pricing.price(i) for i in items)
    stock.reserve(items)
    placed = orders_repo.save(order.Order(customer, items, total))
    events.order_placed(placed)
    return placed


def as_schema(o: order.Order) -> schemas.OrderOut: ...
