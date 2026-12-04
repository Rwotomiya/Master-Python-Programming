"""Module 02 exercises: conditions and loops.

Fill in the TODOs, then check with:  pytest modules/02-control-flow
"""
# ===========================================================================
# EASY
# ===========================================================================


def check_number(number: int) -> str:
    """Return "positive", "negative", or "zero" for the given number.

    This is the if/elif example from the original course, now as a function.
    Example: check_number(-5) -> "negative"
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def sum_evens(limit: int) -> int:
    """Return the sum of all even numbers from 1 up to and INCLUDING limit.

    Example: sum_evens(10) -> 30   (2 + 4 + 6 + 8 + 10)
    """
    # TODO: your answer (a for loop over range does this in 3 lines)
    return None  # type: ignore[return-value]


def countdown(start: int) -> list[int]:
    """Return a list counting down from start to 1.

    Example: countdown(5) -> [5, 4, 3, 2, 1]
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


# ===========================================================================
# MEDIUM
# ===========================================================================


def grade(score: int) -> str:
    """Return the letter grade for a score out of 100.

    80+ -> "A", 70-79 -> "B", 60-69 -> "C", 50-59 -> "D", below 50 -> "F".
    Example: grade(73) -> "B"
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def fizzbuzz(n: int) -> list[str]:
    """Return the FizzBuzz answers for 1..n as strings.

    Multiples of 3 -> "Fizz", of 5 -> "Buzz", of both -> "FizzBuzz",
    everything else -> the number as text.
    Example: fizzbuzz(5) -> ["1", "2", "Fizz", "4", "Buzz"]
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def first_multiple(start: int, target: int) -> int:
    """Return the first multiple of 'target' that is >= 'start'.

    Use a while loop - you do not know how many steps you need.
    Example: first_multiple(10, 7) -> 14
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


# ===========================================================================
# CHALLENGE
# ===========================================================================


def guess_feedback(secret: int, guess: int) -> str:
    """Return one turn of a guessing game as feedback text.

    - guess equal to secret      -> "correct"
    - guess within 5 of secret   -> "close" (higher or lower hint included)
    - otherwise                  -> "cold" (higher or lower hint included)
    Examples:
        guess_feedback(42, 42) -> "correct"
        guess_feedback(42, 45) -> "close: go lower"
        guess_feedback(42, 90) -> "cold: go lower"
        guess_feedback(42, 10) -> "cold: go higher"
    """
    # TODO: your answer. Hint: abs(a - b) gives the distance between them.
    return None  # type: ignore[return-value]


def savings_days(daily_saving: int, goal: int) -> int:
    """Return how many days of saving 'daily_saving' are needed to reach
    'goal' (a while loop is the natural tool).

    Example: savings_days(200, 1000) -> 5
    """
    # TODO: your answer
    return None  # type: ignore[return-value]
