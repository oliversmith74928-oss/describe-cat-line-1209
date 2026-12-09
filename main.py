"""Describe Your Cat in One Line.

Writes one line describing the cat to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Standard library only.
"""

import os

ENTRY = (
    "At 4 a.m. sharp, Miso the orange tabby headbutts my bedroom door open, "
    "marches across my face, then eats the basil plant I bought to replace "
    "the basil plant he already ate."
)


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
