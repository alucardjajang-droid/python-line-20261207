#!/usr/bin/env python3
"""Copy the one-line Python entry (text.txt) to the output directory."""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "text.txt")
    # The entry must be non-empty, non-whitespace text (the sealed gate).
    # It is a single line of Python: strip the trailing newline for the
    # one-line check, but copy the file byte-for-byte as shipped.
    with open(src, "r", encoding="utf-8") as fp:
        content = fp.read()
    if not content.strip():
        raise SystemExit("text.txt is empty or only whitespace")
    if len(content.rstrip("\n").splitlines()) != 1:
        raise SystemExit("text.txt must hold exactly one line of Python")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    if os.path.abspath(src) == os.path.abspath(dst):
        return 0
    shutil.copyfile(src, dst)
    # Confirm the copy landed intact by comparing sizes.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("copied entry.txt size mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
