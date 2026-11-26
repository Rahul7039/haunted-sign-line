"""Funniest Sign on a Haunted Server Room Door — make.fun entry.

Prints one funny line and writes the identical line to /output/entry.txt.
"""

import os

LINE = "DO NOT REBOOT. The ghost in rack 4 is the only one who remembers the root password."
MAX_CHARS = 120

assert 1 <= len(LINE) <= MAX_CHARS, "LINE must be 1-120 characters"


def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
