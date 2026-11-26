"""Entry: Texts From Your Future Self.

The joke: a text from 2038 warns present-day Dave to stop feeding a
raccoon behind the 7-Eleven. Each beat raises the stakes, the raccoon
goes from stray animal to organised nuisance (it brings its family, it
knows his licence plate) to something with a memory and a grudge (it
remembers the hot dogs), and the last sentence flips the whole thing:
the raccoon is not a pest, it is a witness for the prosecution. The
kindness of feeding it is exactly what built the case against him.
"""

import os

ENTRY = (
    "Future you, 2038. Stop feeding the raccoon behind the 7-Eleven. "
    "It brings its family now, it knows your license plate, Dave, "
    "and it remembers every hot dog. In court, it testified against you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
