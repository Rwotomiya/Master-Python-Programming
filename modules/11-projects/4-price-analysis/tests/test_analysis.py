"""Tests for Project 4 - Market Price Analysis."""

from __future__ import annotations

import pytest

import starter  # noqa: E402  (conftest adds this folder to sys.path)

ROWS = [
    {"date": "2025-01-06", "market": "nakasero", "product": "matooke", "price": 8000.0},
    {"date": "2025-01-06", "market": "nakasero", "product": "posho", "price": 3800.0},
    {"date": "2025-01-06", "market": "owino", "product": "matooke", "price": 7500.0},
    {"date": "2025-01-06", "market": "owino", "product": "posho", "price": 4100.0},
    {"date": "2025-01-07", "market": "nakasero", "product": "matooke", "price": 8400.0},
    {"date": "2025-01-07", "market": "nakasero", "product": "posho", "price": 3800.0},
    {"date": "2025-01-07", "market": "owino", "product": "matooke", "price": 7800.0},
    {"date": "2025-01-07", "market": "owino", "product": "posho", "price": 4000.0},
]


def test_load_prices(tmp_path):
    path = tmp_path / "prices.csv"
    path.write_text(
        "date,market,product,price\n"
        "2025-01-06,nakasero,matooke,8000\n"
        "2025-01-06,owino,posho,4100\n",
        encoding="utf-8",
    )
    got = starter.load_prices(path)
    if got is None:
        pytest.skip("load_prices not implemented yet")
    assert got == [
        {"date": "2025-01-06", "market": "nakasero", "product": "matooke", "price": 8000.0},
        {"date": "2025-01-06", "market": "owino", "product": "posho", "price": 4100.0},
    ]
    assert isinstance(got[0]["price"], float)


def test_load_prices_missing_file_raises(tmp_path):
    probe = tmp_path / "prices.csv"
    probe.write_text("date,market,product,price\n", encoding="utf-8")
    if starter.load_prices(probe) is None:
        pytest.skip("load_prices not implemented yet")
    with pytest.raises(FileNotFoundError):
        starter.load_prices(tmp_path / "missing.csv")


def test_price_summary():
    got = starter.price_summary(ROWS, "posho")
    if got is None:
        pytest.skip("price_summary not implemented yet")
    assert got["mean"] == pytest.approx(3925.0)
    assert got["median"] == pytest.approx(3900.0)
    assert got["min"] == 3800.0
    assert got["max"] == 4100.0


def test_price_summary_no_rows():
    got = starter.price_summary([], "posho")
    if got is None:
        pytest.skip("price_summary not implemented yet")
    assert got == {"mean": 0.0, "median": 0.0, "min": 0.0, "max": 0.0} or got == {}


def test_by_market():
    got = starter.by_market(ROWS, "matooke")
    if got is None:
        pytest.skip("by_market not implemented yet")
    assert got == {"nakasero": 8200.0, "owino": 7650.0}


def test_daily_change():
    got = starter.daily_change(ROWS, "matooke", "nakasero")
    if got is None:
        pytest.skip("daily_change not implemented yet")
    assert got == [400.0]
    assert starter.daily_change(ROWS, "rice", "nakasero") == []


def test_most_volatile():
    got = starter.most_volatile(ROWS)
    if got is None:
        pytest.skip("most_volatile not implemented yet")
    # matooke spread 900 (7500..8400) vs posho spread 300
    assert got == "matooke"
