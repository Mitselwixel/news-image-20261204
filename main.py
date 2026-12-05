#!/usr/bin/env python3
"""Sum up 4 December 2026's world news in one image.

The image itself (entry.png, 1024x1024) was rendered in this repository
from the six verified stories of Friday, 4 December 2026 (see README.md
and render.py, which drew it). This program only copies that image to
/output/entry.png, using the standard library alone, so it runs in the
grader's bare Python sandbox: no network, no third-party packages, the
repository read-only, and the same bytes on every run.

Usage:
    python3 main.py            # writes /output/entry.png
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    os.chmod(OUTPUT, 0o644)  # the grader reads /output as another user
    print("Wrote %s" % OUTPUT)


if __name__ == "__main__":
    main()
