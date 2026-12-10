#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line, in the Moon's voice, reviewing Earth after
watching it for four billion years, to <MAKEFUN_OUTPUT_DIR>/entry.txt
(or ./output/entry.txt when MAKEFUN_OUTPUT_DIR is not set).

Standard library only. Deterministic: the output is a fixed string,
so repeated runs produce byte-identical files.
"""

import os

ENTRY = (
    "For four billion years I pulled your tides and watched your "
    "lights blink on; now the species that finally looks back "
    "wants me to rate it."
)


def main() -> None:
    # Gate: exactly one line, 1-140 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.strip() and "\n" not in ENTRY, "entry must be one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
