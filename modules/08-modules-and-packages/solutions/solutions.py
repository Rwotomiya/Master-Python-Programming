"""Worked solutions for Module 08. Read the WHY, not just the code.

This file imports the shopcalc package, which lives one folder up - so run
it from the module folder:  python solutions/solutions.py
"""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from shopcalc import discounts, prices  # noqa: E402


# --- Solution 1: circle_circumference ---------------------------------------
def circle_circumference(radius: float) -> float:
    """2 * pi * r, using the standard library's pi."""
    return 2 * math.pi * radius


# WHY THIS WORKS:
# `import math` at the top, then math.pi - the constant comes with 16
# correct digits instead of a hand-typed 3.14. Imports live at the top of
# the file (PEP 8) so readers see the dependencies immediately.


# --- Solution 2: roll_dice ------------------------------------------------------
def roll_dice(sides: int) -> int:
    """A random die roll from 1 to sides inclusive."""
    return random.randint(1, sides)


# WHY THIS WORKS:
# random.randint(a, b) INCLUDES both ends - unlike range(). This mismatch
# between the two "stop" conventions is a famous off-by-one source.
# COMMON MISTAKE: random.random() - that returns a float in [0, 1); you
# would then have to scale and floor it yourself. randint says what it does.


# --- Solution 3: use_shopcalc -----------------------------------------------------
def use_shopcalc(basket: list[int], budget: int) -> dict[str, object]:
    """Analyse a basket through the shopcalc package."""
    total = prices.total(basket)
    return {
        "total": total,
        "with_vat": round(prices.with_vat(total), 2),
        "affordable": prices.affordable(basket, budget),
    }


# WHY THIS WORKS:
# Every calculation is DELEGATED to the package. The exercise's point is
# the shape: importing a well-named module keeps this function a thin
# organiser - no VAT maths, no sorting logic of its own.
# COMMON MISTAKE: `from shopcalc.prices import total` and then calling
# total(basket) - fine, but the bare name hides the origin, and a future
# built-in or rival import named total would clash silently.


# --- Solution 4: discount_price ------------------------------------------------------
def discount_price(unit_price: int, quantity: int) -> float:
    """Quantity times unit price, minus the bulk discount."""
    gross = quantity * unit_price
    return discounts.apply_discount(gross, discounts.discount_for(quantity))


# WHY THIS WORKS:
# The package owns the RULES (thresholds, percentages); this function only
# composes two of its calls. When the shop changes the bulk threshold, only
# shopcalc/discounts.py edits - no exercise, test, or caller changes.


# --- Solution 5: describe_name ---------------------------------------------------------
def describe_name() -> str:
    """Return this module's import path (its __name__)."""
    return __name__


# WHY THIS WORKS:
# The tests import this file as the module "exercises", so Python sets its
# __name__ to "exercises". Run `python exercises.py` directly and __name__
# would be "__main__" instead - the same mechanism that powers the standard
# `if __name__ == "__main__":` guard you have seen in every lesson.


# --- Try them -------------------------------------------------------------------
if __name__ == "__main__":
    print(circle_circumference(1.0))
    print(roll_dice(6))
    print(use_shopcalc([2500, 3800, 1500], 3000))
    print(discount_price(1000, 12))
    print(describe_name())
