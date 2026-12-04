"""Discount rules for the shopcalc package (Module 08 lesson)."""

BULK_THRESHOLD = 10      # buy at least this many...
BULK_DISCOUNT = 0.10     # ...and get this fraction off


def discount_for(quantity: int) -> float:
    """Return the discount fraction for a purchase of 'quantity' items."""
    if quantity >= BULK_THRESHOLD:
        return BULK_DISCOUNT
    return 0.0


def apply_discount(amount: float, discount: float) -> float:
    """Return 'amount' reduced by the discount fraction."""
    return amount * (1 - discount)
