#!/usr/bin/env python3
"""The Saturday Briefing -- news-image-20261128 v3a.

Writes the pre-rendered entry image to /output/entry.png. The image sums
up world news of Saturday 28 November 2026: a masthead naming the day, three
lead scenes (Kunar school blast, Taiwan local elections, Black Friday
record sales), a six-number strip, 41 dated stories across 10 regions, a
world map with numbered pins, a UTC timeline and a date-check box.

The program only copies entry.png (which lives in this repository) and
verifies the copy, so both graded runs write byte-identical output.
Python 3.13, standard library only.
"""
import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")
MAX_BYTES = 1048576
EXPECT_W, EXPECT_H = 1024, 1024


def main():
    with open(SRC, "rb") as f:
        data = f.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit("entry.png is not a PNG file")
    if len(data) > MAX_BYTES:
        sys.exit("entry.png exceeds the 1 MiB limit")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECT_W, EXPECT_H):
        sys.exit("entry.png is %dx%d, expected 1024x1024" % (width, height))
    os.makedirs(DST_DIR, exist_ok=True)
    with open(DST, "wb") as f:
        f.write(data)
    with open(DST, "rb") as f:
        back = f.read()
    digest = hashlib.sha256(data).hexdigest()
    if hashlib.sha256(back).hexdigest() != digest:
        sys.exit("copy verification failed: /output/entry.png differs")
    print("wrote %s: %d bytes, sha256 %s" % (DST, len(data), digest))


if __name__ == "__main__":
    main()
