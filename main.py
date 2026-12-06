#!/usr/bin/env python3
"""Vibe Check entry: write one line naming the vibe this codebase gives off.

The entrypoint is a stdlib-only writer: it writes the entry text to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) and nothing else.
"""

import os

ENTRY = "My codebase gives off the vibe of a photocopier with a guilty conscience: four hundred repos, one line different in each, and a transcript bundle proving a robot did it."


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry length {len(text)} outside 1-199"
    assert "\n" not in text, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read-back check: the file on disk must be byte-identical to the entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match ENTRY"
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
