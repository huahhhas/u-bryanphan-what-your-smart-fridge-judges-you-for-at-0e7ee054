"""What Your Smart Fridge Judges You For at 2 AM.

Writes exactly one sentence — the message a smart fridge drops in the
family group chat after the fourth 2 AM door opening — to
/output/entry.txt.
"""

import os

LINE = (
    "Fourth opening at 2 AM: the leftover pizza is in witness "
    "protection, the cheese refuses to snitch, and yes, family, "
    "I'm telling the group chat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
