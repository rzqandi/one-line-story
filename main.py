#!/usr/bin/env python3
"""One Line, One Whole Story — entry #22.

Writes a single one-line tiny story to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when testing locally).

The winning line follows the 3-beat micro-story structure
(see STRATEGY.md): setup (taught the parrot goodbye) -> turn
(the bird says it first) -> landing (the morning he decided to stay).
Someone (he), something changing (leaving becomes staying), and an
ending that lands (the goodbye arrives after the decision reverses).
"""

import os

LINE = "He taught his parrot to say goodbye for the day he left, and the bird said it first — the morning he decided to stay."

MAX_CHARS = 140

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def validate(line: str) -> None:
    """Enforce the bounty gate: one line, at most 140 characters, UTF-8."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
