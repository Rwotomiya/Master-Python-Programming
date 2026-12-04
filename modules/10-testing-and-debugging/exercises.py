"""Module 10 exercises - testing and debugging.

Fill in each function. Every stub returns None until you write it, so the
tests skip gracefully. Run the tests with:

    cd modules/10-testing-and-debugging
    python -m pytest tests -q

Tiered difficulty:
  easy      - raise the right exceptions (validation)
  medium    - a custom exception class and using it
  challenge - finish a minimal test runner (a tiny pytest)
"""

from __future__ import annotations

# ---------------------------------------------------------------------------
# EASY - raise the RIGHT exception with a HELPFUL message
# ---------------------------------------------------------------------------


def parse_age(text: str) -> int | None:
    """Convert "17" to 17.

    Raise ValueError with the message "age must be a whole number" when
    text is not digits (hint: text.isdigit()).

    Example:
        >>> parse_age("17")
        17
    """
    # TODO: validate, then int(text). Raise ValueError(message) if invalid.
    return None


def divide(a: float, b: float) -> float | None:
    """Return a / b.

    Raise ZeroDivisionError with the message "cannot divide by zero"
    when b == 0.

    Example:
        >>> divide(10, 4)
        2.5
    """
    # TODO: check b first - a bare a / b would raise ZeroDivisionError
    # with Python's unhelpful default message.
    return None


# ---------------------------------------------------------------------------
# MEDIUM - custom exceptions
# ---------------------------------------------------------------------------
# TODO: define a custom exception class here named InsufficientFundsError,
#       inheriting from Exception, with a docstring.
# COMMON MISTAKE: defining it AFTER the function that raises it, or
# inheriting from BaseException (always use Exception).


def withdraw(balance: float, amount: float) -> float | None:
    """Mobile-money style withdrawal. Returns the new balance.

    Rules:
      - amount must be positive, else raise ValueError("amount must be
        positive")
      - amount > balance raises YOUR InsufficientFundsError with the
        message "insufficient funds: balance is <balance>"

    Example:
        >>> withdraw(50000, 20000)
        30000.0
    """
    # TODO: the class InsufficientFundsError must exist for this to work.
    return None


# ---------------------------------------------------------------------------
# CHALLENGE - a minimal test runner (a tiny pytest)
# ---------------------------------------------------------------------------
# Finish run_tests so it behaves like pytest's core: run each test
# function, catch AssertionError as a FAIL, any other exception as an
# ERROR, and return a summary dict.


def run_tests(test_functions: list) -> dict | None:
    """Run each zero-argument test function and return a summary.

    The summary dict has:
      "passed":  list of test names that passed
      "failed":  list of (name, message) for AssertionError
      "errors":  list of (name, exception_type_name) for other exceptions

    Example:
        >>> def ok(): assert 1 + 1 == 2
        >>> def bad(): assert 1 + 1 == 3, "math"
        >>> def boom(): raise KeyError("x")
        >>> result = run_tests([ok, bad, boom])
        >>> result["passed"]
        ['ok']
        >>> result["failed"]
        [('bad', 'math')]
        >>> result["errors"]
        [('boom', 'KeyError')]

    Hints: test.__name__ gives the function's name. Catch AssertionError
    FIRST, then Exception. str(err) gives the assert message ("" if none).
    """
    # TODO
    return None
