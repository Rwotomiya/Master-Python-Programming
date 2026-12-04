"""Tests for Module 04 exercises.

Run from the repository root:  pytest modules/04-data-structures
"""
import pytest

from exercises import (
    cheapest_stall,
    count_transactions,
    last_item,
    phone_book,
    prices_by_affordability,
    running_balance,
    total_basket,
    unique_words,
    word_lengths,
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


def test_total_basket():
    assert _run(total_basket, [2500, 3800, 1500]) == 7800
    assert _run(total_basket, []) == 0


def test_last_item():
    assert _run(last_item, ["mango", "posho", "rice"]) == "rice"
    assert _run(last_item, ["only"]) == "only"


def test_unique_words():
    assert _run(unique_words, ["mango", "posho", "mango"]) == 2
    assert _run(unique_words, []) == 0


# ---------------------------- MEDIUM ---------------------------------------


def test_phone_book():
    book = {"Amina": "0771234567", "Ocen": "0782345678"}
    assert _run(phone_book, book, "Amina") == "0771234567"
    assert _run(phone_book, book, "Wanjiru") == "not found"


def test_word_lengths():
    assert _run(word_lengths, "buy fresh mango") == {
        "buy": 3,
        "fresh": 5,
        "mango": 5,
    }
    assert _run(word_lengths, "") == {}


def test_cheapest_stall():
    stalls = [
        {"name": "Amina", "item": "mangoes", "price": 600},
        {"name": "Ocen", "item": "posho", "price": 3800},
        {"name": "Wanjiru", "item": "rice", "price": 7000},
    ]
    assert _run(cheapest_stall, stalls) == stalls[0]
    assert _run(cheapest_stall, [stalls[2]]) == stalls[2]


# --------------------------- CHALLENGE -------------------------------------


def test_count_transactions():
    kinds = ["send", "withdraw", "send", "deposit"]
    assert _run(count_transactions, kinds) == {
        "send": 2,
        "withdraw": 1,
        "deposit": 1,
    }


def test_running_balance():
    txs = [("deposit", 1000), ("withdraw", 400), ("deposit", 200)]
    assert _run(running_balance, txs) == [1000, 600, 800]
    assert _run(running_balance, []) == []


def test_prices_by_affordability():
    items = {"mango": 600, "rice": 7000, "beans": 4500}
    assert _run(prices_by_affordability, items, 5000) == ["mango", "beans"]
    assert _run(prices_by_affordability, items, 500) == []
    assert _run(prices_by_affordability, items, 7000) == ["mango", "beans", "rice"]
