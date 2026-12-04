"""Tests for Module 05 exercises.

Run from the repository root:  pytest modules/05-strings-and-files
"""
import pytest

from exercises import (
    caesar_shift,
    censor_words,
    clean_name,
    count_vowels,
    format_receipt_line,
    initials_v2,
    is_phone_number,
    parse_prices,
    slugify,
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


def test_clean_name():
    assert _run(clean_name, "  amina okello ") == "Amina Okello"
    assert _run(clean_name, "OCEN") == "Ocen"


def test_is_phone_number():
    assert _run(is_phone_number, "0771234567") is True
    assert _run(is_phone_number, "0392123456") is True
    assert _run(is_phone_number, "07123") is False
    assert _run(is_phone_number, "0771234abc") is False
    assert _run(is_phone_number, "1771234567") is False


def test_initials_v2():
    assert _run(initials_v2, "Daudi Vincent Rwotomiya") == "D.V.R."
    assert _run(initials_v2, "amina") == "A."


# ---------------------------- MEDIUM ---------------------------------------


def test_slugify():
    assert (
        _run(slugify, "  Mobile Money &   Savings Guide ")
        == "mobile-money-savings-guide"
    )
    assert _run(slugify, "Hello, World!") == "hello-world"


def test_count_vowels():
    assert _run(count_vowels, "Mangoes are sweet") == 7
    assert _run(count_vowels, "xyz") == 0
    assert _run(count_vowels, "") == 0


def test_format_receipt_line():
    expected = f"{'Tomatoes':<12}{'x2':>7}{5000:>10,}"
    assert _run(format_receipt_line, "Tomatoes", 2, 2500) == expected
    assert _run(format_receipt_line, "Posho", 1, 3800) == (
        "Posho           x1     3,800"
    )
    assert len(_run(format_receipt_line, "Onions", 3, 1500)) == 29


# --------------------------- CHALLENGE -------------------------------------


def test_censor_words():
    assert (
        _run(censor_words, "This price is CRAZY!", ["crazy"])
        == "This price is *****!"
    )
    assert _run(censor_words, "cheap cheap cheap", ["cheap"]) == "***** ***** *****"
    assert _run(censor_words, "fine prices", ["crazy"]) == "fine prices"


def test_parse_prices():
    text = "item,price\nmango,600\nposho,3800\n"
    assert _run(parse_prices, text) == {"mango": 600, "posho": 3800}
    assert _run(parse_prices, "") == {}


def test_caesar_shift():
    assert _run(caesar_shift, "mango", 1) == "nbohp"
    assert _run(caesar_shift, "Zaza", 2) == "Bcbc"
    assert _run(caesar_shift, "Fresh Fish!", 3) == "Iuhvk Ilvk!"
    assert _run(caesar_shift, "nbohp", -1) == "mango"
