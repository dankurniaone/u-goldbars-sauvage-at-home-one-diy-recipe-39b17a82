"""Sauvage at Home r3: parts-per-100 scalable formula, weighed in grams.

Mechanism change from r2 (base-first drop list, 871 chars): this is a
perfumer's formula, not a fixed batch. Parts per 100 scale to any bottle,
every material weighed in grams (drops vary, grams don't), two-stage
maceration (heart+base 2 weeks, bergamot added for week 3 so the top
doesn't flash off), explicit dilution math to 15%.
"""

import os

TEXT = """Sauvage at home: a parts formula, scaled to any bottle.

Parts per 100: bergamot 30, lavender 20, Sichuan pepper oil 8, star anise oil 4, ambroxan 10% solution 25, vanilla absolute 13. Top 30, heart 32, base 38 - the Sauvage pyramid.

Make 10 g concentrate: bergamot 3.0 g, lavender 2.0 g, Sichuan pepper oil 0.8 g, star anise oil 0.4 g, ambroxan 10% solution 2.5 g, vanilla absolute 1.3 g. Weigh it - drops vary, grams don't.

Macerate in two stages: blend heart and base, rest 2 weeks cool and dark. Add bergamot, rest 1 more week - top notes flash off if they sit all three.

Dilute: add 56 ml perfumer's alcohol (95%) to the 10 g for 66 ml at 15%. Shake daily, rest 48 hours, strain if cloudy, bottle in amber glass.

Wear: 2 sprays, 6-8 hours; judge on skin after 20 minutes.

Safety: patch-test your inner arm, wait 24 hours. Alcohol is flammable: no flame, mix by an open window. Bergamot is phototoxic: never spray before sun. Store cool and dark; use within 12 months."""

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")

if __name__ == "__main__":
    print(f"wrote {len(TEXT)} chars to {OUT}/entry.txt")
