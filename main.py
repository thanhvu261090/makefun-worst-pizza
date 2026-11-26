"""The Worst Pizza Topping — make.fun bounty entry.

One funny line (under 200 characters) pitching the worst pizza topping
imaginable. Validates the entry against the bounty gate, writes it to
/output/entry.txt, then reads it back to confirm it matches exactly.

Python 3, standard library only. No network, no third-party imports.
"""

import os

ENTRY = (
    "Try the Homework Pizza: one sheet of maths homework, lightly toasted, "
    "with a drizzle of red-pen tears - zero stars, and the dog won't even "
    "eat it."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not ENTRY.strip():
        raise SystemExit("entry is empty")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if len(ENTRY) >= MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY)} chars, limit is under {MAX_CHARS}")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    if written != ENTRY:
        raise SystemExit("round-trip check failed: file does not match entry")

    print(f"OK: wrote {len(ENTRY)}-char entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
