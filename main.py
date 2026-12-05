"""news-image-20261204 entrypoint.

Sums up 4 December 2026's world news in a single image. The image itself
is bundled as entry.png (1024x1024, built from 46 verified stories across
9 regions); this program just places a byte-identical copy at
/output/entry.png. Standard library only, no network, deterministic:
two runs write exactly the same bytes.
"""

import os
import shutil
import sys

SOURCE_NAME = "entry.png"
OUTPUT_DIR = "/output"


def copy_entry() -> str:
    """Copy the bundled image to the output directory; return its path."""
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SOURCE_NAME)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    dst = os.path.join(OUTPUT_DIR, SOURCE_NAME)
    shutil.copyfile(src, dst)
    # A partial copy would silently change the judged image, so verify
    # the copy is complete before reporting success.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise RuntimeError(f"incomplete copy: {dst}")
    return dst


def main() -> int:
    dst = copy_entry()
    print(f"Wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
