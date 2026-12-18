"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps (280 characters) to /output/entry.txt.
The steps stop the scorch spreading, lift only the pale top layer clear
of the char, vent smoky steam without adding water (so the grains stay
separate, not mushy), then use a slice of bread under a cover to absorb
the remaining burnt smell.
"""

import os

ENTRY = (
    "1. Off heat; don't stir or scrape. Spoon only pale top rice into a "
    "clean bowl, leaving a buffer above the char.\n"
    "2. Spread wide, fork-fluff gently, pick out brown grains; vent steam "
    "2 min, add no water.\n"
    "3. Lay bread on top, cover 5 min to absorb burnt smell; discard, "
    "fluff, serve."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local run where /output is not writable: fall back beside main.py.
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
