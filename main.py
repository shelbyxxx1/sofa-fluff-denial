"""Sofa Fluff Denial entrypoint.

Copies the committed 1024x1024 artwork (asset.png, sitting beside this
file in the repo) to the grader's output directory as entry.png.
Stdlib only; no image libraries needed at grade time.
"""

import os
import shutil
import sys


def output_dir():
    """Grader sets MAKEFUN_OUTPUT_DIR; default is /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def asset_path():
    """The artwork lives next to this script, wherever the repo sits."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "asset.png")


def main():
    src = asset_path()
    if not os.path.isfile(src):
        print(f"missing artwork: {src}", file=sys.stderr)
        return 1
    dst_dir = output_dir()
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
