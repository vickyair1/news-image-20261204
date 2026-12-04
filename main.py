#!/usr/bin/env python3
"""Entry program for news-image-20261204.

Copies the front page held in this repository (entry.png, drawn in
code by draw.py from the stories in data.py) to /output/entry.png.
Python 3.13, standard library only; no network.

Local run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = OUT_DIR / "entry.png"

MAX_BYTES = 1048576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_png(payload):
    if len(payload) > MAX_BYTES:
        raise SystemExit("entry.png exceeds 1 MiB")
    if payload[:8] != PNG_SIGNATURE or payload[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a PNG")
    width, height = struct.unpack(">II", payload[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"entry.png is {width}x{height}, over the cap")
    return width, height


def main():
    payload = SOURCE.read_bytes()
    width, height = check_png(payload)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    if TARGET.read_bytes() != payload:
        raise SystemExit("copy mismatch")
    print(f"entry.png copied ({len(payload)} bytes, {width}x{height})", file=sys.stderr)


if __name__ == "__main__":
    main()
