"""Tests for Module 01 exercises.

Run from the repository root:

    pytest modules/01-basics

Tests for exercises you have not implemented yet are SKIPPED, not failed.
Once you fill in a TODO correctly, its test passes automatically.
"""
import pytest

from exercises import (
    circle_area,
    celsius_to_fahrenheit,
    divide_fairly,
    greet,
    introduce,
    seconds_to_minutes,
    simple_calculator,
    swap_variables,
)


def _run(func, *args):
    """Call an exercise function, skipping its test if it is still a stub.

    Every exercise in this module returns a real value, so a None result
    means the TODO has not been filled in yet.
    """
    try:
        result = func(*args)
    except NotImplementedError:
        pytest.skip(f"{func.__name__} is not implemented yet")
    if result is None:
        pytest.skip(f"{func.__name__} is not implemented yet")
    return result


# ----------------------------- EASY ----------------------------------------


def test_greet():
    assert _run(greet, "Ocen") == "Hello, Ocen! Welcome to Python."
    assert _run(greet, "Amina") == "Hello, Amina! Welcome to Python."


def test_introduce():
    result = _run(introduce, "Amina", 19, "Kampala")
    assert result == "Amina is 19 years old and lives in Kampala."


def test_divide_fairly():
    assert _run(divide_fairly, 2500, 3) == (833, 1)
    assert _run(divide_fairly, 1000, 4) == (250, 0)


# ---------------------------- MEDIUM ---------------------------------------


def test_circle_area():
    assert _run(circle_area, 2.0) == pytest.approx(3.14159 * 4)
    assert _run(circle_area, 1.0) == pytest.approx(3.14159)


def test_celsius_to_fahrenheit():
    assert _run(celsius_to_fahrenheit, 30.0) == pytest.approx(86.0)
    assert _run(celsius_to_fahrenheit, 0.0) == pytest.approx(32.0)


def test_seconds_to_minutes():
    assert _run(seconds_to_minutes, 125) == "2 min 5 s"
    assert _run(seconds_to_minutes, 60) == "1 min 0 s"


# --------------------------- CHALLENGE -------------------------------------


def test_simple_calculator():
    assert _run(simple_calculator, 10, 5, "add") == pytest.approx(15.0)
    assert _run(simple_calculator, 10, 5, "subtract") == pytest.approx(5.0)
    assert _run(simple_calculator, 10, 5, "multiply") == pytest.approx(50.0)
    assert _run(simple_calculator, 10, 5, "divide") == pytest.approx(2.0)
    assert _run(simple_calculator, 10, 5, "power") == -1.0


def test_swap_variables():
    assert _run(swap_variables, "mango", "banana") == ("banana", "mango")
    assert _run(swap_variables, "1", "2") == ("2", "1")
