"""Worked solutions: CHALLENGE exercises. Read the WHY, not just the code."""


class InsufficientStockError(Exception):
    """Raised when a withdrawal would exceed available stock."""


class Inventory:
    """Item -> quantity tracker with enforced invariants."""

    def __init__(self) -> None:
        self.stock: dict[str, int] = {}

    def add(self, item: str, quantity: int) -> None:
        """Increase stock of an item."""
        if quantity <= 0:
            raise ValueError(f"quantity must be positive, got {quantity}")
        self.stock[item] = self.stock.get(item, 0) + quantity

    def take(self, item: str, quantity: int) -> None:
        """Remove stock; refuse unknown items and overdrafts."""
        if item not in self.stock:
            raise KeyError(f"unknown item: '{item}'")
        available = self.stock[item]
        if quantity > available:
            raise InsufficientStockError(
                f"cannot take {quantity} of {item}: "
                f"only {available} in stock (short by {quantity - available})"
            )
        self.stock[item] = available - quantity

    def count(self, item: str) -> int:
        """Current stock of an item; 0 for unknown items."""
        return self.stock.get(item, 0)


# WHY THE ERROR TYPES DIFFER:
# - ValueError: the CALLER's argument is invalid (0 or negative quantity) -
#   a bug in the calling code that must be fixed.
# - KeyError: the ITEM is the problem - a data situation a shop assistant
#   can recover from (order more stock, correct the spelling).
# - InsufficientStockError: the REQUEST is valid but the shop is short -
#   a normal business event worth its own catchable type.
# Giving each failure its own type lets callers write precise recovery code:
#   try:
#       inventory.take(item, qty)
#   except InsufficientStockError:
#       print("We can only sell what we have.")
#   except KeyError:
#       print("We do not stock that item.")
# WHY take() DOES NOT go negative silently: the invariant "no negative
# stock" is what makes count() trustworthy everywhere else in the program.
# One strict method protects every future feature built on top of it.


# --- Try it -------------------------------------------------------------------
if __name__ == "__main__":
    inv = Inventory()
    inv.add("mangoes", 10)
    inv.take("mangoes", 3)
    print(inv.count("mangoes"))          # 7
    try:
        inv.take("mangoes", 50)
    except InsufficientStockError as error:
        print(error)
