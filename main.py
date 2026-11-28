#!/usr/bin/env python3
"""Deliver entry.png to /output and prove the copy is intact.

The artwork itself is composed by build_entry.py; this entry point is
what the contest runs. It copies the committed entry.png beside this
file into /output/entry.png and verifies the copy byte-for-byte via
SHA-256, so a truncated or corrupted hand-off fails loudly instead of
being judged.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        print("entry.png is missing next to main.py", file=sys.stderr)
        return 1
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    src_hash = sha256_of(SOURCE)
    dst_hash = sha256_of(DEST)
    if src_hash != dst_hash:
        print(f"copy mismatch: {src_hash} != {dst_hash}", file=sys.stderr)
        return 1
    print(f"delivered {DEST} ({os.path.getsize(DEST)} bytes, "
          f"sha256 {dst_hash})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
