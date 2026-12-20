"""One packet, one genius upgrade for instant noodles.

A single English sentence naming one practical technique --
blooming the seasoning in hot oil and emulsifying with starchy
noodle water -- that makes a packet taste restaurant-grade.
Writes one line to /output/entry.txt.
"""

import os

LINE = (
    "Bloom the spice packet in hot chili-crisp oil, toss the noodles "
    "through it with a splash of their starchy water until glossy, "
    "then crown with a jammy egg."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
