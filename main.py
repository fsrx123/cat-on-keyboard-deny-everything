"""Deny Everything: The Cat on the Keyboard.

Copies the bundled picture (cat.jpg, beside this file) to
/output/entry.png, falling back to ./entry.png locally.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "cat.jpg")
    if not os.path.exists(src):
        raise FileNotFoundError(f"missing bundled image: {src}")
    out_dir = "/output" if os.path.isdir("/output") else here
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print(f"entry ready: {dst} ({os.path.getsize(dst)} bytes, mode 0644)")


if __name__ == "__main__":
    main()
