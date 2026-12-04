"""Solution for the Module 05 mini-project: Mobile Money Statement.

Run:  python mini_project_solution.py
"""
import csv
from pathlib import Path

TRANSACTIONS: list[tuple[str, int]] = [
    ("deposit", 500_000),
    ("withdraw", 150_000),
    ("payment", 45_000),
    ("deposit", 120_000),
    ("withdraw", 30_000),
]


def write_statement(path: Path, transactions: list[tuple[str, int]]) -> None:
    """Write transactions as CSV with a header row."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["kind", "amount"])
        for kind, amount in transactions:
            writer.writerow([kind, amount])


def read_statement(path: Path) -> list[tuple[str, int]]:
    """Read the CSV back into (kind, amount) tuples."""
    transactions = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)                       # skip the header row
        for kind, amount_text in reader:
            transactions.append((kind, int(amount_text)))
    return transactions


def summarise(transactions: list[tuple[str, int]]) -> dict[str, int]:
    """Totals of money in and out, plus the net."""
    total_in = sum(amount for kind, amount in transactions if kind == "deposit")
    total_out = sum(
        amount for kind, amount in transactions if kind in ("withdraw", "payment")
    )
    return {"total_in": total_in, "total_out": total_out, "net": total_in - total_out}


if __name__ == "__main__":
    statement = Path(__file__).parent / "statement.csv"
    write_statement(statement, TRANSACTIONS)
    loaded = read_statement(statement)
    summary = summarise(loaded)

    print(f"Statement saved to {statement.name} ({len(loaded)} transactions)")
    print(f"Money in:  {summary['total_in']:>10,}")
    print(f"Money out: {summary['total_out']:>10,}")
    print(f"Net:       {summary['net']:>10,}")

# WHY THE DETAILS MATTER:
# - newline="" for csv files: the module writes its own line endings; without
#   this you get blank rows between records on Windows.
# - next(reader) skips the header. The alternative is to read all rows and
#   slice rows[1:] - same result, more memory.
# - int(amount_text) at the boundary: everything in a CSV is text, and the
#   dict of numbers must contain real ints for the sums to work.
# - write_statement returns None on purpose: its job is an EFFECT (a file on
#   disk), not a value. Not every function needs a return value.
