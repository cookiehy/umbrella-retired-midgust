"""Your umbrella broke in the rain: its one-sentence excuse.

Not quitting: retiring mid-storm after a hundred drizzles of unpaid
overtime, and gifting the 9am meeting a dramatic entrance.
"""

import os
from pathlib import Path

LINE = (
    "I didn't quit in that gust, I retired mid-storm after a hundred "
    "drizzles of unpaid overtime, and frankly your 9am meeting needed "
    "a dramatic entrance."
)


def output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    output_path().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
