#!/usr/bin/env python3
"""Sauvage at Home: write one DIY recipe to /output/entry.txt.

The recipe is a literal, so both runs write identical bytes. It is
checked here against its pinned sha256 and byte count before it is
written, so a changed text fails loudly instead of being graded.
"""
import hashlib
import os
import sys

RECIPE = """Sauvage at Home — DIY Eau de Toilette (30 ml, ~17%)

CONCENTRATE (5 ml = 100 drops):
TOP — Calabrian bergamot oil, 30 drops (1.5 ml)
HEART — Lavender oil 20 drops (1.0 ml); Sichuan pepper oil 8 drops (0.4 ml); star anise oil 6 drops (0.3 ml)
BASE — Ambroxan 10% dilution 20 drops (1.0 ml); vanilla absolute 10% 16 drops (0.8 ml)

METHOD: In a dark glass bottle add base, then heart, then top, swirling gently after each. Rest the concentrate 48 hours, cool and dark. Add 25 ml perfumer's alcohol (96% ethanol) — 30 ml at ~17%. Macerate 14 days, shaking daily, then filter through a coffee filter into a dark glass spray bottle.

SAFETY: Patch-test one diluted drop on the inner forearm; wait 24 hours. Alcohol is flammable — no flame or heat nearby, and mix with ventilation. Bergamot is phototoxic: never wear in strong sun. Store cool and dark, away from children and pets. Never apply undiluted oils to skin."""

EXPECTED_SHA256 = "2989646c02ee5520371722ed7565103b3cd3c46219d92115129d095963a0472d"
EXPECTED_BYTES = 923


def main():
    data = RECIPE.encode("utf-8")
    if not 1 <= len(RECIPE) <= 1000:
        sys.exit("recipe is %d characters, gate needs 1-1000" % len(RECIPE))
    if len(data) > 1000:
        sys.exit("recipe is %d bytes, keeping it under 1000" % len(data))
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256 or len(data) != EXPECTED_BYTES:
        sys.exit("recipe changed: sha256 %s, %d bytes" % (digest, len(data)))
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "wb") as f:
        f.write(data)
    print("wrote entry.txt: %d chars, %d bytes, sha256 %s"
          % (len(RECIPE), len(data), digest))


if __name__ == "__main__":
    main()
