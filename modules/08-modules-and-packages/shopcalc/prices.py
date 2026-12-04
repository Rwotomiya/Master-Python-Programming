"""Shared price helpers for the shopcalc package (Module 08 lesson)."""

VAT_RATE = 0.18


def with_vat(price: int) -> float:
    """Return the price including 18% VAT."""
    return price * (1 + VAT_RATE)


def total(prices: list[int]) -> int:
    """Return the sum of a list of prices."""
    return sum(prices)


def affordable(prices: list[int], budget: int) -> list[int]:
    """Return the prices that fit within budget, cheapest first."""
    return sorted(p for p in prices if p <= budget)
