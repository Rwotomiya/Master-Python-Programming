"""Module 05 mini-project: Mobile Money Statement.

Write mobile-money transactions to a CSV file, then read it back and
produce a summary. This is the file-handling half of Module 05 - the
string exercises cover the other half.

YOUR JOB: fill in the TODOs. Run with:  python mini_project.py
Compare with solutions/mini_project_solution.py; checked by
tests/test_mini_project.py (which uses a temporary folder, not yours).
"""
import csv
from pathlib import Path

# (kind, amount) pairs in the order they happened.
TRANSACTIONS: list[tuple[str, int]] = [
    ("deposit", 500_000),
    ("withdraw", 150_000),
    ("payment", 45_000),
    ("deposit", 120_000),
    ("withdraw", 30_000),
]

STATEMENT_FILE = Path(__file__).parent / "statement.csv"


def write_statement(path: Path, transactions: list[tuple[str, int]]) -> None:
    """Write transactions as CSV with a header row: kind,amount."""
    # TODO: your answer
    # Hints: open with mode "w", newline="", encoding="utf-8";
    # csv.writer(f).writerow(...) for the header, then loop and write.
    return None


def read_statement(path: Path) -> list[tuple[str, int]]:
    """Read the CSV back into a list of (kind, amount) tuples.

    The amount must be an int, not a string.
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def summarise(transactions: list[tuple[str, int]]) -> dict[str, int]:
    """Return {"total_in": ..., "total_out": ..., "net": ...}.

    Money IN = deposits. Money OUT = withdrawals and payments.
    net = total_in - total_out.
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


if __name__ == "__main__":
    write_statement(STATEMENT_FILE, TRANSACTIONS)
    loaded = read_statement(STATEMENT_FILE)
    summary = summarise(loaded)

    print(f"Statement saved to {STATEMENT_FILE.name} ({len(loaded)} transactions)")
    print(f"Money in:  {summary['total_in']:>10,}")
    print(f"Money out: {summary['total_out']:>10,}")
    print(f"Net:       {summary['net']:>10,}")
