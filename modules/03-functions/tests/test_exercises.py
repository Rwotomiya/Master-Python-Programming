"""Tests for Module 03 exercises.

Run from the repository root:  pytest modules/03-functions
"""
import pytest

from exercises import (
    collatz_steps,
    count_passes,
    highest_score,
    initials,
    is_even,
    is_prime,
    mobile_money_fee,
    repeat_greeting,
    to_shillings,
)


def _run(func, *args, **kwargs):
    try:
        result = func(*args, **kwargs)
    except NotImplementedError:
        result = None
    if result is None:
        pytest.skip(f"{func.__name__} is not implemented yet")
    return result


# ----------------------------- EASY ----------------------------------------


def test_repeat_greeting():
    assert _run(repeat_greeting, "Ocen", 2) == "Hello Ocen Hello Ocen"
    # The default value must be 3 - call without the second argument:
    assert _run(repeat_greeting, "Amina") == "Hello Amina Hello Amina Hello Amina"


def test_to_shillings():
    assert _run(to_shillings, 10.0) == pytest.approx(38000.0)
    assert _run(to_shillings, 5.0, 4000.0) == pytest.approx(20000.0)


def test_is_even():
    assert _run(is_even, 4) is True
    assert _run(is_even, 7) is False


# ---------------------------- MEDIUM ---------------------------------------


def test_highest_score():
    assert _run(highest_score, [87, 42, 91]) == 91
    assert _run(highest_score, [5]) == 5
    assert _run(highest_score, [3, 3, 3]) == 3


def test_count_passes():
    assert _run(count_passes, [87, 42, 64, 38]) == 2
    assert _run(count_passes, [87, 42], 80) == 1
    assert _run(count_passes, [50, 49]) == 1


def test_initials():
    assert _run(initials, "Daudi Vincent Rwotomiya") == "DVR"
    assert _run(initials, "amina") == "A"


# --------------------------- CHALLENGE -------------------------------------


def test_mobile_money_fee():
    assert _run(mobile_money_fee, 1000) == 25
    assert _run(mobile_money_fee, 2500) == 25
    assert _run(mobile_money_fee, 2501) == 60
    assert _run(mobile_money_fee, 10000) == 60
    assert _run(mobile_money_fee, 50000) == 150
    assert _run(mobile_money_fee, 200000) == 300


def test_is_prime():
    assert _run(is_prime, 2) is True
    assert _run(is_prime, 13) is True
    assert _run(is_prime, 1) is False
    assert _run(is_prime, 15) is False
    assert _run(is_prime, 97) is True


def test_collatz_steps():
    assert _run(collatz_steps, 6) == 8
    assert _run(collatz_steps, 1) == 0
    assert _run(collatz_steps, 7) == 16
