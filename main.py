"""One word for my Wi-Fi speed right now: carrier-pigeon.

The word does the setup, the five-word note lands it — a bird with a
note tied to its leg is officially the faster network.
"""

import os

WORD = "Carrier-pigeon"
NOTE = "the pigeon lapped my download."
ENTRY = f"{WORD} — {NOTE}"

# Gate: one word + a note of at most 8 words / 100 chars, total <= 180.
assert len(WORD.split()) == 1, "entry must start with exactly one word"
assert len(NOTE.split()) <= 8, "note exceeds 8 words"
assert len(NOTE) <= 100, "note exceeds 100 characters"
assert len(ENTRY) <= 180, "entry exceeds 180 characters"


def main() -> None:
    """Write the entry, exactly as judged, to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
