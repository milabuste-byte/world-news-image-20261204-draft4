#!/usr/bin/env python3
"""Submitted program for make.fun World News Bounty (news-image-20261204).

Simplest legal deterministic program: copies the repo-held entry.png to
/output/entry.png. Rendering happens at build time locally
(pipeline/render.py); this program does no rendering, no network, no clock,
no randomness — two runs write byte-identical output by construction.

Repo layout expected at submission:
    main.py     (this file, at repo root)
    entry.png   (final 1024x1024 PNG, <= 1 MiB, rendered locally)
    LICENSE     (OSI-approved licence)
"""
import os
import shutil
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = "/output/entry.png"


def main():
    if not os.path.isfile(SRC):
        print(f"entry.png not found next to main.py: {SRC}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"copied {SRC} -> {DST} ({os.path.getsize(DST)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
