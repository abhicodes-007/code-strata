import sys
from shop.cli import commands


def main() -> int:
    return commands.run(sys.argv[1:])
