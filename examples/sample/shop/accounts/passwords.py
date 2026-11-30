from shop.config import settings
from shop.util import hashing


def check(raw: str, stored: str) -> bool:
    return hashing.digest(raw, settings.SALT) == stored
