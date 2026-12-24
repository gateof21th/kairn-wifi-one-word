"""One word for my Wi-Fi speed right now: carrier-pigeon.

The word does the setup, the five-word note lands it — a bird with a
note tied to its leg is officially the faster network.
"""

import os

ENTRY = "Carrier-pigeon — the pigeon lapped my download."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
