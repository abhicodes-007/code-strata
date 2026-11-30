from dataclasses import dataclass

from shop.models import customer, order


@dataclass
class OrderOut:
    order: order.Order
    customer: customer.Customer
