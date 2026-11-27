#!/usr/bin/env python3
"""Entry program for the news-image-20261127 bounty.

Copies the pre-rendered 27 November 2026 world-news poster (poster.png,
drawn by render_poster.py from wire and press reports checked on the
day) to /output/entry.png, where the grader expects it. Standard
library only: the grading container installs nothing and has no
network, so the program copies the image the repository holds instead
of drawing it there. MAKEFUN_OUTPUT_DIR overrides /output when running
locally, and --out picks a different file to write. The copy is
deterministic: two runs write the same bytes.
"""

import argparse
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default=None,
                        help="write the poster here instead of the output dir")
    args = parser.parse_args()

    source = HERE / "poster.png"
    if args.out:
        shutil.copyfile(source, args.out)
        print("wrote", args.out)
        return

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    print("wrote", target, target.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
