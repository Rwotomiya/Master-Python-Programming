"""Tests for Module 09 exercises.

Unimplemented stubs return None, so each test SKIPS instead of failing.
"""

from __future__ import annotations

import random
from datetime import date

import pytest

import exercises  # noqa: E402  (conftest adds this folder to sys.path)


# ---------------------------------------------------------------------------
# EASY
# ---------------------------------------------------------------------------
def test_days_between():
    got = exercises.days_between(date(2025, 3, 10), date(2025, 3, 1))
    if got is None:
        pytest.skip("days_between not implemented yet")
    assert got == 9


def test_parse_date():
    got = exercises.parse_date("15/01/2025")
    if got is None:
        pytest.skip("parse_date not implemented yet")
    assert got == date(2025, 1, 15)


def test_top_counts():
    got = exercises.top_counts(["a", "b", "a", "c", "a", "b"])
    if got is None:
        pytest.skip("top_counts not implemented yet")
    assert got == [("a", 3), ("b", 2), ("c", 1)]


def test_price_summary():
    got = exercises.price_summary([1000.0, 2000.0, 3000.0])
    if got is None:
        pytest.skip("price_summary not implemented yet")
    assert got["mean"] == pytest.approx(2000.0)
    assert got["median"] == pytest.approx(2000.0)
    assert got["stdev"] == pytest.approx(1000.0)


# ---------------------------------------------------------------------------
# MEDIUM
# ---------------------------------------------------------------------------
def test_roll_dice():
    random.seed(1)
    got = exercises.roll_dice(10)
    if got is None:
        pytest.skip("roll_dice not implemented yet")
    assert sum(got.values()) == 10
    assert set(got) <= {1, 2, 3, 4, 5, 6}


def test_roll_dice_reproducible():
    random.seed(1)
    first = exercises.roll_dice(10)
    random.seed(1)
    second = exercises.roll_dice(10)
    if first is None or second is None:
        pytest.skip("roll_dice not implemented yet")
    assert first == second


def test_lucky_draw():
    random.seed(2)
    names = ["Amina", "Ocen", "Wanjiru", "Daudi"]
    got = exercises.lucky_draw(names, 2)
    if got is None:
        pytest.skip("lucky_draw not implemented yet")
    assert len(got) == 2
    assert len(set(got)) == 2  # no duplicates
    assert set(got) <= set(names)


def test_json_round_trip():
    record = {"item": "posho", "price": 3800}
    as_text = exercises.to_json(record)
    if as_text is None:
        pytest.skip("to_json not implemented yet")
    back = exercises.from_json(as_text)
    if back is None:
        pytest.skip("from_json not implemented yet")
    assert back == record
    assert isinstance(as_text, str)


def test_list_py_files(tmp_path):
    (tmp_path / "a.py").write_text("x = 1", encoding="utf-8")
    (tmp_path / "b.py").write_text("y = 2", encoding="utf-8")
    (tmp_path / "c.txt").write_text("hi", encoding="utf-8")
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "d.py").write_text("z = 3", encoding="utf-8")
    got = exercises.list_py_files(str(tmp_path))
    if got is None:
        pytest.skip("list_py_files not implemented yet")
    assert got == ["a.py", "b.py"]  # c.txt filtered, sub/d.py not recursive


# ---------------------------------------------------------------------------
# CHALLENGE
# ---------------------------------------------------------------------------
def test_generate_password_length_and_kinds():
    pw = exercises.generate_password(12)
    if pw is None:
        pytest.skip("generate_password not implemented yet")
    assert len(pw) == 12
    assert any(c.islower() for c in pw)
    assert any(c.isupper() for c in pw)
    assert any(c.isdigit() for c in pw)
    assert any(c in "!@#$%^&*()-_=+[]" for c in pw)


def test_generate_password_length():
    pw = exercises.generate_password(20)
    if pw is None:
        pytest.skip("generate_password not implemented yet")
    assert len(pw) == 20


def test_directory_report(tmp_path):
    for name in ("a.py", "b.py", "c.py", "read.md", "x.txt", "y.txt", "noext"):
        (tmp_path / name).write_text("x", encoding="utf-8")
    (tmp_path / "folder").mkdir()
    got = exercises.directory_report(str(tmp_path))
    if got is None:
        pytest.skip("directory_report not implemented yet")
    assert got == {".py": 3, ".md": 1, ".txt": 2, "": 1}


def test_next_delivery_skips_weekend():
    got = exercises.next_delivery(date(2025, 1, 15), 3)  # Wed -> Mon
    if got is None:
        pytest.skip("next_delivery not implemented yet")
    assert got == date(2025, 1, 20)
    assert got.weekday() < 5
