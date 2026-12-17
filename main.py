"""What the smart fridge drops in the group chat at 2 AM.

The fourth door opening is the joke's engine: the fridge has counted,
and it knows the visitor is hoping new food spawned like loot in a
game. Calling the cheese a save point turns that hope into the
punchline, and it is specific to 2 AM fridge-checking rather than a
generic late-night snack line.
"""

import os
import sys

LINE = (
    "That's visit four since 2 AM. Nothing new has spawned in "
    "here: this isn't a game, and the cheese is not a save point."
)
MAX_CHARS = 180


def check_line(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("the line must be 1 to 180 characters")
    if "\n" in line or not line.isascii():
        raise ValueError("the line must be one ASCII line")


def main() -> int:
    check_line(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(LINE)
        os.chmod("/output/entry.txt", 0o644)
    except OSError as problem:
        print(f"entry.txt not written: {problem}", file=sys.stderr)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
