"""Project 4 starter - Market Price Analysis.

Implement each TODO. Stubs return None so the tests skip until ready.
Row shape (after load_prices): {"date": str, "market": str, "product": str, "price": float}
"""

from __future__ import annotations

import csv
from pathlib import Path


def load_prices(path: str | Path) -> list[dict] | None:
    """Read the CSV; convert price to float, keep the rest as text.

    Example: a file containing "2025-01-06,nakasero,matooke,8000" gives
    [{"date": "2025-01-06", "market": "nakasero", "product": "matooke", "price": 8000.0}]

    Let FileNotFoundError propagate for a missing file - do NOT catch it.
    """
    # TODO: csv.DictReader over Path(path).open(); float(row["price"]).
    return None


def price_summary(rows: list[dict], product: str) -> dict[str, float] | None:
    """For one product: {"mean", "median", "min", "max"} of its prices.

    Example:
        >>> rows = [
        ...     {"date": "d1", "market": "m", "product": "posho", "price": 3800.0},
        ...     {"date": "d2", "market": "m", "product": "posho", "price": 4200.0},
        ... ]
        >>> price_summary(rows, "posho")["mean"]
        4000.0
    """
    # TODO: filter rows by product, then statistics.mean/median and
    # built-in min/max on the price list.
    return None


def by_market(rows: list[dict], product: str) -> dict[str, float] | None:
    """Mean price of `product` per market: {"nakasero": 8100.0, "owino": 7600.0}."""
    # TODO: group the product's prices by market, then average each group.
    return None


def daily_change(rows: list[dict], product: str, market: str) -> list[float] | None:
    """Day-to-day price differences, in row order.

    Example: prices 3800, 4000, 3900 -> [200.0, -100.0]

    Return [] when fewer than 2 rows match.
    """
    # TODO: collect the prices in order, then zip pairs:
    # [b - a for a, b in zip(prices, prices[1:])]
    return None


def most_volatile(rows: list[dict]) -> str | None:
    """The product name with the largest max-min price spread.

    Example:
        >>> rows = [
        ...     {"date": "d1", "market": "m", "product": "posho", "price": 3800.0},
        ...     {"date": "d2", "market": "m", "product": "posho", "price": 4200.0},
        ...     {"date": "d1", "market": "m", "product": "rice", "price": 5200.0},
        ...     {"date": "d2", "market": "m", "product": "rice", "price": 5300.0},
        ... ]
        >>> most_volatile(rows)
        'posho'
    """
    # TODO: for each product compute max-min; return the name of the max.
    return None
