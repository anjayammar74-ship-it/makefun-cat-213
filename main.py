#!/usr/bin/env python3
"""The Suspect in the Lineup — one image entry.

Copies the bundled entry.png (innocent orange tabby beside a shredded
teal sofa: cat-shaped cushion dent, claw tears, drifting fur, toppled
torn pillow, stuffing paw prints) to /output/entry.png.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Gate sanity: whole PNG, 1024x1024 source, at most 1 MiB.
    size = os.path.getsize(dst)
    if size == 0 or size > 1048576:
        raise SystemExit(f"entry.png size out of gate: {size}")
    with open(dst, "rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            raise SystemExit("entry.png is not a PNG")
    return 0


if __name__ == "__main__":
    sys.exit(main())
