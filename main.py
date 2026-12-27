#!/usr/bin/env python3
"""Forgot Your Password Again: The One-Line Excuse.

Writes the entry line to /output/entry.txt (OUTPUT_DIR overrides
the directory for local testing). The excuse: the old password was
shouted across a supermarket queue by a toddler, so it had to be
changed, and the new one is hiding with the speaker's dignity in
aisle four.
"""
import os

LINE = (
    "I changed it after my toddler shouted the old one across a "
    "supermarket queue, and the new one's hiding with my dignity "
    "in aisle four."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Read back and assert the competition gate: UTF-8, one line,
    # 1-140 characters, not only white space.
    with open(dest, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n"
    assert "\n" not in written.strip()
    assert 1 <= len(written.strip()) <= 140


if __name__ == "__main__":
    main()
