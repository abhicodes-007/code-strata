from shop.log import logger
from shop.mail import sender


def order_placed(o) -> None:
    logger.info("order placed")
    sender.send(o.customer, "order placed")
