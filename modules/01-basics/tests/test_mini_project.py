"""Tests for the Module 01 mini-project solution.

These tests import the SOLUTION file. While you work on mini_project.py this
suite still passes (the solution is provided); use the tests to verify your
own version by pointing them at your file or comparing outputs by hand.
"""
import importlib
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "solutions"))
solution = importlib.import_module("mini_project_solution")


def test_item_costs():
    assert solution.item1_cost == 5000
    assert solution.item2_cost == 3800
    assert solution.item3_cost == 4500


def test_total():
    assert solution.total == 13300


def test_discount_and_final():
    assert solution.discount == pytest.approx(1330.0)
    assert solution.final_total == pytest.approx(11970.0)


def test_notes_and_change():
    assert solution.notes_needed == 3
    assert solution.change == pytest.approx(5000 * 3 - 11970)
