"""Solution for the Module 06 mini-project: Bullet-Proof Savings App.

Run:  python mini_project_solution.py
"""


def handle_command(balance: int, line: str) -> tuple[int, str]:
    """Apply one command line to a balance, never crashing, never lying."""
    parts = line.split()
    if not parts:
        return (balance, "empty command")

    command = parts[0].lower()

    if command == "balance":
        return (balance, f"balance: {balance:,}")

    if command in ("deposit", "withdraw"):
        if len(parts) != 2:
            return (balance, f"usage: {command} <amount>")
        try:
            amount = int(parts[1])
        except ValueError:
            return (balance, f"invalid amount: {parts[1]}")
        if amount <= 0:
            return (balance, f"amount must be positive, got {amount}")
        if command == "withdraw" and amount > balance:
            return (balance, "insufficient balance")
        new_balance = balance + amount if command == "deposit" else balance - amount
        return (new_balance, f"{command}ed {amount:,}")

    return (balance, f"unknown command: {command}")


def main() -> None:
    """The interactive loop. Exits cleanly on 'quit' or Ctrl+C."""
    balance = 0
    print("Savings app. Commands: deposit N, withdraw N, balance, quit")
    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            break                      # input stream closed: leave politely
        if line.lower() in ("quit", "exit"):
            break
        balance, message = handle_command(balance, line)
        print(message)
    print(f"Final balance: {balance:,}")


if __name__ == "__main__":
    main()

# WHY THIS SHAPE:
# - ONE function owns ALL the messy cases; the loop in main() is 4 lines and
#   cannot crash, no matter what the user types.
# - Every failure path returns the balance UNCHANGED plus an explanation.
#   The balance is never half-updated - each command either fully applies
#   or fully fails. (That principle has a name in databases: atomicity.)
# - Guards run cheapest-first: empty line, unknown word, bad amount,
#   non-positive, overdraft. By the time we do arithmetic, the input is
#   proven good, so no try/except is needed around the maths itself.
# - `int(parts[1])` inside try/except is the only place input text touches
#   a number - one boundary, one guard, easy to find later.
