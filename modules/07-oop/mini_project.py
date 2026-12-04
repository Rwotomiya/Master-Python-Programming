"""Module 07 mini-project: Shop Inventory Management.

The original README's practice task, built out: a small inventory system
with receipts. Combines classes (Module 07), exceptions (06), and CSV
(05).

YOUR JOB: implement the Shop class below. Run with:  python mini_project.py
Compare with solutions/mini_project_solution.py; checked by
tests/test_mini_project.py.
"""


class InsufficientStockError(Exception):
    """Raised when a sale would exceed available stock."""


class Shop:
    """A shop that sells items and keeps a till total.

    TODO 1: __init__(self) creates self.stock = {} and self.till = 0.
    TODO 2: restock(self, item: str, quantity: int, unit_price: int) -> None.
            Records/updates the item's quantity AND unit_price (a dict of
            dicts inside self.stock works well: {"mangoes": {"qty": 5,
            "price": 600}}). quantity must be positive (ValueError).
    TODO 3: sell(self, item: str, quantity: int) -> int.
            Refuses with KeyError (unknown item), InsufficientStockError
            (not enough - message includes the shortfall), ValueError
            (quantity <= 0). On success: reduce stock, add
            quantity * unit_price to the till, return the sale total.
    TODO 4: receipt(self, sales: list[tuple[str, int]]) -> str.
            Takes planned (item, quantity) sales, applies them ALL or NONE
            (if any single sale is impossible, nothing is sold and the
            error propagates), and returns an aligned multi-line receipt
            ending with a TOTAL line. Use Module 05 formatting skills.
    """


if __name__ == "__main__":
    shop = Shop()
    shop.restock("mangoes", 50, 600)
    shop.restock("posho", 20, 3800)

    shop.sell("mangoes", 5)
    shop.sell("posho", 2)
    print(f"Till after sales: {shop.till:,} shillings")

    print(shop.receipt([("mangoes", 3), ("posho", 1)]))
