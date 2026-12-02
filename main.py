#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — entry program.

Writes one line to /output/entry.txt: the thing a GPS says out loud at the
moment it finally stops trying to place you. The line is a fixed constant;
nothing is read from the network, the git history, or any file outside this
repository. Python 3 standard library only.
"""

import os
import sys

ENTRY = "I have routed convoys through mountain blizzards. You have defeated me in a car park. I quit."

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    # Gate check before writing: UTF-8 text, 1-200 characters, not only
    # whitespace, single line, no trailing whitespace.
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 for ch in text):
        print("entry contains a control character", file=sys.stderr)
        return 1
    if text != text.strip():
        print("entry has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    # Read back and verify the bytes match exactly.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("verification failed: bytes on disk differ", file=sys.stderr)
        return 1

    print(f"wrote {len(written)} bytes to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
