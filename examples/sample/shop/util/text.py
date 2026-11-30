import re

from shop.models import money


def slugify(s: str) -> str:
    return re.sub(r"\W+", "-", s.lower()) + str(money.cents(0))
