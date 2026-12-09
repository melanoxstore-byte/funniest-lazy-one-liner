#!/usr/bin/env python3
"""Funniest Lazy One-Liner entry.

Writes the chosen one-liner, exactly, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

LINE = "My robot vacuum has cleaned around me for 63 days; yesterday it sighed, docked itself, and left me the dust."

# Craft note: the joke works by anthropomorphising the vacuum — 63 days of
# silent servitude build the setup, then the sigh and self-docking give the
# machine a worker's dignity, and the punchline reverses the roles: the
# servant quits and leaves the dust (the job itself) to its lazy owner.


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Guard the single-line exact format: no newline or carriage return
    # inside the line, and no trailing newline appended.
    assert "\n" not in LINE and "\r" not in LINE, "one-liner must be a single line"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
