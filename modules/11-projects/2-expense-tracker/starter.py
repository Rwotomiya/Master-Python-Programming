"""Project 2 starter - Mobile-Money Expense Tracker.

Implement each TODO. Stubs return None so the tests skip until ready.
Data shape: an expense is a dict with keys item, category, amount.
"""

from __future__ import annotations

import csv
from pathlib import Path


def transaction_fee(amount: float) -> float | None:
    """Mobile-money withdrawal fee in UGX.

    Tiers: 25 for amounts up to 2,500; 60 up to 10,000; 150 up to
    100,000; 300 above that. ValueError for zero or negative amounts.

    Example:
        >>> transaction_fee(2000)
        25
    """
    # TODO: four branches, smallest bound first. Which comparison goes
    # with which fee? 2500 is a boundary: fee is 25 there, 60 at 2501.
    return None


def add_expense(expenses: list[dict], item: str, category: str, amount: float) -> list[dict]:
    """Return a NEW list with the expense added.

    Raise ValueError("amount must be positive") for amount <= 0.

    Example:
        >>> add_expense([], "posho", "food", 3800)
        [{'item': 'posho', 'category': 'food', 'amount': 3800}]
    """
    # TODO: validate first, then return [*expenses, new_expense].
    return None


def total_spent(expenses: list[dict]) -> float | None:
    """Total of all amounts; 0 for an empty list.

    Example:
        >>> total_spent([{"item": "a", "category": "f", "amount": 100},
        ...              {"item": "b", "category": "t", "amount": 250}])
        350
    """
    # TODO: sum(e["amount"] for e in expenses)
    return None


def by_category(expenses: list[dict]) -> dict[str, float] | None:
    """Total per category, e.g. {"food": 9200, "transport": 4000}.

    Example:
        >>> data = [{"item": "p", "category": "food", "amount": 100},
        ...         {"item": "q", "category": "food", "amount": 50},
        ...         {"item": "r", "category": "taxi", "amount": 10}]
        >>> by_category(data)
        {'food': 150, 'taxi': 10}
    """
    # TODO: loop and accumulate into a dict (or use defaultdict).
    return None


def biggest_expense(expenses: list[dict]) -> dict | None:
    """The expense with the largest amount, or None if empty.

    Example:
        >>> biggest_expense([{"item": "a", "category": "f", "amount": 100},
        ...                  {"item": "b", "category": "t", "amount": 250}])
        {'item': 'b', 'category': 't', 'amount': 250}
    """
    # TODO: max(expenses, key=..., default=None) - the default handles [].
    return None


def save_expenses(path: str | Path, expenses: list[dict]) -> None:
    """Write expenses as CSV with header: item,category,amount."""
    # TODO: csv.DictWriter with fieldnames=["item", "category", "amount"];
    # remember writeheader() first, newline="" when opening the file.
    return None


def load_expenses(path: str | Path) -> list[dict] | None:
    """Read expenses back from CSV. Amounts must come back as numbers.

    Example: reading a file with "posho,food,3800" yields
    [{"item": "posho", "category": "food", "amount": 3800.0}]
    (CSV stores text - convert amount with float()).
    """
    # TODO: csv.DictReader, convert amount in the loop.
    return None
