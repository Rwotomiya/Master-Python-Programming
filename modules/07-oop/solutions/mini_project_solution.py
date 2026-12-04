"""Solution for the Module 07 mini-project: Shop Inventory Management.

Run:  python mini_project_solution.py
"""


class InsufficientStockError(Exception):
    """Raised when a sale would exceed available stock."""


class Shop:
    """A shop that sells items and keeps a till total."""

    def __init__(self) -> None:
        self.stock: dict[str, dict[str, int]] = {}
        self.till = 0

    def restock(self, item: str, quantity: int, unit_price: int) -> None:
        """Record or update an item's quantity and price."""
        if quantity <= 0:
            raise ValueError(f"quantity must be positive, got {quantity}")
        entry = self.stock.setdefault(item, {"qty": 0, "price": unit_price})
        entry["qty"] += quantity
        entry["price"] = unit_price        # latest price wins

    def sell(self, item: str, quantity: int) -> int:
        """Sell an item; return the money taken."""
        if quantity <= 0:
            raise ValueError(f"quantity must be positive, got {quantity}")
        if item not in self.stock:
            raise KeyError(f"unknown item: '{item}'")
        entry = self.stock[item]
        if quantity > entry["qty"]:
            raise InsufficientStockError(
                f"only {entry['qty']} of {item} left (short by "
                f"{quantity - entry['qty']})"
            )
        entry["qty"] -= quantity
        total = quantity * entry["price"]
        self.till += total
        return total

    def receipt(self, sales: list[tuple[str, int]]) -> str:
        """Apply all sales or none; return an aligned receipt."""
        # Validate EVERYTHING before touching any stock - all or nothing.
        for item, quantity in sales:
            if item not in self.stock:
                raise KeyError(f"unknown item: '{item}'")
            if quantity > self.stock[item]["qty"]:
                raise InsufficientStockError(
                    f"cannot sell {quantity} of {item}: only "
                    f"{self.stock[item]['qty']} in stock"
                )
        lines = [f"{'Item':<12}{'Qty':>4}{'Total':>10}"]
        grand_total = 0
        for item, quantity in sales:
            sale_total = self.sell(item, quantity)   # now guaranteed safe
            grand_total += sale_total
            lines.append(
                f"{item:<12}{quantity:>4}{sale_total:>10,}"
            )
        lines.append(f"{'TOTAL':<16}{grand_total:>10,}")
        return "\n".join(lines)


if __name__ == "__main__":
    shop = Shop()
    shop.restock("mangoes", 50, 600)
    shop.restock("posho", 20, 3800)

    shop.sell("mangoes", 5)
    shop.sell("posho", 2)
    print(f"Till after sales: {shop.till:,} shillings")   # 10,600

    print(shop.receipt([("mangoes", 3), ("posho", 1)]))

# WHY receipt() VALIDATES FIRST:
# If it sold as it went, a failure on the third line would leave the first
# two sold and the receipt never issued - stock and till half-updated.
# Checking everything up front means the selling loop cannot fail, so each
# sell() there is safe. "All or nothing" is the same atomicity principle as
# the Module 06 savings app.
#
# setdefault(item, {...}) in restock(): fetch the item's entry, creating the
# empty structure if it is new - one line instead of an if/else.
#
# EXTENSION IDEAS: low-stock warnings (warn when qty < 5), a CSV export of
# the till log, or a DiscountedShop subclass that overrides sell().
