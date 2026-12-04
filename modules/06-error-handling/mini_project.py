"""Module 06 mini-project: The Bullet-Proof Savings App.

The original course's input code crashed on the first mistyped value.
This project builds the fix: an uncrashable command-line savings app.
Because real input() cannot run in tests, the app's logic is split so the
input handling lives in ONE function that takes a text line and returns a
result - exactly how real CLI programs are structured for testability.

YOUR JOB: fill in the TODOs. Run with:  python mini_project.py
Compare with solutions/mini_project_solution.py; checked by
tests/test_mini_project.py.
"""


def handle_command(balance: int, line: str) -> tuple[int, str]:
    """Apply one command line like "deposit 500" to a balance.

    Rules:
    - "deposit <amount>" / "withdraw <amount>": amount must be a whole
      number > 0; withdraw may not exceed the balance.
    - "balance": just report it.
    - anything else (bad word, bad amount, overdraft) leaves the balance
      UNCHANGED and returns an error message.
    Returns (new_balance, message).

    Examples:
        handle_command(1000, "deposit 500")   -> (1500, "deposited 500")
        handle_command(1000, "withdraw 2000") -> (1000, "insufficient balance")
        handle_command(1000, "deposit abc")   -> (1000, "invalid amount: abc")
        handle_command(1000, "steal 50")      -> (1000, "unknown command: steal")
    """
    # TODO: your answer.
    # Hints: split() the line; guard each failure with an early return;
    # wrap int() in try/except ValueError.
    return None  # type: ignore[return-value]


def main() -> None:
    """The interactive loop - only runs when you execute this file."""
    balance = 0
    print("Savings app. Commands: deposit N, withdraw N, balance, quit")
    while True:
        line = input("> ").strip()
        if line.lower() in ("quit", "exit"):
            break
        balance, message = handle_command(balance, line)
        print(message)
    print(f"Final balance: {balance:,}")


if __name__ == "__main__":
    main()
