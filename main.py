"""Kitchen Candle: inspired-by Mahogany Teakwood recipe (make.fun entry).

Writes one short DIY candle recipe to /output/entry.txt, built only from
the public notes (rich mahogany, black teakwood, dark oak, frosted
lavender): 170 g soy wax + 17 g fragrance (10%) split 7/5/3/2 g so the
woods lead and lavender stays a frosted lift, in a 240 ml jar with a
CD-12 wick. Amounts sum to a 187 g pour a first-timer can weigh.
"""

import os
from pathlib import Path

ENTRY = """KITCHEN CANDLE — inspired-by Mahogany Teakwood: original blend from public notes, not the proprietary formula
One candle: 240 ml heatproof jar (70 mm mouth), CD-12 cotton wick, 0.1 g scale, thermometer, jug.
Weigh 170 g Golden 464 soy wax + 17 g fragrance (10% load): rich mahogany oil 7 g, black teakwood oil 5 g, dark oak oil 3 g, frosted lavender oil 2 g. Woods lead, lavender just lifts. Pour: 187 g.
1) Stick wick dead-centre; warm jar in hot tap water and dry it (fewer wet spots).
2) Melt wax in jug in simmering water to 82°C/180°F — never direct heat.
3) Off heat, cool to 71°C/160°F, add all 17 g fragrance, stir slowly 2 minutes. Hotter flashes off the lavender; cooler binds poorly.
4) At 60°C/140°F pour slowly, wick centred with a peg across the rim; tap jar to free bubbles.
5) Cool undisturbed 24 hours; cure 7-10 days before lighting, or soy smells thin.
Safety: trim wick to 5 mm before each burn, never leave unattended or lit over 4 hours, stop at 10 mm wax left."""

assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
print(f"wrote {len(ENTRY)} characters to {out}")
