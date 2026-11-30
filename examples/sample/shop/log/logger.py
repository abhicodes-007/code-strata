import logging

from shop.config import settings

log = logging.getLogger("shop")
log.setLevel("INFO" if settings.AUTH_ON else "DEBUG")


def info(msg: str) -> None:
    log.info(msg)
