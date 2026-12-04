"""Worked solutions: EASY + MEDIUM exercises. Read the WHY, not just the code."""


# --- Solutions 1-3: Book ------------------------------------------------------
class Book:
    """A book with a title, author, and page count."""

    def __init__(self, title: str, author: str, pages: int) -> None:
        self.title = title
        self.author = author
        self.pages = pages

    def is_long(self, limit: int = 300) -> bool:
        """True if the book has more than 'limit' pages."""
        return self.pages > limit

    def __str__(self) -> str:
        return f"{self.title} by {self.author} ({self.pages} pages)"


# WHY THIS WORKS:
# __init__ stores every value as an attribute the moment the object is born,
# so no Book instance can exist half-built. is_long takes 'limit' as a
# parameter with a default - flexible without extra machinery.
# COMMON MISTAKE in __str__: print(...) instead of return. __str__ must
# RETURN the string; printing inside it makes print(book) show "None".
# COMMON MISTAKE: self.pages in one method but 'pages' (no self.) in
# another. Without self., Python looks for a local or global variable named
# pages and raises NameError.


# --- Solutions 4-7: ScoreBoard ---------------------------------------------------
class ScoreBoard:
    """Player scores with enforced rules."""

    def __init__(self) -> None:
        self.scores: dict[str, int] = {}

    def record(self, player: str, points: int) -> None:
        """Add points for a player (points must be positive)."""
        if points <= 0:
            raise ValueError(f"points must be positive, got {points}")
        self.scores[player] = self.scores.get(player, 0) + points

    def best(self) -> str | None:
        """Player with the highest score, or None if empty."""
        if not self.scores:
            return None
        return max(self.scores, key=self.scores.get)  # type: ignore[arg-type]

    def total(self) -> int:
        """Sum of all scores."""
        return sum(self.scores.values())


# WHY THIS WORKS:
# __init__ creates the dict per instance - the mutable-class-attribute trap
# from the lesson, avoided. record() uses .get(player, 0) so a repeat player
# ADDS to their previous score instead of replacing it.
# `max(self.scores, key=self.scores.get)` iterates the KEYS and compares by
# each key's score. The type: ignore comment is because .get is typed to
# possibly return None; with all keys present it never does here.
# The empty-board guard in best() matters: max() on an empty sequence raises
# ValueError, and returning None is what the test expects.


# --- Try them -------------------------------------------------------------------
if __name__ == "__main__":
    book = Book("Things Fall Apart", "Chinua Achebe", 209)
    print(book, book.is_long())

    board = ScoreBoard()
    board.record("Amina", 10)
    board.record("Ocen", 7)
    board.record("Amina", 5)
    print(board.best(), board.total())   # Amina 22 (Amina's scores add up)
