#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Black Opium recipe.

Writes a DIY perfume recipe (<=1000 characters) to entry.txt in
$MAKEFUN_OUTPUT_DIR (default /output). Deterministic, no network.
"""

import os

ENTRY = """Black Opium-inspired (not the proprietary formula) — 30.0g, ~18% oils
Perfumer's alcohol (or 190-proof grain alcohol) 24.6g
Black coffee CO2 extract 1.6g
Vanilla oleoresin 1.0g
Jasmine absolute 0.7g
Orange blossom (neroli) oil 0.5g
Pear fragrance oil 0.6g
Pink pepper oil 0.3g
Patchouli oil 0.4g
Cedarwood oil 0.3g
Balance: bitter black coffee leads vanilla 1.6:1.0, vanilla warming underneath — deep gourmand, not sweet cafe latte. Pear/pink pepper lift the top; patchouli/cedar dry the finish.
Mix (0.01g scale): warm vanilla jar in hand-hot water 5 min to pour. Stir patchouli, cedar, coffee, vanilla into alcohol; rest 24h. Add jasmine, orange blossom, pear, pink pepper; shake 1 min.
Cure: dark glass, cool/dark, macerate 14 days, shake daily week one, then rest 3 days before spraying.
Safety: patch-test inner elbow, wait 24h, stop if irritated. Avoid eyes/broken skin; keep from flame/children.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
