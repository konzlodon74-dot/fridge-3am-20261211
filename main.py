"""The Fridge at 3 A.M. - write the single entry image to /output/entry.png.

The artwork (fridge.png, beside this file) shows the secret night life of
the leftovers: a meeting around a tiny table, the milk on guard duty, a
cake pretending it was never touched, and pickles playing poker.
Stdlib only; falls back to ./output/entry.png if /output is not writable.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "fridge.png")
    if not os.path.isfile(src):
        sys.exit("fridge.png not found beside main.py")
    try:
        os.makedirs("/output", exist_ok=True)
        dst = "/output/entry.png"
        shutil.copyfile(src, dst)
    except OSError:
        os.makedirs("output", exist_ok=True)
        dst = os.path.join("output", "entry.png")
        shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main()
