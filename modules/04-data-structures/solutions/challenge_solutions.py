"""Worked solutions: CHALLENGE exercises. Read the WHY, not just the code."""


# --- Solution 7: count_transactions ---------------------------------------------
def count_transactions(kinds: list[str]) -> dict[str, int]:
    """Count occurrences of each kind, in first-appearance order."""
    counts: dict[str, int] = {}
    for kind in kinds:
        counts[kind] = counts.get(kind, 0) + 1
    return counts


# WHY THIS WORKS:
# counts.get(kind, 0) reads the current count, or 0 for a kind we have not
# seen. Adding 1 and storing it back handles both cases in one line.
# Dicts keep insertion order (guaranteed since Python 3.7), so the first
# time a kind appears it enters the dict and later counts just update it.
# This "tally with a dict" pattern is one of the most common in data work.
# (Module 09 shows collections.Counter, which does the whole job - but you
# should be able to build it by hand first.)


# --- Solution 8: running_balance ---------------------------------------------------
def running_balance(transactions: list[tuple[str, int]]) -> list[int]:
    """Balance after every transaction, starting from 0."""
    balances = []
    balance = 0
    for kind, amount in transactions:     # unpack the tuple in the header
        if kind == "deposit":
            balance += amount
        else:                              # "withdraw" (and anything else)
            balance -= amount
        balances.append(balance)
    return balances


# WHY THIS WORKS:
# `for kind, amount in transactions` unpacks each (kind, amount) tuple into
# two variables in the loop header - no indexing, no temporary variables.
# We append AFTER updating, so each entry is the balance after that step,
# which matches the worked example: 1000, then 600, then 800.
# DESIGN NOTE: treating anything that is not "deposit" as a withdrawal is a
# shortcut. A stricter version validates the kind and complains about
# unknown values - that is exactly the Module 06 topic.


# --- Solution 9: prices_by_affordability ---------------------------------------------
def prices_by_affordability(items: dict[str, int], budget: int) -> list[str]:
    """Names of affordable items, cheapest first."""
    affordable = [name for name, price in items.items() if price <= budget]
    affordable.sort(key=lambda name: items[name])
    return affordable


# WHY THIS WORKS:
# .items() yields (name, price) pairs, the comprehension keeps names within
# budget, then .sort(key=...) reorders using each name's price as the sort
# key. Two small steps beat one clever one.
# One-line version (sorted() returns a NEW list, .sort() edits in place):
#   return sorted(
#       (name for name, price in items.items() if price <= budget),
#       key=lambda name: items[name],
#   )
# COMMON MISTAKE: sorting the dict directly - `sorted(items)` sorts the KEYS
# alphabetically, not by price. You must tell sorted() what value to use.


# --- Try them -------------------------------------------------------------------
if __name__ == "__main__":
    print(count_transactions(["send", "withdraw", "send", "deposit"]))
    print(running_balance([("deposit", 1000), ("withdraw", 400)]))
    items = {"mango": 600, "rice": 7000, "beans": 4500}
    print(prices_by_affordability(items, 5000))
