"""Write a one-star review of Earth by a disappointed alien tourist.

The entry is a fixed, hand-crafted text. This program only writes it to
the output directory, with no trailing newline, so the file the judge
reads is exactly this string.
"""

import os

ENTRY = (
    "The Wi-Fi password was twenty-six characters long, changed daily, "
    "and printed too small for my second set of eyes. Would not return."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
