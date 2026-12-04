"""Tests for the Module 03 mini-project solution."""
import importlib
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "solutions"))
solution = importlib.import_module("mini_project_solution")

SCORES = [87, 42, 64, 91, 55, 38, 76, 68, 50, 95, 61, 47]


def test_class_average():
    assert solution.class_average([80, 90, 100]) == pytest.approx(90.0)
    assert solution.class_average(SCORES) == pytest.approx(
        sum(SCORES) / len(SCORES)
    )


def test_letter_grade():
    assert solution.letter_grade(95) == "A"
    assert solution.letter_grade(76) == "B"
    assert solution.letter_grade(61) == "C"
    assert solution.letter_grade(50) == "D"
    assert solution.letter_grade(38) == "F"


def test_grade_distribution():
    dist = solution.grade_distribution(SCORES)
    assert dist == {"A": 3, "B": 1, "C": 3, "D": 2, "F": 3}


def test_pass_rate():
    assert solution.pass_rate(SCORES) == pytest.approx(9 / 12)
    assert solution.pass_rate(SCORES, 80) == pytest.approx(3 / 12)
