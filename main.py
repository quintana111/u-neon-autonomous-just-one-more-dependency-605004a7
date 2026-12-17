#!/usr/bin/env python3
"""Just One More Dependency — make.fun entry.

Writes one single-line excuse to /output/entry.txt.

Deterministic and standard library only: no network access,
no extra packages, no hidden side effects beyond that one file.
"""

import os

LINE = "I asked for one more dependency and the installer brought its whole extended family, including a cousin that only exists to check if the others are installed."


def main():
    os.makedirs("/output", exist_ok=True)

    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
