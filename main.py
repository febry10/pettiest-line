#!/usr/bin/env python3
"""pettiest-line: writes the pettiest line a program ever delivered."""

import os

LINE = "The spellchecker has underlined my own name in red every single day for six years."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    # Validate the entry before writing: 1-140 characters, a single line,
    # and not only whitespace (the competition gate).
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"

    output_path = OUTPUT_PATH
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
