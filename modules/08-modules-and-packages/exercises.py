"""Module 08 exercises: modules, packages, imports.

Most exercises here ask you to write functions that USE imports well, or
to build the shapes a real package has. Check with:
    pytest modules/08-modules-and-packages
"""
import math

# ===========================================================================
# EASY
# ===========================================================================


def circle_circumference(radius: float) -> float:
    """Return 2 * pi * radius, importing pi from the math module.

    Example: circle_circumference(1.0) -> 6.2831853... (approx)
    """
    # TODO: your answer. math.pi is already available via the import above.
    return None  # type: ignore[return-value]


def roll_dice(sides: int) -> int:
    """Return a random integer from 1 to sides INCLUSIVE.

    Import what you need from the random module at the top of the file
    (add the import yourself - that is part of the exercise).
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


# ===========================================================================
# MEDIUM
# ===========================================================================


def use_shopcalc(basket: list[int], budget: int) -> dict[str, object]:
    """Use the shopcalc package (sits in this folder) to analyse a basket.

    Return a dict with:
      - "total": prices.total(basket)
      - "with_vat": prices.with_vat(total) (rounded to 2 dp)
      - "affordable": prices.affordable(basket, budget)
    """
    # TODO: your answer - import from shopcalc, do NOT reimplement its logic.
    return None  # type: ignore[return-value]


def discount_price(unit_price: int, quantity: int) -> float:
    """Price for 'quantity' units using shopcalc.discounts rules.

    discount = discount_for(quantity); price = quantity * unit_price with
    the discount applied. Example: discount_price(1000, 12) -> 10800.0
    (12 items earn the 10% bulk discount: 12000 -> 10800).
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


# ===========================================================================
# CHALLENGE
# ===========================================================================


def describe_name() -> str:
    """Return what __name__ is when THIS file is imported by the tests.

    Hint: when a module is imported, its __name__ is the module's import
    path - e.g. "exercises". Return exactly that.
    """
    # TODO: your answer
    return None  # type: ignore[return-value]
