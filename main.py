#!/usr/bin/env python3
"""Entrypoint for the make.fun news-image-20261128 entry.

Copies the pre-rendered entry.png (committed in this repo) to the output
directory. Standard library only, no network, deterministic: the output
is a byte-identical copy of the committed image.
"""
import os
import shutil
import struct
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
MAX_BYTES = 1024 * 1024
MAX_DIM = 1024


def png_dimensions(path):
    """Read width/height from a PNG IHDR chunk (stdlib only)."""
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file: %s" % path)
    if header[12:16] != b"IHDR":
        raise ValueError("missing PNG IHDR chunk: %s" % path)
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def resolve_out_dir():
    """Output directory: MAKEFUN_OUTPUT_DIR when set, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not out_dir:
        out_dir = "/output"
    return out_dir


def main():
    if not os.path.isfile(SRC):
        print("missing committed entry image: %s" % SRC, file=sys.stderr)
        raise SystemExit(1)
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        print("entry.png too large: %d bytes (max %d)" % (size, MAX_BYTES),
              file=sys.stderr)
        raise SystemExit(1)
    width, height = png_dimensions(SRC)
    if width > MAX_DIM or height > MAX_DIM:
        print("entry.png too big: %dx%d (max %dx%d)"
              % (width, height, MAX_DIM, MAX_DIM), file=sys.stderr)
        raise SystemExit(1)
    out_dir = resolve_out_dir()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    print("wrote %s (%dx%d, %d bytes)" % (dst, width, height, size))


if __name__ == "__main__":
    main()
