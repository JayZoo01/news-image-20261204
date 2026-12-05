"""make.fun bounty news-image-20261204.

Sum up 4 December 2026's world news in one image.
The program writes one image to /output/entry.png.
It is deterministic: it copies the bundled 1024x1024 PNG, so two runs
write the same bytes. No network access.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    # The grader gives us a writable /output and a read-only repo at /bot;
    # main.py lives at the repo root, next to the bundled entry.png.
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(here, "entry.png"), dst)
    print(f"Wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
