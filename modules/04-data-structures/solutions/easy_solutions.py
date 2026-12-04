"""Worked solutions: EASY exercises. Read the WHY, not just the code."""


# --- Solution 1: total_basket -------------------------------------------------
def total_basket(prices: list[int]) -> int:
    """Return the sum of all prices."""
    return sum(prices)


# WHY THIS WORKS:
# sum() is a built-in that does the counter loop from Module 02 for you.
# sum([]) is 0, so empty baskets need no special case.
# COMMON MISTAKE: sum(prices, start=0) misunderstanding - the second
# argument of sum() is a starting VALUE, not an index. Just sum(prices).


# --- Solution 2: last_item -----------------------------------------------------
def last_item(items: list[str]) -> str:
    """Return the last item."""
    return items[-1]


# WHY THIS WORKS:
# Negative indexes count from the end: -1 is the last, -2 the second-to-last.
# items[len(items) - 1] gives the same answer but says more than needed.
# NOTE: on an EMPTY list both versions raise IndexError - if empty lists are
# possible, check `if items:` first (Module 06 shows the full error handling).


# --- Solution 3: unique_words ---------------------------------------------------
def unique_words(words: list[str]) -> int:
    """Count distinct words."""
    return len(set(words))


# WHY THIS WORKS:
# A set silently discards duplicates - that is its defining property - and
# len() counts what is left. Two built-ins, zero loops.
# COMMON MISTAKE: returning set(words) instead of len(set(words)). The test
# wants a NUMBER. Always re-read what shape the answer must have.


# --- Try them ---------------------------------------------------------------
if __name__ == "__main__":
    print(total_basket([2500, 3800, 1500]))
    print(last_item(["mango", "posho", "rice"]))
    print(unique_words(["mango", "posho", "mango"]))
