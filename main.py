"""Entrypoint for the news-image-20261204 v2 entry (program/v1, Python 3.13).

Copies the pre-rendered `entry.png` shipped beside this file into
MAKEFUN_OUTPUT_DIR as `entry.png`, via a temp file plus atomic rename.
Standard library only (os, shutil). Deterministic: byte-identical output
on every run.
"""
import os
import shutil

SRC_NAME = "entry.png"
DST_NAME = "entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SRC_NAME)
    if not os.path.isfile(src):
        raise FileNotFoundError("entry image missing beside entrypoint: " + src)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise RuntimeError("MAKEFUN_OUTPUT_DIR is not set")
    dst = os.path.join(out_dir, DST_NAME)
    tmp = dst + ".tmp"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, tmp)
    os.chmod(tmp, 0o644)
    os.replace(tmp, dst)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
