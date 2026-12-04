"""Project 2 solution - Mobile-Money Expense Tracker.

WHY THIS WORKS / COMMON MISTAKE comments explain the key decisions.

Try the interactive loop:  python solutions/solution.py
"""

from __future__ import annotations

import csv
from pathlib import Path


def transaction_fee(amount: float) -> float:
    # WHY THIS WORKS: the bounds are checked smallest-first with <=, so
    # every amount falls into exactly one tier. The boundary tests in
    # tests/ pin 2500 -> 25 and 2501 -> 60 so an off-by-one can't sneak in.
    # COMMON MISTAKE: writing `if amount > 100000: ...` FIRST - it works,
    # but the next reader must mentally re-check every bound; smallest-
    # first reads like the fee table on the mobile-money poster.
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount <= 2500:
        return 25
    if amount <= 10000:
        return 60
    if amount <= 100000:
        return 150
    return 300


def add_expense(expenses: list[dict], item: str, category: str, amount: float) -> list[dict]:
    # WHY THIS WORKS: validate, then return a new list. The caller's data
    # is never mutated, so tests (and future features) can trust inputs.
    if amount <= 0:
        raise ValueError("amount must be positive")
    return [*expenses, {"item": item, "category": category, "amount": amount}]


def total_spent(expenses: list[dict]) -> float:
    # WHY THIS WORKS: sum() of an empty generator is 0 - the empty case
    # needs no special branch.
    return sum(e["amount"] for e in expenses)


def by_category(expenses: list[dict]) -> dict[str, float]:
    # WHY THIS WORKS: setdefault fetches the running total or 0, then adds.
    # collections.defaultdict(float) is the other idiomatic option.
    # COMMON MISTAKE: totals[cat] = amount overwrites instead of adding.
    totals: dict[str, float] = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    return totals


def biggest_expense(expenses: list[dict]) -> dict | None:
    # WHY THIS WORKS: max(..., key=...) picks by amount; default=None
    # handles the empty list without an if.
    return max(expenses, key=lambda e: e["amount"], default=None)


def save_expenses(path: str | Path, expenses: list[dict]) -> None:
    # WHY THIS WORKS: DictWriter writes dicts straight to CSV rows, and
    # the header row is what DictReader uses as column names on the way
    # back. newline="" is the documented requirement for csv on Windows -
    # without it you get blank lines between rows.
    with Path(path).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["item", "category", "amount"])
        writer.writeheader()
        writer.writerows(expenses)


def load_expenses(path: str | Path) -> list[dict]:
    # WHY THIS WORKS: CSV stores everything as text, so we convert amount
    # on the way in - keeping the data shape identical to in-memory lists.
    # COMMON MISTAKE: trusting the strings ("3800" == 3800 is False) and
    # getting silently wrong totals.
    with Path(path).open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return [
            {"item": row["item"], "category": row["category"],
             "amount": float(row["amount"])}
            for row in reader
        ]


# ---------------------------------------------------------------------------
# The interactive loop
# ---------------------------------------------------------------------------
def main() -> None:
    expenses: list[dict] = []
    print("Log your expenses. Type 'done' as the item to finish.")
    while True:
        item = input("item: ").strip()
        if item.lower() == "done":
            break
        try:
            amount = float(input("amount (UGX): "))
        except ValueError:
            print("  amount must be a number - try again")
            continue
        category = input("category: ").strip() or "other"
        try:
            expenses = add_expense(expenses, item, category, amount)
        except ValueError as err:
            print(f"  {err} - not saved")
            continue

    if not expenses:
        print("No expenses recorded.")
        return

    print(f"\nTotal spent: {total_spent(expenses):,.0f} UGX")
    print("By category:")
    for category, total in sorted(by_category(expenses).items()):
        print(f"  {category}: {total:,.0f} UGX")
    print(f"Biggest expense: {biggest_expense(expenses)['item']}")
    # Note on money and floats: 0.1 + 0.2 != 0.3 in binary floating point.
    # At UGX scale (whole shillings) this is harmless; for decimal
    # currencies use the decimal.Decimal type from the standard library.


if __name__ == "__main__":
    main()
