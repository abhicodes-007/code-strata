import hashlib


def digest(raw: str, salt: str) -> str:
    return hashlib.sha256((salt + raw).encode()).hexdigest()
