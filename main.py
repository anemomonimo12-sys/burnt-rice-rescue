"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps (under 280 characters) to
/output/entry.txt. A damp towel under the pot halts the scorching;
only the white top rice is spooned clear, stopping before the tan
grains. Spreading and fork-fluffing vents the steam with no added
water, so grains stay separate, and bread under a cover draws out
the last of the burnt smell.
"""

import os

ENTRY = (
    "1. Off heat onto a damp towel; never stir. Spoon white top rice "
    "into a wide bowl, stopping before tan grains.\n"
    "2. Spread, fork-fluff gently; vent smoky steam 2 min, flick out "
    "dark bits, add no water.\n"
    "3. Lay bread on top, cover 5 min to soak up burnt smell; "
    "discard, fluff, serve."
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
