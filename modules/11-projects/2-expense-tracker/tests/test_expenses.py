"""Tests for Project 2 - Mobile-Money Expense Tracker."""

from __future__ import annotations

import pytest

import starter  # noqa: E402  (conftest adds this folder to sys.path)


# ---------------------------------------------------------------------------
# transaction_fee - every tier boundary
# ---------------------------------------------------------------------------
def test_fee_tiers():
    got = starter.transaction_fee(1000)
    if got is None:
        pytest.skip("transaction_fee not implemented yet")
    assert starter.transaction_fee(1) == 25
    assert starter.transaction_fee(2500) == 25  # boundary: 25, not 60
    assert starter.transaction_fee(2501) == 60
    assert starter.transaction_fee(10000) == 60
    assert starter.transaction_fee(10001) == 150
    assert starter.transaction_fee(100000) == 150
    assert starter.transaction_fee(100001) == 300


def test_fee_rejects_non_positive():
    if starter.transaction_fee(100) is None:
        pytest.skip("transaction_fee not implemented yet")
    with pytest.raises(ValueError):
        starter.transaction_fee(0)
    with pytest.raises(ValueError):
        starter.transaction_fee(-50)


# ---------------------------------------------------------------------------
# add_expense / totals
# ---------------------------------------------------------------------------
def test_add_expense():
    got = starter.add_expense([], "posho", "food", 3800)
    if got is None:
        pytest.skip("add_expense not implemented yet")
    assert got == [{"item": "posho", "category": "food", "amount": 3800}]


def test_add_expense_rejects_bad_amount():
    if starter.add_expense([], "x", "f", 1) is None:
        pytest.skip("add_expense not implemented yet")
    with pytest.raises(ValueError):
        starter.add_expense([], "x", "f", 0)
    with pytest.raises(ValueError):
        starter.add_expense([], "x", "f", -10)


def test_total_spent():
    data = [
        {"item": "a", "category": "f", "amount": 100},
        {"item": "b", "category": "t", "amount": 250},
    ]
    got = starter.total_spent(data)
    if got is None:
        pytest.skip("total_spent not implemented yet")
    assert got == 350
    assert starter.total_spent([]) == 0


def test_by_category():
    data = [
        {"item": "p", "category": "food", "amount": 100},
        {"item": "q", "category": "food", "amount": 50},
        {"item": "r", "category": "taxi", "amount": 10},
    ]
    got = starter.by_category(data)
    if got is None:
        pytest.skip("by_category not implemented yet")
    assert got == {"food": 150, "taxi": 10}
    assert starter.by_category([]) == {}


def test_biggest_expense():
    data = [
        {"item": "a", "category": "f", "amount": 100},
        {"item": "b", "category": "t", "amount": 250},
    ]
    got = starter.biggest_expense(data)
    if got is None and data:
        # None is also the correct answer for an empty list - probe with
        # a non-empty list to tell "not implemented" from "no biggest".
        pytest.skip("biggest_expense not implemented yet")
    assert got == data[1]
    assert starter.biggest_expense([]) is None


# ---------------------------------------------------------------------------
# CSV persistence
# ---------------------------------------------------------------------------
def test_csv_round_trip(tmp_path):
    data = [
        {"item": "posho", "category": "food", "amount": 3800},
        {"item": "boda", "category": "transport", "amount": 1500},
    ]
    path = tmp_path / "expenses.csv"
    if starter.save_expenses(path, data) is None and not path.exists():
        pytest.skip("save_expenses not implemented yet")
    got = starter.load_expenses(path)
    if got is None:
        pytest.skip("load_expenses not implemented yet")
    assert len(got) == 2
    assert got[0]["item"] == "posho"
    assert got[0]["amount"] == 3800.0  # numbers, not the string "3800"
    assert isinstance(got[0]["amount"], float)
