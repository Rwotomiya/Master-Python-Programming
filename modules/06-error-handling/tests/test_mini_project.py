"""Tests for the Module 06 mini-project solution."""
import importlib
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "solutions"))
solution = importlib.import_module("mini_project_solution")


def _run(balance: int, line: str) -> tuple[int, str]:
    result = solution.handle_command(balance, line)
    if result is None:
        pytest.skip("handle_command is not implemented yet")
    return result


def test_deposit():
    assert _run(1000, "deposit 500") == (1500, "deposited 500")


def test_withdraw_ok():
    assert _run(1000, "withdraw 400") == (600, "withdrawed 400")


def test_withdraw_overdraft_unchanged():
    assert _run(1000, "withdraw 2000") == (1000, "insufficient balance")


def test_bad_amount_unchanged():
    assert _run(1000, "deposit abc") == (1000, "invalid amount: abc")


def test_negative_amount_unchanged():
    result = _run(1000, "deposit -50")
    assert result[0] == 1000
    assert "positive" in result[1]


def test_unknown_command_unchanged():
    assert _run(1000, "steal 50") == (1000, "unknown command: steal")


def test_balance_command():
    assert _run(1000, "balance") == (1000, "balance: 1,000")


def test_empty_command_unchanged():
    result = _run(1000, "")
    assert result[0] == 1000
