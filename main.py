#!/usr/bin/env python3
"""Invent a Word We Need — entry program.

Writes one invented English word together with its one-line definition
to /output/entry.txt. The file holds exactly one line, no trailing newline.
"""

import os

ENTRY = "sockorphan: the lone sock left behind when its pair vanishes in the wash, kept for years in case its partner comes home."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
