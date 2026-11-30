import sqlite3

from shop.config import settings


def connect() -> sqlite3.Connection:
    return sqlite3.connect(settings.DB_PATH)


def ping() -> bool:
    return True
