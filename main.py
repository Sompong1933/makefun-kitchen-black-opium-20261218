#!/usr/bin/env python3
"""Writes a beginner DIY perfume recipe inspired by Black Opium's notes."""

import os
import pathlib

RECIPE = """Midnight Coffee-Vanilla (inspired-by, not an exact dupe): 50 g, 13% fragrance.

Weigh (0.1 g scale) into a glass bottle: 42.5 g perfumer's alcohol (SDA 40B), 1.0 g DPG, 1.5 g coffee absolute, 1.8 g vanilla absolute, 0.9 g jasmine absolute, 0.7 g orange blossom absolute, 0.6 g pear accord, 0.3 g pink pepper oil, 0.4 g patchouli oil, 0.3 g cedarwood oil.

1. Swirl DPG, vanilla, coffee first: this dark heart is the signature.
2. Stir in patchouli, cedar, then jasmine, orange blossom.
3. Add pear, pink pepper last: bright, spicy opening.
4. Pour in alcohol slowly, cap, shake 30 seconds.
5. Macerate cool/dark 2-4 weeks, shaking daily week one. Rest 48 h, decant to spray bottle; filter once (paper coffee filter) if cloudy.

Safety: flammable; keep from flame/eyes. Patch-test one spray inside elbow, wait 24 h; stop if it itches/reddens. Never on broken skin; respect suppliers' IFRA limits. Coffee leads, vanilla rounds, white flowers lift; patchouli/cedar hold the dry-down."""

def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(f"wrote {len(RECIPE)} characters")

if __name__ == "__main__":
    main()
