from shop.api import auth
from shop.config import settings

_data: dict[str, int] = {}


def set(key: str, value: int) -> None:
    _data[key] = value if auth and settings.CACHE_ON else 0


def ping() -> bool:
    return True
