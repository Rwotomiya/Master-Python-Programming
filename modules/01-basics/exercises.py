"""Module 01 exercises: variables, types, printing, input, and operators.

Fill in each function where you see TODO. Start with the easy ones.
Every function below is tested in tests/test_exercises.py - run

    pytest modules/01-basics

from the repository root to check your answers. Tests of functions you have
not written yet will show as "skipped", not failed.
"""
from math import pi

# ===========================================================================
# EASY
# ===========================================================================


def greet(name: str) -> str:
    """Return the greeting: 'Hello, [name]! Welcome to Python.'

    Example: greet("Ocen") -> "Hello, Ocen! Welcome to Python."
    Use an f-string.
    """
    # TODO: replace None with your answer
    return None  # type: ignore[return-value]


def introduce(name: str, age: int, town: str) -> str:
    """Return one sentence: '[name] is [age] years old and lives in [town].'

    Example: introduce("Amina", 19, "Kampala")
             -> "Amina is 19 years old and lives in Kampala."
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def divide_fairly(total: int, people: int) -> tuple[int, int]:
    """Split 'total' shillings evenly between 'people'.

    Return a tuple (amount_each, leftover) using // and %.
    Example: divide_fairly(2500, 3) -> (833, 1)
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


# ===========================================================================
# MEDIUM
# ===========================================================================


def circle_area(radius: float) -> float:
    """Return the area of a circle: pi * radius squared.

    Use pi = 3.14159 (it is already imported above from the math module).
    Example: circle_area(2.0) -> 12.56636 (approximately)
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert a temperature. Formula: fahrenheit = celsius * 9/5 + 32.

    Example: celsius_to_fahrenheit(30.0) -> 86.0
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def seconds_to_minutes(seconds: int) -> str:
    """Return a readable duration like '2 min 5 s'.

    Example: seconds_to_minutes(125) -> "2 min 5 s"
    Use // for the minutes and % for the leftover seconds.
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


# ===========================================================================
# CHALLENGE
# ===========================================================================


def simple_calculator(a: float, b: float, operation: str) -> float:
    """Return the result of applying 'operation' to a and b.

    Supported operations: "add", "subtract", "multiply", "divide".
    If the operation is unknown, return -1.0 (a proper version that raises
    an error comes in Module 06).
    Examples:
        simple_calculator(10, 5, "add")      -> 15.0
        simple_calculator(10, 5, "divide")   -> 2.0
        simple_calculator(10, 5, "power")    -> -1.0
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def swap_variables(a: str, b: str) -> tuple[str, str]:
    """Return the two values swapped, WITHOUT a third temporary variable.

    Python has a neat one-line trick for this (search: "tuple unpacking").
    Example: swap_variables("mango", "banana") -> ("banana", "mango")
    """
    # TODO: your answer
    return None  # type: ignore[return-value]
