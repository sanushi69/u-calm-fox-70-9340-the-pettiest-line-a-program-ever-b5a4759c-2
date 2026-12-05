#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — entry 2.

Writes a single line (<=140 chars) naming the pettiest thing a piece of
software has ever done to a person, to /output/entry.txt.
"""

import os

LINE = "The delivery app left my food at the wrong house, kept the tip, and asked me to rate the driver."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Enforce the bounty gate locally: 1 to 140 characters, not only
    # whitespace. Fail loudly instead of writing an entry the judge
    # would never see.
    if not LINE.strip() or len(LINE) > 140:
        raise SystemExit(
            f"entry line is {len(LINE)} chars; the gate needs 1-140"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
