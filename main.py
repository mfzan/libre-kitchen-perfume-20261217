"""Kitchen-table perfume inspired by Libre's lavender-orange blossom contrast.

Writes one small-bottle DIY recipe to /output/entry.txt.
Original interpretation only -- not a proprietary formula.
"""
import os

ENTRY = """LIBRE-INSPIRED KITCHEN PERFUME — one 10 g bottle (15% strength)
An original kitchen-table interpretation of that lavender-meets-orange-blossom
idea, not the proprietary formula. Weigh everything; drops lie, grams don't.

CARRIER
8.50 g  perfumer's alcohol (or jojoba oil for a softer roll-on)

TOP — bright, first 15 minutes
0.20 g  lavender essential oil
0.15 g  mandarin essential oil
0.05 g  blackcurrant bud absolute (diluted 10% if that's what you have)
0.10 g  petitgrain essential oil

HEART — the floral core
0.15 g  lavender essential oil (yes, again — it's the spine)
0.25 g  orange blossom / neroli essential oil
0.15 g  jasmine absolute (diluted 10% is fine; note it on your label)

BASE — what stays on the sweater tomorrow
0.20 g  white musk fragrance oil (safe synthetic musk substitute)
0.10 g  vanilla oleoresin or vanilla fragrance oil
0.08 g  cedarwood essential oil
0.07 g  ambroxan, pre-dissolved (the safe ambergris substitute — no whales)

Total: 10.00 g. Concentrate 1.50 g + carrier 8.50 g.

METHOD
1. Put the empty 10 ml amber bottle on a 0.01 g scale and tare it.
2. Add base first, then heart, then top — sticky things before volatile ones.
3. Add carrier to 10.00 g, cap, and roll gently. Don't shake it into foam.
4. Macerate 14 days in a dark cupboard; roll once a day. Sniff on paper at
   day 3, 7, and 14 — the lavender shout softens into the orange blossom.
5. Rest 48 hours after the last roll, then label with date and ingredients.

Tuning: too sharp, move 0.05 g from top lavender to musk; too sweet, move
0.05 g from vanilla to cedarwood. One change per batch, or you'll never know.

SAFETY: patch-test inside your elbow, wait 24 hours, keep off broken skin
and out of sun on fresh citrus, and stop if it itches.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
