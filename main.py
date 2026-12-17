#!/usr/bin/env python3
"""Save the Burnt Rice: a three-step kitchen rescue.

Writes the competition entry to /output/entry.txt.

Why the rescue works, step by step:
1. Off the stove and no stirring: heat is what keeps making new burnt
   flavour, and stirring would fold that flavour and the dark bits up
   through the clean rice. Setting the pot on a damp towel pulls heat
   out of the base so the scorching stops, and leaving the lid ajar for
   a minute lets the smoky steam escape instead of condensing back into
   the top layer and perfuming it with burnt smell.
2. Spoon only the pale, fluffy top into a bowl and stop above the crust.
   The colour is the guide: pale grains are untouched, anything golden
   or dark is already tainted. Never scraping is the whole trick, since
   char that is never lifted can never reach the plate, and skimming
   lightly keeps the grains whole rather than mashed.
3. A dry towel over the bowl absorbs the steam the hot rice gives off,
   so it does not rain back down and turn the grains wet and mushy.
   Three minutes is enough for the surface moisture to settle; a gentle
   fluff with the spoon then separates the grains so they serve light
   and distinct. Dinner saved, crust left behind.
"""

import re
from pathlib import Path

ENTRY = (
    "1. Off stove, don't stir. Set pot on damp towel, lid ajar 1 minute "
    "so burnt steam escapes.\n"
    "2. Spoon only pale, fluffy top rice into a bowl, stopping above "
    "crust; never scrape char up.\n"
    "3. Cover bowl with dry towel 3 minutes to absorb steam, then fluff "
    "gently. Dinner saved!"
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Gate: UTF-8 text, 1-280 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only whitespace"

    # Judge: exactly three numbered steps, 1. 2. 3., one per line.
    steps = re.findall(r"(?m)^([123])\.\s", ENTRY)
    assert steps == ["1", "2", "3"], f"expected steps 1, 2, 3; got {steps}"

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
