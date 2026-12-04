"""Tests for Module 10 exercises.

Unimplemented stubs return None (and the custom exception class doesn't
exist yet), so each test SKIPS instead of failing.
"""

from __future__ import annotations

import pytest

import exercises  # noqa: E402  (conftest adds this folder to sys.path)


# ---------------------------------------------------------------------------
# EASY
# ---------------------------------------------------------------------------
def test_parse_age_valid():
    got = exercises.parse_age("17")
    if got is None:
        pytest.skip("parse_age not implemented yet")
    assert got == 17


def test_parse_age_invalid_raises_valueerror():
    try:
        exercises.parse_age("seventeen")
    except ValueError as err:
        assert "whole number" in str(err)
    except Exception:
        pytest.fail("parse_age raised the wrong exception type")
    else:
        pytest.skip("parse_age not implemented yet (or does not raise yet)")


# ---------------------------------------------------------------------------
# MEDIUM
# ---------------------------------------------------------------------------
def test_divide_valid():
    got = exercises.divide(10, 4)
    if got is None:
        pytest.skip("divide not implemented yet")
    assert got == pytest.approx(2.5)


def test_divide_by_zero():
    try:
        exercises.divide(1, 0)
    except ZeroDivisionError as err:
        assert "zero" in str(err).lower()
    except Exception:
        pytest.fail("divide raised the wrong exception type")
    else:
        pytest.skip("divide not implemented yet (or does not raise yet)")


def _get_insufficient_funds_error():
    """Return the learner's custom exception class, or None if absent."""
    return getattr(exercises, "InsufficientFundsError", None)


def test_withdraw_normal():
    got = exercises.withdraw(50000, 20000)
    if got is None:
        pytest.skip("withdraw not implemented yet")
    assert got == 30000.0


def test_withdraw_negative_amount():
    if exercises.withdraw(50000, 20000) is None:
        pytest.skip("withdraw not implemented yet")
    with pytest.raises(ValueError):
        exercises.withdraw(50000, -5)


def test_withdraw_insufficient_funds():
    err_cls = _get_insufficient_funds_error()
    if err_cls is None:
        pytest.skip("InsufficientFundsError not defined yet")
    with pytest.raises(err_cls) as info:
        exercises.withdraw(1000, 5000)
    assert "insufficient funds" in str(info.value).lower()


def test_custom_exception_is_subclass_of_exception():
    err_cls = _get_insufficient_funds_error()
    if err_cls is None:
        pytest.skip("InsufficientFundsError not defined yet")
    assert issubclass(err_cls, Exception)


# ---------------------------------------------------------------------------
# CHALLENGE
# ---------------------------------------------------------------------------
def test_run_tests_summary():
    if exercises.run_tests([]) is None:
        pytest.skip("run_tests not implemented yet")
    runner = exercises.run_tests

    def ok():
        assert 1 + 1 == 2

    def bad():
        assert 1 + 1 == 3, "math"

    def boom():
        raise KeyError("x")

    result = runner([ok, bad, boom])
    assert result["passed"] == ["ok"]
    # startswith: under pytest, assert rewriting decorates the message
    # ("math\nassert (1 + 1) == 3"); under plain python it is just "math".
    assert len(result["failed"]) == 1
    assert result["failed"][0][0] == "bad"
    assert result["failed"][0][1].startswith("math")
    assert result["errors"] == [("boom", "KeyError")]


def test_run_tests_empty():
    got = exercises.run_tests([])
    if got is None:
        pytest.skip("run_tests not implemented yet")
    assert got == {"passed": [], "failed": [], "errors": []}


def test_run_tests_assert_without_message():
    if exercises.run_tests([]) is None:
        pytest.skip("run_tests not implemented yet")

    def silent_fail():
        assert 2 == 3

    result = exercises.run_tests([silent_fail])
    assert len(result["failed"]) == 1
    name, message = result["failed"][0]
    assert name == "silent_fail"
    assert isinstance(message, str)  # empty message is fine
