"""Module 03 exercises: functions.

Fill in the TODOs, then check with:  pytest modules/03-functions
"""
# ===========================================================================
# EASY
# ===========================================================================


def repeat_greeting(name: str, times: int = 3) -> str:
    """Return the greeting repeated 'times' times, separated by spaces.

    Give 'times' a DEFAULT VALUE of 3.
    Example: repeat_greeting("Ocen", 2) -> "Hello Ocen Hello Ocen"
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def to_shillings(us_dollars: float, rate: float = 3800.0) -> float:
    """Convert dollars to shillings at the given rate (default 3800).

    Example: to_shillings(10.0) -> 38000.0
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def is_even(n: int) -> bool:
    """Return True if n is even."""
    # TODO: your answer
    return None  # type: ignore[return-value]


# ===========================================================================
# MEDIUM
# ===========================================================================


def highest_score(scores: list[int]) -> int:
    """Return the highest score WITHOUT using max().

    Example: highest_score([87, 42, 91]) -> 91
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def count_passes(scores: list[int], pass_mark: int = 50) -> int:
    """Count how many scores reach the pass mark (default 50).

    Example: count_passes([87, 42, 64, 38]) -> 2
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def initials(full_name: str) -> str:
    """Return the initials of a name, uppercase, no spaces.

    Example: initials("Daudi Vincent Rwotomiya") -> "DVR"
    """
    # TODO: your answer. Hint: split() then take the first letter of each part.
    return None  # type: ignore[return-value]


# ===========================================================================
# CHALLENGE
# ===========================================================================


def mobile_money_fee(amount: int) -> int:
    """Return the withdrawal fee in shillings, using tiered rules.

    - up to 2,500          -> 25
    - up to 10,000         -> 60
    - up to 100,000        -> 150
    - above 100,000        -> 300
    Example: mobile_money_fee(5000) -> 60
    """
    # TODO: your answer (if/elif chain - mind the order!)
    return None  # type: ignore[return-value]


def is_prime(n: int) -> bool:
    """Return True if n is prime. (Same task as the lesson - now yours.)

    Example: is_prime(13) -> True, is_prime(15) -> False
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def collatz_steps(n: int) -> int:
    """Return how many Collatz steps 'n' needs to reach 1.

    Rule: if n is even, n -> n // 2; if odd, n -> 3 * n + 1. Repeat until 1.
    Example: collatz_steps(6) -> 8
    (6, 3, 10, 5, 16, 8, 4, 2, 1 - that is 8 steps)
    """
    # TODO: your answer (a while loop plus your is_even)
    return None  # type: ignore[return-value]
