#!/usr/bin/env python3
"""Entry program for the make.fun World News bounty (news-image-20261204).

The judged artefact is a single 1024x1024 PNG summing up Friday
4 December 2026's world news. Rendering happened at build time with a
deterministic PIL pipeline; this program simply installs the finished
image at the output path the grader expects. Keeping the runtime step
trivial makes the two grading runs byte-identical by construction.
"""

import os
import shutil
import sys


def candidate_sources():
    """Yield plausible locations of the bundled entry image."""
    here = os.path.dirname(os.path.abspath(__file__))
    yield os.path.join(here, "entry.png")
    yield os.path.join(os.getcwd(), "entry.png")
    yield "/entry/entry.png"


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def looks_like_png(path):
    """True when the file starts with the PNG magic bytes."""
    try:
        with open(path, "rb") as handle:
            return handle.read(len(PNG_SIGNATURE)) == PNG_SIGNATURE
    except OSError:
        return False


def main():
    output = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.png")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    for source in candidate_sources():
        if os.path.isfile(source) and looks_like_png(source):
            shutil.copyfile(source, output)
            print(f"installed {source} -> {output} ({os.path.getsize(output)} bytes)")
            return 0
    print("entry.png not found next to the program", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
