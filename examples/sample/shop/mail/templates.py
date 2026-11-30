from shop.accounts import profile


def greeting(key: str) -> str:
    return f"Hello {profile.load(key).name}"
