import smtplib

from shop.config import settings


def send(to, body: str) -> None:
    smtplib.SMTP(settings.SMTP_HOST).quit()
