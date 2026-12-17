"""Kitchen Candle v2: inspired-by Mahogany Teakwood recipe (make.fun).

Writes one short DIY candle recipe to /output/entry.txt, built only from
the public notes (rich mahogany, black teakwood, dark oak, frosted
lavender). V2 vs v1: lavender cut to a 1.5 g accent so the 15.5 g of
woods lead, a first-burn melt-pool step, and heatproof-surface/draft
safety, in fewer characters. 170 g soy + 17 g fragrance = 187 g pour.
"""

import os
from pathlib import Path

ENTRY = """KITCHEN CANDLE — original Mahogany Teakwood-inspired blend, public notes only
One 187 g candle: 240 ml jar (70 mm mouth), CD-12 wick, 0.1 g scale, thermometer, jug.
Weigh 170 g Golden 464 soy wax + 17 g fragrance (10% of wax): rich mahogany 7.5 g, black teakwood 5 g, dark oak 3 g, frosted lavender 1.5 g. Woods (15.5 g) lead; lavender just lifts.
1) Stick wick dead-centre; warm jar, dry it (fewer wet spots).
2) Melt wax in jug in simmering water to 82°C/180°F, never direct heat.
3) Cool to 71°C/160°F, add fragrance, stir gently 2 min — hotter burns off lavender, cooler binds poorly.
4) Pour at 60°C/140°F, centre wick with a peg, tap out bubbles.
5) Cool 24 h untouched, cure 7-10 days; first burn 2-3 h so the melt pool reaches the edge, no tunnel.
Safety: trim wick to 5 mm, burn on a heatproof surface away from drafts, never unattended or over 4 h, stop at 10 mm wax left."""

assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
print(f"wrote {len(ENTRY)} characters to {out}")
