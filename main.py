#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Candidate dishes and tricks considered:

1. Grandma's chicken soup -- trick: a squeeze of lemon at the end.
   Rejected: comforting, but lemon-in-soup is a tip everyone has
   already heard, and soup is hard to make mouth-watering in one
   line without a texture to bite into.

2. Mom's tomato-egg noodles -- trick: a pinch of sugar in the sauce.
   Rejected: the sugar is specific and doable, but the dish reads
   soft-on-soft; there is no crust, sizzle, or steam to sell it.

3. Dad's fried rice -- trick: day-old rice, spread on a tray.
   Rejected: a real trick, but it is the first thing every fried-rice
   recipe says, so it would not stand out blind.

4. Mom's pork-and-chive dumplings -- trick: a spoonful of the starchy
   boiling water stirred into the vinegar dip.
   Close second: steaming, blistered, and the dip trick is genuinely
   hers. Lost only because it needs two clauses to explain, and the
   cornbread lands its whole trick in one sizzle.

5. Dad's cast-iron cornbread -- trick: heat the empty skillet until
   it just smokes before the batter goes in.
   Winner: it gives a sound (the sizzle), a crust you can picture,
   melting honey-butter for the mouth-watering read, a family joke
   to land the humour, and a trick anyone can do tonight with a pan
   they already own -- no special ingredient to buy.

The line is assembled from three parts (setup / middle / ending) so
each beat -- dish, trick, family detail -- can be tuned on its own
while keeping the whole thing inside 200 characters.
"""

import os

# Setup: name the dish first, then crust / butter / steam -- the
# mouth-watering read has to land before the trick is explained.
setup = "Dad's cast-iron cornbread, crackling crust, honey-butter melting over steaming crumb:"

# Middle: the single concrete trick -- a smoking-hot empty pan is
# what fries the crust crisp instead of letting it steam pale.
middle = " heat the empty oiled skillet till it smokes, so batter sizzles on contact"

# Ending: the wry family detail that makes it home, not just food.
ending = "; he called that sizzle the dinner bell."

# Assembly: dish + trick + family joke, in that order, one breath.
line = "".join([setup, middle, ending]).strip()


def main():
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        out = "./entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    print(line)
    print(f"{len(line)} characters -> {out}")


if __name__ == "__main__":
    main()
