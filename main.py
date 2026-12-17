#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty to /output/entry.txt."""

import os

# Final: quoted advice, self-objection twist, judge's ruling, concrete cost.
# One line, no trailing newline, inside the 1-140 character gate.
ENTRY = (
    "'Represent yourself—lawyers just talk,' said Dad; "
    "I objected to my own question, the judge sustained it, "
    "and my landlord kept $2,400."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
