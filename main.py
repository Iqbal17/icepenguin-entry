#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes a single sales-pitch line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Gate: UTF-8 text, 1-199 characters, one line,
not only whitespace.

Decision record — candidates weighed:
1. "Your iceberg is a fixer-upper: this is hand-chipped,
   glacier-vintage ice — smoother belly-slides, zero slush, and the
   whole colony will think you renovated."
   REJECTED: "fixer-upper" setup is wordy, and the payoff (colony
   thinks you renovated) is a weaker version of the status joke.
2. "Why chip your own ice when mine arrives pre-crushed,
   flippers-free, glacier-vintage? Your belly-slide goes first
   class and your neighbours go green."
   REJECTED: two questions/claims in one line; "neighbours go
   green" is a decent gag but the line sprawls and the sale gets
   lost between the setup and the payoff.
3. "One cube of this and your waddle becomes a strut:
   glacier-vintage, hand-chipped, zero-slush ice — the colony's
   finest, delivered, no chipping required."
   REJECTED: "waddle becomes a strut" is cute but the pitch leans
   on adjectives ("finest") instead of giving the penguin a reason
   to buy; reads like a label, not a sale.
4. CHOSEN: "This isn't the ice you stand on — it's the ice you brag
   about: small-batch, hand-chipped, zero slush — it makes your
   whole iceberg look like a rental."
   (Pass 2 revision: the comma after "stand on" became an em-dash
   for a beat before the turn, and "your iceberg" became "your
   whole iceberg" so the status gag lands harder.)
   Wins because: the contrast setup ("stand on" vs "brag about")
   instantly frames ice as a status object, not weather; the
   middle names concrete quality (small-batch, hand-chipped, zero
   slush) so the sale feels real; the closer lands the joke on the
   penguin's own home ("your iceberg looks like a rental") — a
   status gag that needs no snow, cold or fish cliché, and it is
   aimed at the buyer, not at the ice.
"""

import os

LINE = (
    "This isn't the ice you stand on \u2014 it's the ice you brag "
    "about: small-batch, hand-chipped, zero slush \u2014 it makes "
    "your whole iceberg look like a rental."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
