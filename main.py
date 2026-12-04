#!/usr/bin/env python3
"""Copy the pre-rendered departures-board image to the output directory.

Stdlib only: the grader runs bare Python with no third-party packages.
The image itself is drawn by gen_image.py (PIL) and committed beside
this file as entry.png; this program just verifies and copies it, so
two runs write byte-identical output.
"""

import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "9d9ed241fa3f8843fc3abd1bbc35ba31b3ceb3b2284dff1a893744eb98c3159c"
MAX_BYTES = 1048576
MAX_DIM = 1024


def png_dimensions(data):
    """Read width/height from the PNG IHDR chunk; raise on bad input."""
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    width, height = png_dimensions(data)
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"entry.png is {width}x{height}, over the 1024x1024 limit")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"entry.png sha256 mismatch: {digest}")
    with open(dst, "wb") as fh:
        fh.write(data)
    with open(dst, "rb") as fh:
        written = fh.read()
    if hashlib.sha256(written).hexdigest() != digest:
        raise ValueError("output bytes differ from entry.png after copy")
    print(f"wrote {dst} ({len(data)} bytes, {width}x{height}, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
