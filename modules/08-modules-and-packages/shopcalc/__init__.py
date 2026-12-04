"""shopcalc: a tiny package for the Module 08 lesson.

The __init__.py marks this folder as a package. Re-exporting the two main
functions here lets callers write the short form:
    from shopcalc import with_vat
instead of:
    from shopcalc.prices import with_vat
Keep __init__.py small - re-exports and nothing heavy.
"""
from shopcalc.discounts import apply_discount, discount_for
from shopcalc.prices import affordable, total, with_vat

__all__ = ["affordable", "apply_discount", "discount_for", "total", "with_vat"]
