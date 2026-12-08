"""Houseplant's one-line review of its caretaker.

Writes a single line (<=199 chars) to /output/entry.txt, the review
the houseplant would give its human, in the plant's own voice.
"""

import os
from pathlib import Path

LINE = (
    "He waters me the way he answers texts: a panicked flood after "
    "three silent weeks, then acts betrayed when I drop a leaf."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, must be 1-199"
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
