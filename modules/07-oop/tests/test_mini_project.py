"""Tests for the Module 07 mini-project solution."""
import importlib
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "solutions"))
solution = importlib.import_module("mini_project_solution")

Shop = solution.Shop
InsufficientStockError = solution.InsufficientStockError


@pytest.fixture()
def shop() -> Shop:
    s = Shop()
    s.restock("mangoes", 50, 600)
    s.restock("posho", 20, 3800)
    return s


def test_till_after_sales(shop: Shop):
    shop.sell("mangoes", 5)      # 3,000
    shop.sell("posho", 2)        # 7,600
    assert shop.till == 10_600


def test_sell_returns_sale_total(shop: Shop):
    assert shop.sell("mangoes", 2) == 1_200


def test_sell_updates_stock(shop: Shop):
    shop.sell("mangoes", 5)
    assert shop.stock["mangoes"]["qty"] == 45


def test_sell_refusals(shop: Shop):
    with pytest.raises(ValueError):
        shop.sell("mangoes", 0)
    with pytest.raises(KeyError):
        shop.sell("fish", 1)
    with pytest.raises(InsufficientStockError):
        shop.sell("posho", 999)


def test_receipt_all_or_nothing(shop: Shop):
    # The second sale is impossible: nothing at all may be sold.
    with pytest.raises(InsufficientStockError):
        shop.receipt([("mangoes", 3), ("posho", 10_000)])
    assert shop.till == 0
    assert shop.stock["mangoes"]["qty"] == 50


def test_receipt_format(shop: Shop):
    text = shop.receipt([("mangoes", 3), ("posho", 1)])
    lines = text.splitlines()
    assert lines[0] == "Item         Qty     Total"
    assert lines[1] == "mangoes        3     1,800"
    assert lines[2] == "posho          1     3,800"
    assert lines[3] == "TOTAL                5,600"
    assert shop.till == 5_600
