"""Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text to /output/entry.txt: the cat's name
and the real reason behind it. Standard library only, no dependencies.
"""

import os

LINE = (
    "Cing \u2014 short for 'kucing', Indonesian for cat: "
    "the fat orange lump in my profile photo "
    "never earned a fancier name."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
