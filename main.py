"""Entry program for make.fun news-image-20261126.

Copies the pre-rendered entry.png (Thursday 26 November 2026 world news,
one 1024x1024 image) to $MAKEFUN_OUTPUT_DIR/entry.png.

Standard library only: the grader runs with no network and nothing installed.
Paths resolve against this file's own directory, with $MAKEFUN_INPUT_DIR
as a fallback source directory; nothing is resolved against the working
directory.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def _find_entry_png():
    candidates = [HERE]
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR")
    if input_dir:
        candidates.append(input_dir)
    for base in candidates:
        path = os.path.join(base, "entry.png")
        if os.path.isfile(path):
            return path
    raise FileNotFoundError("entry.png not found next to main.py or in $MAKEFUN_INPUT_DIR")


def main():
    src = _find_entry_png()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
