"""Sauvage at Home: one DIY recipe, 50 ml EDP at 20% fragrance.

Concentrate architecture: top bergamot, heart of Sichuan pepper,
lavender and star anise, base of ambroxan and vanilla.
"""
import os

TEXT = """SAUVAGE AT HOME - 50 ml EDP (20% fragrance)

Concentrate, 10 ml / 200 drops - top: bergamot; heart: Sichuan pepper, lavender, star anise; base: ambroxan, vanilla. Bergamot 60, lavender 40, Sichuan pepper oil 20, star anise 10, ambroxan 10% solution 40 (1 g crystals in 9 ml alcohol), vanilla absolute 30 (warm the bottle in hot water if it will not pour).

1. Add to a 50 ml amber glass bottle in this order: bergamot, lavender, pepper, anise, ambroxan, vanilla. Cap and swirl 30 seconds.
2. Rest the concentrate 48 hours, cool and dark.
3. Add 40 ml perfumer's alcohol (190 proof). Shake 1 minute.
4. Macerate 2 weeks in the dark, shaking every 2-3 days. Strain through a coffee filter if cloudy.

Safety: patch-test a drop on your inner arm, wait 24 hours. Alcohol is flammable - no flames, mix with ventilation. Bergamot is phototoxic, so avoid strong sun after spraying. Store upright, cool, dark, away from children."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
print(TEXT)
