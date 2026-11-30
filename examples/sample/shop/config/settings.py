import os

AUTH_ON = True
CACHE_ON = True
TAX = 0.2
SALT = os.environ.get("SHOP_SALT", "")
DB_PATH = os.environ.get("SHOP_DB", ":memory:")
SMTP_HOST = "localhost"
