#!/usr/bin/env python3
"""Entry for make.fun competition news-image-20261203.

Copies the pre-rendered front page (entry.png) to the output directory
that make.fun provides via the MAKEFUN_OUTPUT_DIR environment variable.
Standard library only. Deterministic: byte-for-byte copy.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    out_path = Path(out_dir) / "entry.png"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
