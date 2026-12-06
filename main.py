#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text - the cat's name and the story behind it -
to /output/entry.txt (or $ENTRY_OUTPUT for local checks).
"""

# The whole entry is one sentence, so the script does nothing beyond writing that sentence out.

import os

ENTRY = "Kopi - my orange tabby is called Kopi because we found him asleep inside an empty coffee sack at my father's vegetable stall, and eight years later he still smells faintly of roasted beans."

def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
