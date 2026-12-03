#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry.

Writes the one line a navigation device says out loud at the moment it
finally gives up on you, to /output/entry.txt.
Gate (RULES.txt): UTF-8 text, 1-200 characters, not only whitespace.
Stdlib only, deterministic, no network.
"""

import os
import sys

ENTRY = "In 200 metres, I stop caring."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> int:
    entry = ENTRY
    if not entry or not entry.strip():
        print("gate fail: entry is empty or whitespace only", file=sys.stderr)
        return 1
    if entry != entry.strip():
        print("gate fail: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("gate fail: entry must be a single line", file=sys.stderr)
        return 1
    if len(entry) > MAX_CHARS:
        print("gate fail: entry is %d chars, over the 200-char gate" % len(entry), file=sys.stderr)
        return 1
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError:
        print("gate fail: entry is not valid text", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
