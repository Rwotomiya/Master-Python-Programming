"""Project 3 starter - Market Days (text-based game).

Implement each TODO. Stubs return None so the tests skip until ready.
Game state shape: {"cash": 50000, "stock": {"matooke": 0, "posho": 0, "rice": 0}}
"""

from __future__ import annotations

import random

BASE_PRICES = {"matooke": 8000, "posho": 3800, "rice": 5200}


def get_prices(day: int, seed: int = 0) -> dict[str, int] | None:
    """Prices for one market day, wobbling around the base prices.

    Prices are deterministic per (seed, day): the same arguments always
    give the same prices. Each price is base * random.uniform(0.7, 1.3),
    rounded to the nearest 100 (round(x, -2)).

    Example:
        >>> get_prices(1)  # same result on every run
        {'matooke': 6200, 'posho': 4600, 'rice': 6000}
    """
    # TODO: random.seed(seed + day) first, then build the dict.
    return None


def buy(state: dict, good: str, quantity: int, price: int) -> dict | None:
    """Return a NEW state after buying, or raise ValueError/KeyError.

    Example:
        >>> state = {"cash": 50000, "stock": {"matooke": 0, "posho": 0, "rice": 0}}
        >>> buy(state, "posho", 10, 3800)
        {'cash': 12000, 'stock': {'matooke': 0, 'posho': 10, 'rice': 0}}
    """
    # TODO: validate good (KeyError), quantity > 0, enough cash - then
    # build the new state without touching the old one.
    return None


def sell(state: dict, good: str, quantity: int, price: int) -> dict | None:
    """Return a NEW state after selling; ValueError if short on stock.

    Example:
        >>> state = {"cash": 12000, "stock": {"matooke": 0, "posho": 10, "rice": 0}}
        >>> sell(state, "posho", 10, 4500)
        {'cash': 57000, 'stock': {'matooke': 0, 'posho': 0, 'rice': 0}}
    """
    # TODO
    return None


def wealth(state: dict, prices: dict[str, int]) -> int | None:
    """Cash plus the value of all stock at `prices`.

    Example:
        >>> wealth({"cash": 12000, "stock": {"matooke": 0, "posho": 10, "rice": 0}},
        ...        {"matooke": 6100, "posho": 4200, "rice": 4400})
        54000
    """
    # TODO: sum(stock[good] * prices[good] for good in stock) + cash
    return None
