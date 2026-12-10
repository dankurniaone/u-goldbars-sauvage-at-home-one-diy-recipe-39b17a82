"""Sauvage at home: One DIY Recipe (round 2).

Mechanism change from r1 (921-char formula list, 50 ml EDP 20%):
build BASE-FIRST like a perfumer, use ONLY the six public notes
(r1 added cedarwood, fir balsam, ethyl maltol, oakmoss), and come
in much shorter (ties go to the smaller text). Top notes go in last
so they survive maceration instead of flashing off.
"""
import os

RECIPE = """Sauvage at home: 30 ml EDP at 15%, built base-first.

Base first: ambroxan 10% solution 25 drops, vanilla absolute 12 drops. Stir and rest 24 hours. The drydown is the scent; the rest is the entrance.
Heart: lavender 18 drops, Sichuan pepper oil 12 drops, star anise 5 drops.
Top last: bergamot 18 drops, added last so the brightest note survives maceration instead of flashing off.
Dilute: the 90 drops are about 4.5 ml of concentrate. Add 25.5 ml perfumer's alcohol (95%) to reach 30 ml at 15%. Shake daily, then macerate 2 weeks cool and dark. Strain if cloudy; bottle in amber glass.
Wear: 2 sprays, 6-8 hours. Judge it on skin after 20 minutes: the ambroxan blooms late.
Safety: patch-test your inner arm, wait 24 hours. Alcohol is flammable: no flame, mix by an open window. Bergamot is phototoxic: never spray before sun. Store cool and dark; use within 12 months."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
