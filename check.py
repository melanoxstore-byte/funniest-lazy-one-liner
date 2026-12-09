#!/usr/bin/env python3
"""Check for the Funniest Lazy One-Liner entry.

Verifies entry.txt matches the chosen one-liner byte-for-byte.
"""

import os
import sys

LINE = "My robot vacuum has cleaned around me for 63 days; yesterday it sighed, docked itself, and left me the dust."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    if not os.path.isfile(path):
        print(f"FAIL: {path} does not exist")
        return 1
    with open(path, "rb") as f:
        data = f.read()
    expected = LINE.encode("utf-8")
    if data != expected:
        print("FAIL: entry.txt does not match the one-liner byte-for-byte")
        print(f"  expected {len(expected)} bytes, got {len(data)} bytes")
        return 1
    print(f"PASS: entry.txt matches the one-liner byte-for-byte ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
