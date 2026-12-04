"""Tests for Module 07 exercises.

Classes here are implemented by adding methods to stubs in exercises.py, so
each test constructs the class and skips if the constructor is not written
yet (a stub class raises TypeError when given arguments).

Run from the repository root:  pytest modules/07-oop
"""
import pytest

from exercises import Book, InsufficientStockError, Inventory, ScoreBoard


def _construct(cls, *args, method: str | None = None):
    """Instantiate an exercise class, skipping if it is still a stub.

    A stub either cannot take arguments (TypeError) or has no methods yet
    (AttributeError on the probe) - both mean "not implemented yet".
    """
    try:
        obj = cls(*args)
    except TypeError:
        pytest.skip(f"{cls.__name__} is not implemented yet")
    if method is not None and not hasattr(obj, method):
        pytest.skip(f"{cls.__name__}.{method} is not implemented yet")
    return obj


# ----------------------------- EASY ----------------------------------------


def test_book_basics():
    book = _construct(Book, "Things Fall Apart", "Chinua Achebe", 209, method="is_long")
    assert book.title == "Things Fall Apart"
    assert book.author == "Chinua Achebe"
    assert book.pages == 209
    assert book.is_long() is False
    assert book.is_long(150) is True


def test_book_str():
    book = _construct(Book, "Purple Hibiscus", "Chimamanda Ngozi Adichie", 307)
    if type(book).__str__ is object.__str__:
        pytest.skip("Book.__str__ is not implemented yet")
    assert str(book) == "Purple Hibiscus by Chimamanda Ngozi Adichie (307 pages)"


# ---------------------------- MEDIUM ---------------------------------------


def test_scoreboard_record_and_total():
    board = _construct(ScoreBoard, method="record")
    board.record("Amina", 10)
    board.record("Ocen", 7)
    assert board.total() == 17
    assert board.best() == "Amina"


def test_scoreboard_empty():
    board = _construct(ScoreBoard, method="record")
    assert board.best() is None
    assert board.total() == 0


def test_scoreboard_rejects_bad_points():
    board = _construct(ScoreBoard, method="record")
    board.record("Amina", 10)   # probe: a stub raises TypeError here
    with pytest.raises(ValueError):
        board.record("Ocen", 0)
    with pytest.raises(ValueError):
        board.record("Ocen", -3)


# --------------------------- CHALLENGE -------------------------------------


def test_inventory_add_and_count():
    inv = _construct(Inventory, method="add")
    inv.add("mangoes", 5)
    assert inv.count("mangoes") == 5
    assert inv.count("fish") == 0


def test_inventory_rejects_bad_quantity():
    inv = _construct(Inventory, method="add")
    with pytest.raises(ValueError):
        inv.add("mangoes", 0)


def test_inventory_take_reduces_stock():
    inv = _construct(Inventory, method="take")
    inv.add("mangoes", 5)
    inv.take("mangoes", 2)
    assert inv.count("mangoes") == 3


def test_inventory_take_unknown_item():
    inv = _construct(Inventory, method="take")
    inv.add("mangoes", 5)
    with pytest.raises(KeyError):
        inv.take("fish", 1)


def test_inventory_take_insufficient_stock():
    inv = _construct(Inventory, method="take")
    inv.add("mangoes", 5)
    with pytest.raises(InsufficientStockError) as error:
        inv.take("mangoes", 9)
    assert "4" in str(error.value)   # the shortfall must be in the message
