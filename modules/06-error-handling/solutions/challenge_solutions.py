"""Worked solutions: CHALLENGE exercises. Read the WHY, not just the code."""


class InsufficientBalanceError(Exception):
    """Raised when a withdrawal exceeds the available balance.

    (Same class as in ../exercises.py - repeated here so this file runs
    standalone. In a real project you would import it from one place.)
    """


# --- Solution 5: withdraw -------------------------------------------------------
def withdraw(balance: int, amount: int) -> int:
    """Withdraw from a balance, refusing bad amounts and overdrafts."""
    if amount <= 0:
        raise ValueError(f"amount must be positive, got {amount}")
    if amount > balance:
        shortfall = amount - balance
        raise InsufficientBalanceError(
            f"cannot withdraw {amount:,}: short by {shortfall:,}"
        )
    return balance - amount


# WHY THIS WORKS:
# Guard clauses first: refuse the impossible inputs at the top, leave the
# happy path unindented at the bottom. Anyone reading the function sees the
# rules in the order a bank teller would apply them.
# WHY RAISE instead of returning -1 (the Module 01 version): a caller who
# forgets to check for -1 quietly records a fake balance. An exception
# cannot be ignored by accident - if nobody catches it, the program stops
# with a traceback pointing at the exact bad call. Fail fast, fail loud.
# WHY THE CUSTOM CLASS: InsufficientBalanceError lets a caller react
# differently to "overdraft" than to "you typed a negative number":
#   try:
#       new_balance = withdraw(balance, amount)
#   except InsufficientBalanceError:
#       ...offer a smaller amount...
#   except ValueError:
#       ...fix the input...


# --- Solution 6: robust_parse_list ------------------------------------------------
def robust_parse_list(texts: list[str]) -> tuple[list[int], list[str]]:
    """Split texts into successful ints and failures, keeping order."""
    ok: list[int] = []
    failed: list[str] = []
    for text in texts:
        try:
            ok.append(int(text))
        except ValueError:
            failed.append(text)
    return (ok, failed)


# WHY THIS WORKS:
# The per-item try/except is INSIDE the loop, so one bad value cannot abort
# the whole batch - each text gets its own chance. The two lists preserve
# the original order automatically, since we walk the input front to back.
# COMMON MISTAKE: wrapping the whole loop in one try. Then the first bad
# value ("x") would end the loop and "7" would never be processed - the
# result would be ([42], ["x", "7"]), wrong on two counts.
# RETURN SHAPE: a tuple of two lists, unpacked by callers as
# `ok, failed = robust_parse_list(...)`. Compare to returning one mixed
# list - the tuple makes it impossible to confuse successes with failures.


# --- Try them -------------------------------------------------------------------
if __name__ == "__main__":
    print(withdraw(1000, 300))
    for bad_call in [(1000, 0), (1000, 5000)]:
        try:
            withdraw(*bad_call)
        except ValueError as error:
            print(f"ValueError: {error}")
        except InsufficientBalanceError as error:
            print(f"InsufficientBalanceError: {error}")
    print(robust_parse_list(["42", "x", "7"]))
