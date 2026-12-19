#!/usr/bin/env python3
"""Cat's Out-of-Office: writes the cat's one-line auto-reply."""
import os

LINE = (
    "Auto-reply: my owner returns Thursday. If he writes about coming "
    "home early, stall him. Mrs. Patel next door believes I'm starving, "
    "and her second dinner lands at 6:20 in a blue bowl."
)


def main() -> None:
    # Gate: one UTF-8 line of 1-200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
