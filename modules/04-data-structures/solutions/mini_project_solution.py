"""Solution for the Module 04 mini-project: Market Stock Tracker.

Run:  python mini_project_solution.py
"""

market: dict[str, dict[str, int]] = {
    "Amina": {"mangoes": 600, "oranges": 400, "avocados": 1000},
    "Ocen": {"posho": 3800, "rice": 7000, "beans": 4500},
    "Wanjiru": {"rice": 6500, "sugar": 5200},
}


def stalls_selling(market: dict, item: str) -> list[str]:
    """Names of stalls that sell 'item'."""
    sellers = []
    for stall_name, stock in market.items():
        if item in stock:                 # membership test on dict keys
            sellers.append(stall_name)
    return sellers


def best_price(market: dict, item: str) -> tuple[str, int] | None:
    """(stall_name, price) for the cheapest seller, or None."""
    sellers = stalls_selling(market, item)
    if not sellers:
        return None
    # min over the sellers, comparing each seller's price for this item.
    cheapest = min(sellers, key=lambda stall: market[stall][item])
    return (cheapest, market[cheapest][item])


def shopping_list_cost(market: dict, item: str, quantity: int) -> int:
    """Lowest total cost of 'quantity' units of 'item'."""
    found = best_price(market, item)
    if found is None:
        return 0
    _stall, price = found
    return price * quantity


if __name__ == "__main__":
    shopping = [("rice", 1), ("mangoes", 5), ("sugar", 2)]

    total = 0
    for item, quantity in shopping:
        cost = shopping_list_cost(market, item, quantity)
        seller = best_price(market, item)
        print(f"{quantity} x {item}: {cost:,} shillings "
              f"(buy from {seller[0] if seller else 'nobody - unavailable'})")
        total += cost

    print(f"TOTAL: {total:,} shillings")

# WHY THIS SHAPE:
# best_price() reuses stalls_selling() instead of re-scanning the market;
# shopping_list_cost() reuses best_price(). Three small functions, each
# testable alone, no duplicated logic anywhere. When a new stall opens you
# add one dict entry and every function keeps working.
#
# `tuple[str, int] | None` (Python 3.10+) says the function returns a pair
# OR None - forcing every caller to handle the "not available" case.
# Comparing `found is None` (not == None) is the idiomatic None check.
