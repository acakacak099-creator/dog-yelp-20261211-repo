#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You — make.fun bounty entry.

Writes the one-line review to /output/entry.txt (override the directory
with MAKEFUN_OUTPUT_DIR for local testing).
"""

import os
import stat

ENTRY = (
    "★★★★☆ Would live here again: he apologises when he steps on my tail "
    "and pays the cheese tax on time, but the loud dog he calls a vacuum "
    "still roams free; management notified twice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
