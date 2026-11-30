from dataclasses import dataclass

from shop.billing import pricing
from shop.models import customer, product


@dataclass
class Order:
    customer: customer.Customer
    items: list[product.Product]
    total: float = 0.0

    def repriced(self) -> float:
        return sum(pricing.price(i) for i in self.items)
