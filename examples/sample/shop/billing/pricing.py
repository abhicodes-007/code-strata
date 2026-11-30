from shop.config import settings
from shop.models import product


def price(p: product.Product) -> float:
    return p.cents / 100 * (1 + settings.TAX)
