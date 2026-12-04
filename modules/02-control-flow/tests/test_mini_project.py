"""Tests for the Module 02 mini-project solution."""
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "solutions"))
solution = importlib.import_module("mini_project_solution")


def test_feedback():
    assert solution.new_guess_feedback(42, 42) == "correct"
    assert solution.new_guess_feedback(42, 20) == "higher"
    assert solution.new_guess_feedback(42, 45) == "lower"


def test_play_round_counts_and_stops():
    guesses = [25, 37, 40, 41]
    assert solution.play_round(41, guesses) == 4


def test_play_round_ignores_guesses_after_success():
    # A correct guess at turn 2: the two later guesses must not be counted.
    guesses = [10, 42, 50, 1]
    assert solution.play_round(42, guesses) == 2


def test_play_round_never_found():
    assert solution.play_round(42, [1, 2, 3]) == 0
