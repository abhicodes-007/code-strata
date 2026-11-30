from shop.accounts import profile
from shop.config import settings


def current_user(token: str):
    return profile.load(token) if settings.AUTH_ON else None
