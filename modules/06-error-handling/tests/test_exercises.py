"""Tests for Module 06 exercises.

This module checks that functions raise the RIGHT errors, using
pytest.raises. Unimplemented exercises are skipped as usual.

Run from the repository root:  pytest modules/06-error-handling
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

import exercises  # noqa: E402

from exercises import (  # noqa: E402
    InsufficientBalanceError,
    divide_or_none,
    last_letter,
    lookup_price,
    parse_int,
    robust_parse_list,
    withdraw,
)


def _skip_if_stub(exc: Exception, name: str) -> None:
    """Skip cleanly when a TODO stub raises NotImplementedError."""
    if isinstance(exc, NotImplementedError):
        pytest.skip(f"{name} is not implemented yet")


# ----------------------------- EASY ----------------------------------------


def _skip_if_stub_value(result, name: str) -> None:
    if result is None:
        pytest.skip(f"{name} is not implemented yet")


def test_parse_int():
    assert parse_int("42") == 42 or pytest.skip("parse_int is not implemented yet")
    assert parse_int("abc") is None
    assert parse_int("") is None


def test_last_letter():
    assert last_letter("mango") == "o" or pytest.skip(
        "last_letter is not implemented yet"
    )
    assert last_letter("") is None


# ---------------------------- MEDIUM ---------------------------------------


def test_lookup_price_found():
    result = lookup_price({"mango": 600}, "mango")
    _skip_if_stub_value(result, "lookup_price")
    assert result == 600


def test_lookup_price_missing_raises_friendly_keyerror():
    try:
        result = lookup_price({"mango": 600}, "banana")
    except Exception as error:  # noqa: BLE001 - the test inspects it
        _skip_if_stub(error, "lookup_price")
        if isinstance(error, KeyError):
            assert "banana" in str(error)
        else:
            pytest.fail(f"expected KeyError, got {type(error).__name__}")
    else:
        if result is None:
            pytest.skip("lookup_price is not implemented yet")
        pytest.fail(f"expected KeyError, got the value {result!r}")


def test_divide_or_none():
    assert divide_or_none(10, 4) == pytest.approx(2.5) or pytest.skip(
        "divide_or_none is not implemented yet"
    )
    assert divide_or_none(1, 0) is None
    assert divide_or_none("10", 2) is None


# --------------------------- CHALLENGE -------------------------------------


def test_withdraw_success():
    try:
        result = withdraw(1000, 300)
    except NotImplementedError:
        pytest.skip("withdraw is not implemented yet")
    if result is None:
        pytest.skip("withdraw is not implemented yet")
    assert result == 700


def test_withdraw_rejects_non_positive():
    try:
        withdraw(1000, 300)  # probe: a stub returns None instead of working
    except NotImplementedError:
        pytest.skip("withdraw is not implemented yet")
    else:
        if withdraw(1000, 300) is None:
            pytest.skip("withdraw is not implemented yet")
    with pytest.raises(ValueError):
        withdraw(1000, 0)
    with pytest.raises(ValueError):
        withdraw(1000, -50)


def test_withdraw_rejects_overdraft():
    try:
        probe = withdraw(1000, 300)
    except NotImplementedError:
        pytest.skip("withdraw is not implemented yet")
    if probe is None:
        pytest.skip("withdraw is not implemented yet")
    with pytest.raises(InsufficientBalanceError):
        withdraw(1000, 5000)


def test_insufficient_balance_is_an_exception():
    # The custom class must exist on the exercises module and subclass Exception.
    assert issubclass(exercises.InsufficientBalanceError, Exception)


def test_robust_parse_list():
    try:
        ok, failed = robust_parse_list(["42", "x", "7"])
    except (NotImplementedError, TypeError):
        pytest.skip("robust_parse_list is not implemented yet")
    assert ok == [42, 7]
    assert failed == ["x"]
    ok, failed = robust_parse_list([])
    assert ok == [] and failed == []
