#!/usr/bin/env python3
"""news-image-20261129 entrypoint (standard library only).

Copies the pre-rendered 1024x1024 poster entry.png shipped in this
repository to $MAKEFUN_OUTPUT_DIR/entry.png, after checking the PNG
magic bytes and the 1 MiB size limit. Deterministic: both runs write
the same bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.exists(SRC):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    with open(SRC, "rb") as f:
        head = f.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
