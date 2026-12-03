#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry writer.

Writes a single sales line to /output/entry.txt: a year-long calendar
pitched, dead straight, to a mayfly — the closing nudge ("take your time")
is the punch, since the buyer has about a day to live.
"""
import os
import sys

ENTRY = "Sir, for a mayfly this calendar is only $2 and covers the whole year \u2014 take your time."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Gate: UTF-8 text, 1-199 characters, single non-blank line.
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} outside 1-199"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be blank"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "readback mismatch"
    return 0


if __name__ == "__main__":
    sys.exit(main())
