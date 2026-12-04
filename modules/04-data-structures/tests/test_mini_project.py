"""Tests for the Module 04 mini-project solution."""
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "solutions"))
solution = importlib.import_module("mini_project_solution")

MARKET = {
    "Amina": {"mangoes": 600, "oranges": 400, "avocados": 1000},
    "Ocen": {"posho": 3800, "rice": 7000, "beans": 4500},
    "Wanjiru": {"rice": 6500, "sugar": 5200},
}


def test_stalls_selling():
    assert solution.stalls_selling(MARKET, "rice") == ["Ocen", "Wanjiru"]
    assert solution.stalls_selling(MARKET, "mangoes") == ["Amina"]
    assert solution.stalls_selling(MARKET, "fish") == []


def test_best_price():
    assert solution.best_price(MARKET, "rice") == ("Wanjiru", 6500)
    assert solution.best_price(MARKET, "mangoes") == ("Amina", 600)
    assert solution.best_price(MARKET, "fish") is None


def test_shopping_list_cost():
    assert solution.shopping_list_cost(MARKET, "rice", 2) == 13000
    assert solution.shopping_list_cost(MARKET, "mangoes", 5) == 3000
    assert solution.shopping_list_cost(MARKET, "fish", 1) == 0
