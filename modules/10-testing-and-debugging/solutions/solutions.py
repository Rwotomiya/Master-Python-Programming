"""Worked solutions for Module 10.

WHY THIS WORKS notes explain the reasoning; COMMON MISTAKE notes show the
traps. Run the tests against these with:
    python -m pytest tests -q
"""

from __future__ import annotations

# Make the exercises importable when this file is run from anywhere.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
import exercises  # noqa: E402

# ---------------------------------------------------------------------------
# EASY
# ---------------------------------------------------------------------------


def parse_age(text: str) -> int:
    # WHY THIS WORKS: isdigit() rejects "seventeen", "1 7", "" and "-5"
    # in one check. Raising ValueError matches what int() itself would do,
    # so callers can catch one exception type.
    # COMMON MISTAKE: try/except around int(text) also works, but only
    # catches what int rejects - "1_000" passes int() but not isdigit().
    # Decide which inputs you *want* to accept and validate for those.
    if not text.isdigit():
        raise ValueError("age must be a whole number")
    return int(text)


def divide(a: float, b: float) -> float:
    # WHY THIS WORKS: we check first and raise with our own message, which
    # is friendlier than Python's "division by zero".
    # COMMON MISTAKE: `except ZeroDivisionError: raise` without a message,
    # or returning 0.0 for division by zero - silently wrong results are
    # worse than a crash.
    if b == 0:
        raise ZeroDivisionError("cannot divide by zero")
    return a / b


# ---------------------------------------------------------------------------
# MEDIUM
# ---------------------------------------------------------------------------


class InsufficientFundsError(Exception):
    """Raised when a withdrawal exceeds the available balance."""


def withdraw(balance: float, amount: float) -> float:
    # WHY THIS WORKS: a custom exception lets callers react to THIS problem
    # specifically (`except InsufficientFundsError`) instead of catching
    # every ValueError and hoping. Inheriting from Exception is the rule;
    # BaseException is for interpreter-level events like KeyboardInterrupt.
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise InsufficientFundsError(
            f"insufficient funds: balance is {balance}"
        )
    return balance - amount


# ---------------------------------------------------------------------------
# CHALLENGE
# ---------------------------------------------------------------------------


def run_tests(test_functions: list) -> dict:
    # WHY THIS WORKS: this is pytest's core loop in miniature. AssertionError
    # means "the check failed"; any other exception means "the test itself
    # crashed", which deserves its own bucket because the cause is different.
    # COMMON MISTAKE: catching Exception first - then AssertionErrors are
    # swallowed as generic errors and you lose the assert message.
    passed: list[str] = []
    failed: list[tuple[str, str]] = []
    errors: list[tuple[str, str]] = []

    for test in test_functions:
        try:
            test()
        except AssertionError as err:
            failed.append((test.__name__, str(err)))
        except Exception as err:
            errors.append((test.__name__, type(err).__name__))
        else:
            passed.append(test.__name__)

    return {"passed": passed, "failed": failed, "errors": errors}


# Sanity check when run directly: python solutions/solutions.py
if __name__ == "__main__":
    print(f"parse_age('17'): {parse_age('17')}")
    print(f"divide(10, 4):   {divide(10, 4)}")
    print(f"withdraw:        {withdraw(50000, 20000)}")

    def ok() -> None:
        assert 1 + 1 == 2

    def bad() -> None:
        assert 1 + 1 == 3, "math"

    def boom() -> None:
        raise KeyError("x")

    print(f"run_tests:       {run_tests([ok, bad, boom])}")
