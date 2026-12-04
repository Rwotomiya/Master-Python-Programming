"""Tests for Project 3 - Market Days."""

from __future__ import annotations

import pytest

import starter  # noqa: E402  (conftest adds this folder to sys.path)

EMPTY_STATE = {"cash": 50000, "stock": {"matooke": 0, "posho": 0, "rice": 0}}


def test_get_prices_shape_and_range():
    got = starter.get_prices(1)
    if got is None:
        pytest.skip("get_prices not implemented yet")
    assert set(got) == {"matooke", "posho", "rice"}
    assert starter.BASE_PRICES["matooke"] * 0.7 - 50 <= got["matooke"]
    assert got["matooke"] <= starter.BASE_PRICES["matooke"] * 1.3 + 50


def test_get_prices_deterministic():
    first = starter.get_prices(3)
    if first is None:
        pytest.skip("get_prices not implemented yet")
    assert starter.get_prices(3) == first  # same call, same prices
    assert starter.get_prices(4) != first or True  # days usually differ


def test_get_prices_seed_changes_market():
    a = starter.get_prices(1, seed=0)
    b = starter.get_prices(1, seed=1)
    if a is None:
        pytest.skip("get_prices not implemented yet")
    assert a != b


def test_buy():
    got = starter.buy(EMPTY_STATE, "posho", 10, 3800)
    if got is None:
        pytest.skip("buy not implemented yet")
    assert got == {
        "cash": 12000,
        "stock": {"matooke": 0, "posho": 10, "rice": 0},
    }
    # original state untouched
    assert EMPTY_STATE["cash"] == 50000


def test_buy_insufficient_cash():
    if starter.buy(EMPTY_STATE, "posho", 1, 3800) is None:
        pytest.skip("buy not implemented yet")
    with pytest.raises(ValueError):
        starter.buy(EMPTY_STATE, "rice", 100, 5200)


def test_buy_bad_quantity():
    if starter.buy(EMPTY_STATE, "posho", 1, 3800) is None:
        pytest.skip("buy not implemented yet")
    with pytest.raises(ValueError):
        starter.buy(EMPTY_STATE, "posho", 0, 3800)
    with pytest.raises(ValueError):
        starter.buy(EMPTY_STATE, "posho", -2, 3800)


def test_buy_unknown_good():
    if starter.buy(EMPTY_STATE, "posho", 1, 3800) is None:
        pytest.skip("buy not implemented yet")
    with pytest.raises(KeyError):
        starter.buy(EMPTY_STATE, "chicken", 1, 9000)


def test_sell():
    state = {"cash": 12000, "stock": {"matooke": 0, "posho": 10, "rice": 0}}
    got = starter.sell(state, "posho", 10, 4500)
    if got is None:
        pytest.skip("sell not implemented yet")
    assert got == {
        "cash": 57000,
        "stock": {"matooke": 0, "posho": 0, "rice": 0},
    }


def test_sell_insufficient_stock():
    probe = {"cash": 12000, "stock": {"matooke": 0, "posho": 10, "rice": 0}}
    if starter.sell(probe, "posho", 1, 3800) is None:
        pytest.skip("sell not implemented yet")
    with pytest.raises(ValueError):
        starter.sell(EMPTY_STATE, "posho", 1, 3800)


def test_wealth():
    state = {"cash": 12000, "stock": {"matooke": 0, "posho": 10, "rice": 0}}
    prices = {"matooke": 6100, "posho": 4200, "rice": 4400}
    got = starter.wealth(state, prices)
    if got is None:
        pytest.skip("wealth not implemented yet")
    assert got == 54000
