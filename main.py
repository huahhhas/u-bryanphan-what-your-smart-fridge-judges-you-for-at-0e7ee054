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


MAX_CHARS = 180  # kit gate: one sentence, 1-180 characters


def render() -> str:
    """Return the entry line, refusing anything outside the gate."""
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} chars, gate is 1-{MAX_CHARS}")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(render() + "\n")


if __name__ == "__main__":
    main()
