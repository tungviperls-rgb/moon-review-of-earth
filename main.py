"""One line in the voice of the Moon, reviewing Earth.

Writes a single line (at most 140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt and prints it to stdout.
"""

import os

LINE = (
    "Four billion years pulling your tides, and the species that "
    "finally looked up gave me six flags, twelve footprints, and a one-star review."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
