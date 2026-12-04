"""Tests for Module 02 exercises.

Run from the repository root:  pytest modules/02-control-flow
Tests of TODOs you have not filled in yet are SKIPPED, not failed.
"""
import pytest

from exercises import (
    check_number,
    countdown,
    first_multiple,
    fizzbuzz,
    grade,
    guess_feedback,
    savings_days,
    sum_evens,
)


def _run(func, *args):
    """Call an exercise function, skipping its test if it is still a stub."""
    try:
        result = func(*args)
    except NotImplementedError:
        result = None
    if result is None:
        pytest.skip(f"{func.__name__} is not implemented yet")
    return result


# ----------------------------- EASY ----------------------------------------


def test_check_number():
    assert _run(check_number, 7) == "positive"
    assert _run(check_number, -5) == "negative"
    assert _run(check_number, 0) == "zero"


def test_sum_evens():
    assert _run(sum_evens, 10) == 30
    assert _run(sum_evens, 1) == 0
    assert _run(sum_evens, 7) == 12


def test_countdown():
    assert _run(countdown, 5) == [5, 4, 3, 2, 1]
    assert _run(countdown, 1) == [1]


# ---------------------------- MEDIUM ---------------------------------------


def test_grade():
    assert _run(grade, 85) == "A"
    assert _run(grade, 73) == "B"
    assert _run(grade, 60) == "C"
    assert _run(grade, 59) == "D"
    assert _run(grade, 49) == "F"


def test_fizzbuzz():
    assert _run(fizzbuzz, 5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert _run(fizzbuzz, 15)[-1] == "FizzBuzz"


def test_first_multiple():
    assert _run(first_multiple, 10, 7) == 14
    assert _run(first_multiple, 14, 7) == 14
    assert _run(first_multiple, 1, 5) == 5


# --------------------------- CHALLENGE -------------------------------------


def test_guess_feedback():
    assert _run(guess_feedback, 42, 42) == "correct"
    assert _run(guess_feedback, 42, 45) == "close: go lower"
    assert _run(guess_feedback, 42, 39) == "close: go higher"
    assert _run(guess_feedback, 42, 90) == "cold: go lower"
    assert _run(guess_feedback, 42, 10) == "cold: go higher"


def test_savings_days():
    assert _run(savings_days, 200, 1000) == 5
    assert _run(savings_days, 500, 1000) == 2
    assert _run(savings_days, 300, 1000) == 4
