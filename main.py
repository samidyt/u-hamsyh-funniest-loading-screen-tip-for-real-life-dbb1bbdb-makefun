#!/usr/bin/env python3
"""make.fun entry: Funniest Loading Screen Tip for Real Life Wins.

Writes one loading screen tip about surviving everyday adult life
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

TIP = "Tip: that chair in your bedroom is not a wardrobe, but your clean laundry disagrees."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TIP)
    return 0


if __name__ == "__main__":
    sys.exit(main())
