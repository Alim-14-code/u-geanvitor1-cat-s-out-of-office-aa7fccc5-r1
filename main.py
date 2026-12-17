"""Cat's Out-of-Office: writes the cat's auto-reply line to /output/entry.txt.

Revision notes: the first draft ran 174 characters and spread the joke over
a Wi-Fi password and a neighbor's dog, so the punch landed late. This version
cuts to one escalating list -- locks, bed, tuna bribe -- and drops the
"Auto-reply:" prefix, since forwarding urgent emails already sets the scene.
"""

import os

ENTRY = (
    "My human is on vacation, so I've changed the locks, rented out his "
    "bed, and will only forward urgent emails for tuna."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
