from dataclasses import dataclass

from shop.util import text


@dataclass
class Customer:
    name: str

    def slug(self) -> str:
        return text.slugify(self.name)
