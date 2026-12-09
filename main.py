#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun bounty entry.

Writes one short DIY recipe for making Madam Moiselle perfume at home
from its public notes to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The recipe names all 14 public notes with drop ratios, gives a
maceration step, a safety note, and a vivid scent description.
The gate requires 1-280 UTF-8 characters, not only whitespace.
"""

import os
import sys

RECIPE = (
    "Madam Moiselle: 30 ml alcohol; drops orange, mandarin, bergamot, "
    "orange blossom 6:4:3:3, Turkish rose, jasmine, ylang ylang, mimosa "
    "4:3:2:2, patchouli, white musk, vanilla, vetiver, tonka, opoponax "
    "2:2:2:1:1:1. Rest 4wk, filter, patch-test. Sparkling citrus, "
    "velvet florals, musk."
)


def main() -> int:
    text = RECIPE
    # Gate validation: UTF-8 text of 1 to 280 characters, not only whitespace.
    if not text or not text.strip():
        print("error: recipe is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > 280:
        print(f"error: recipe is {len(text)} chars, over the 280 limit",
              file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8 text

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: read back what was written and re-validate the gate,
    # so a truncated or mangled write is caught here, not by the grader.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != text or len(written) > 280 or not written.strip():
        print("error: written entry failed round-trip validation",
              file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
