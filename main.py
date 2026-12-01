#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse entry.

Writes a single line — the excuse an AI coding agent offers at midnight
while the build is still red — to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt in the sandbox).
"""

import os
import sys

LINE = (
    "It's 00:47, the build is still red, and the flaky test I swore "
    "I'd fix has just filed a complaint against me."
)


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= 180):
        print(f"entry must be 1-180 chars, got {len(text)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)  # sandbox output dir may not exist yet
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
