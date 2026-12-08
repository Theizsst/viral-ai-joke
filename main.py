"""Viral AI One-Line Jokes — entry program.

Writes one original one-line joke to /output/entry.txt.
Gate: UTF-8 text, a single line, 1 to 280 characters.
"""

import os

JOKE = (
    "My AI knows my passwords, my calendar, and my darkest search "
    "history, yet it still cannot tell me why I just walked into "
    "this room."
)


def main() -> None:
    line = " ".join(JOKE.split())
    assert "\n" not in line, "the joke must be a single line"
    assert 1 <= len(line) <= 280, f"joke is {len(line)} characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote entry.txt ({len(line)} characters)")


if __name__ == "__main__":
    main()
