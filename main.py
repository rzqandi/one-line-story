#!/usr/bin/env python3
"""Entry #22 round 3 — One Line, One Whole Story.

Writes the one-line story to $OUTPUT_DIR/entry.txt
(default /output/entry.txt): exactly one line, UTF-8, no trailing newline.
"""
import os

LINE = "He wrote her a letter every day for a year, and on the day he stopped, she finally wrote back \u2014 to say she had moved away in March."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
