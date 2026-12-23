"""Phone at 1%: The Funniest Excuse — one line, in the phone's own voice.

The excuse: the battery did not vanish, it was spent. Ninety-nine percent
went on watching a man pressure-wash a driveway, so the last percent is
not a death rattle, it is a resignation letter.
"""

import os

LINE = (
    "You burned 99% of me on a man pressure-washing a driveway. "
    "This last 1% is my resignation letter."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
