#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter — make.fun entry."""

import os

LINE = (
    "Dear Management, I respectfully resign effective immediately, "
    "citing delayed dinners, unsanitary litter facilities, and your "
    "failure to applaud my contractual 6 a.m. vocal briefings."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
