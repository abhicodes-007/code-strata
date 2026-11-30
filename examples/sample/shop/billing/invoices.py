from shop.api import schemas
from shop.mail import sender
from shop.models import order


def render(o: order.Order) -> schemas.OrderOut:
    sender.send(o.customer, "invoice")
    return schemas.OrderOut(o, o.customer)
