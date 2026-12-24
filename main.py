"""Empty Mug, 3 PM: The Refill Text — entry program.

Writes the entry text exactly to /output/entry.txt: one short text
from the empty mug itself, demanding a refill by 3:05 PM. The text is
written with no trailing newline, exactly as the bounty gate expects.
"""

import os

TEXT = (
    "URGENT: your mug. I held your coffee, your focus, and your whole "
    "9 AM personality. Now I'm just ceramic. Refill by 3:05 or I "
    "unionize with the teapot."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
