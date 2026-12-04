"""Module 04 mini-project: Market Stock Tracker.

Track what each stall sells, answer customer questions, and print a
stock report. This combines lists, dicts, and comprehensions - the three
structures you will use in almost every real program.

YOUR JOB: fill in the TODOs. Run with:  python mini_project.py
Compare with solutions/mini_project_solution.py; checked by
tests/test_mini_project.py.
"""

# Each stall: name -> dict of item -> price in shillings.
market: dict[str, dict[str, int]] = {
    "Amina": {"mangoes": 600, "oranges": 400, "avocados": 1000},
    "Ocen": {"posho": 3800, "rice": 7000, "beans": 4500},
    "Wanjiru": {"rice": 6500, "sugar": 5200},
}


def stalls_selling(market: dict, item: str) -> list[str]:
    """Return the names of stalls that sell 'item'.

    Example: stalls_selling(market, "rice") -> ["Ocen", "Wanjiru"]
    """
    # TODO: your answer (loop the market, check the inner dict's keys)
    return None  # type: ignore[return-value]


def best_price(market: dict, item: str) -> tuple[str, int] | None:
    """Return (stall_name, price) for the cheapest seller of 'item'.

    Return None if nobody sells it.
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def shopping_list_cost(market: dict, item: str, quantity: int) -> int:
    """Return the lowest total cost of buying 'quantity' of 'item'.

    Use best_price() - do not duplicate its logic.
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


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
