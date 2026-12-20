#!/usr/bin/env python3
"""Toddler's One-Line Negotiation.

Craft note: opening on "Deal:" frames the toddler as a tiny contract
lawyer, while "I go bed" and "my eyes do the sleepy thing" keep the
grammar genuinely toddler rather than adult-written cute. Trading sleep
for a story tonight and no peas tomorrow shows the negotiation reaching
across the whole next day, which is exactly how toddlers bargain.
"""

import os

LINE = (
    "Deal: I go bed after one more story, no peas tomorrow, and you "
    "stay till my eyes do the sleepy thing."
)

assert len(LINE) <= 120
assert LINE.endswith(".")
assert LINE.count(".") == 1
assert "!" not in LINE and "?" not in LINE and "\n" not in LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
