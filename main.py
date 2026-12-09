#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume -- make.fun entry.

Writes one short DIY recipe (1-280 chars) for an "inspired by" recreation
of Madam Moiselle (Milestone Perfumes, 2022) from its public notes to
/output/entry.txt, where the sealed scorer reads it.

The recipe names every public note -- top orange, mandarin, bergamot,
orange blossom; heart Turkish rose, jasmine, ylang ylang, mimosa; base
patchouli, white musk, vanilla, vetiver, tonka, opoponax -- with drop
proportions, a two-week maceration and a patch-test safety note. The
commercial formula is proprietary; this is an original at-home recreation.
"""

import os

# Drop proportions per olfactory group, kept as data so the recipe text is
# built from the groups instead of one opaque string.
TOP = "2 drops bergamot, orange, mandarin, 1 orange blossom"
HEART = "2 Turkish rose, 1 jasmine, 1 ylang-ylang, 1 mimosa"
BASE = "1 drop patchouli, vetiver, tonka, opoponax, 2 white musk, 1 vanilla"

RECIPE = (
    "Madam Moiselle at home: in 12 ml perfumer's alcohol steep "
    + TOP
    + "; "
    + HEART
    + "; "
    + BASE
    + ". Rest 2 weeks, shake daily; strain, patch-test."
)

# Every public note the brief names; the recipe must mention all of them.
NOTES = (
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang-ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver", "tonka", "opoponax",
)


def main() -> None:
    text = RECIPE.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit("recipe is %d chars, must be 1-280" % len(text))
    missing = [note for note in NOTES if note.lower() not in text.lower()]
    if missing:
        raise SystemExit("recipe is missing notes: %s" % ", ".join(missing))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote %s (%d chars)" % (path, len(text)))
    print("notes covered: %d of %d" % (len(NOTES), len(NOTES)))
    print(text)


if __name__ == "__main__":
    main()
