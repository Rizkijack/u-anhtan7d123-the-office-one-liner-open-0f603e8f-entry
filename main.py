"""Office one-liner entry: writes one short joke about office life.

The grader runs this program and reads /output/entry.txt, so the joke
lives in a single constant and every run writes the exact same bytes.
"""

import os
from pathlib import Path

JOKE = (
    "HR launched a wellness app asking how stressed I am, then booked me "
    "into a mandatory stress-management seminar during my lunch break."
)


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(chosen)
    try:
        folder.mkdir(parents=True, exist_ok=True)
        return folder
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    text = JOKE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError("entry text must be 1 to 280 characters")
    target = output_dir() / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
