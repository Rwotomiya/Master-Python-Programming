"""Module 07 exercises: classes.

Fill in the TODOs, then check with:  pytest modules/07-oop
"""
# ===========================================================================
# EASY
# ===========================================================================


class Book:
    """A book with a title, author, and number of pages.

    TODO 1: write __init__ setting self.title, self.author, self.pages.
    TODO 2: write is_long(self, limit: int = 300) -> bool.
    TODO 3: write __str__ returning exactly: "Title by Author (N pages)"
    """


# ===========================================================================
# MEDIUM
# ===========================================================================


class ScoreBoard:
    """Keeps player scores; refuses nonsense input.

    TODO 4: __init__(self) creates an empty dict self.scores.
    TODO 5: record(self, player: str, points: int) -> None.
            points must be > 0, else raise ValueError.
    TODO 6: best(self) -> str | None: the player with the highest score,
            or None when the board is empty.
    TODO 7: total(self) -> int: sum of all scores (0 when empty).
    """


# ===========================================================================
# CHALLENGE
# ===========================================================================


class InsufficientStockError(Exception):
    """TODO 8: define this custom exception (it needs no extra behaviour)."""


class Inventory:
    """Tracks item -> quantity with enforced invariants.

    TODO 9:  __init__(self): empty dict self.stock.
    TODO 10: add(self, item: str, quantity: int) -> None.
             quantity must be > 0 (ValueError otherwise); increases stock.
    TODO 11: take(self, item: str, quantity: int) -> None.
             Raises KeyError if the item is unknown; raises
             InsufficientStockError (with the shortfall in the message)
             if quantity exceeds stock; otherwise reduces stock.
    TODO 12: count(self, item: str) -> int: 0 for unknown items.
    """
