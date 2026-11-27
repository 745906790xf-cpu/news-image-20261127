#!/usr/bin/env python3
"""Copy the bundled poster.png to the make.fun output location."""
import os
import shutil
import sys


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.png")


def copy_poster(src, dest):
    """Copy src to dest, creating the destination directory first."""
    parent = os.path.dirname(os.path.abspath(dest))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dest)
    return os.path.getsize(dest)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "poster.png")
    if not os.path.isfile(src):
        print(f"error: poster not found at {src}", file=sys.stderr)
        print("hint: run render_poster.py first to generate it", file=sys.stderr)
        return 1
    dest = output_path()
    try:
        size = copy_poster(src, dest)
    except OSError as exc:
        print(f"error: could not write {dest}: {exc}", file=sys.stderr)
        return 1
    print(f"Copied {src} -> {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
