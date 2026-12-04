"""Module 06 exercises: exceptions.

Fill in the TODOs, then check with:  pytest modules/06-error-handling
NOTE: this module's tests use pytest.raises to check that functions RAISE
the right errors - so for some exercises, crashing IS the correct answer.
"""
# ===========================================================================
# EASY
# ===========================================================================


def parse_int(text: str) -> int | None:
    """Convert text to an int; return None instead of crashing.

    Example: parse_int("42") -> 42,  parse_int("abc") -> None
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def last_letter(word: str) -> str | None:
    """Return the last character of a non-empty word; None if empty.

    Solve it WITHOUT checking len() - let an IndexError happen and catch it.
    Example: last_letter("mango") -> "o",  last_letter("") -> None
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


# ===========================================================================
# MEDIUM
# ===========================================================================


def lookup_price(stock: dict[str, int], item: str) -> int:
    """Return the price of 'item'; raise KeyError with a FRIENDLY message
    if it is missing.

    Example message: KeyError: "we don't stock 'banana'"
    """
    # TODO: your answer (try/except KeyError, then `raise ... from None`
    # to keep the traceback tidy - or build the message yourself)
    return None  # type: ignore[return-value]


def divide_or_none(a: float, b: float) -> float | None:
    """Return a / b, or None on division by zero or wrong types.

    Handle BOTH ZeroDivisionError and TypeError in ONE except clause.
    Example: divide_or_none(10, 4) -> 2.5,  divide_or_none(1, 0) -> None
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


# ===========================================================================
# CHALLENGE
# ===========================================================================


class InsufficientBalanceError(Exception):
    """Raised when a withdrawal exceeds the available balance."""


def withdraw(balance: int, amount: int) -> int:
    """Return the new balance after withdrawing 'amount'.

    Rules:
    - amount <= 0            -> raise ValueError("amount must be positive")
    - amount > balance       -> raise InsufficientBalanceError with a message
                                naming the shortfall
    - otherwise              -> return balance - amount
    Example: withdraw(1000, 300) -> 700
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def robust_parse_list(texts: list[str]) -> tuple[list[int], list[str]]:
    """Convert each text to int where possible.

    Return (successful_ints, failed_texts) - both in original order.
    Example: robust_parse_list(["42", "x", "7"]) -> ([42, 7], ["x"])
    """
    # TODO: your answer
    return None  # type: ignore[return-value]
