"""Tests for Module 08 exercises.

Run from the repository root:  pytest modules/08-modules-and-packages
"""
import pytest

from exercises import (
    circle_circumference,
    describe_name,
    discount_price,
    roll_dice,
    use_shopcalc,
)


def _run(func, *args):
    try:
        result = func(*args)
    except NotImplementedError:
        result = None
    if result is None:
        pytest.skip(f"{func.__name__} is not implemented yet")
    return result


# ----------------------------- EASY ----------------------------------------


def test_circle_circumference():
    assert _run(circle_circumference, 1.0) == pytest.approx(6.2831853)
    assert _run(circle_circumference, 0.0) == 0.0


def test_roll_dice():
    sides = 6
    value = _run(roll_dice, sides)
    assert 1 <= value <= sides
    # Two hundred rolls must not all be identical (a constant-returning stub
    # would fail this; true randomness practically never does).
    rolls = {roll_dice(sides) for _ in range(200)}
    assert len(rolls) > 1


# ---------------------------- MEDIUM ---------------------------------------


def test_use_shopcalc():
    result = _run(use_shopcalc, [2500, 3800, 1500], 3000)
    if not isinstance(result, dict):
        pytest.skip("use_shopcalc is not implemented yet")
    assert result["total"] == 7800
    assert result["with_vat"] == pytest.approx(7800 * 1.18, rel=1e-2)
    assert result["affordable"] == [1500, 2500]


def test_discount_price():
    assert _run(discount_price, 1000, 12) == pytest.approx(10800.0)
    assert _run(discount_price, 1000, 5) == pytest.approx(5000.0)


# --------------------------- CHALLENGE -------------------------------------


def test_describe_name():
    # The exercises module is imported as "exercises", so __name__ must say so.
    assert _run(describe_name) == "exercises"
