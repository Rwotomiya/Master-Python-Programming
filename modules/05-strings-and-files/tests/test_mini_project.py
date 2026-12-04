"""Tests for the Module 05 mini-project solution (uses a temp folder)."""
import importlib
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "solutions"))
solution = importlib.import_module("mini_project_solution")

TRANSACTIONS = [
    ("deposit", 500_000),
    ("withdraw", 150_000),
    ("payment", 45_000),
    ("deposit", 120_000),
    ("withdraw", 30_000),
]


@pytest.fixture()
def statement_path(tmp_path: Path) -> Path:
    return tmp_path / "statement.csv"


def test_write_then_read_roundtrip(statement_path: Path):
    solution.write_statement(statement_path, TRANSACTIONS)
    assert statement_path.exists()
    loaded = solution.read_statement(statement_path)
    assert loaded == TRANSACTIONS
    assert all(isinstance(amount, int) for _, amount in loaded)


def test_summarise():
    summary = solution.summarise(TRANSACTIONS)
    assert summary["total_in"] == 620_000
    assert summary["total_out"] == 225_000
    assert summary["net"] == 395_000


def test_summarise_empty():
    summary = solution.summarise([])
    assert summary == {"total_in": 0, "total_out": 0, "net": 0}
