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

RECIPE = (
    "Madam Moiselle at home: in 12 ml perfumer's alcohol steep 2 drops "
    "bergamot, orange, mandarin, 1 orange blossom; 2 Turkish rose, 1 "
    "jasmine, 1 ylang-ylang, 1 mimosa; 1 drop patchouli, vetiver, tonka, "
    "opoponax, 2 white musk, 1 vanilla. Rest 2 weeks, shake daily; strain, "
    "patch-test."
)


def main() -> None:
    text = RECIPE.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit("recipe is %d chars, must be 1-280" % len(text))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote %s (%d chars)" % (path, len(text)))
    print(text)


if __name__ == "__main__":
    main()
