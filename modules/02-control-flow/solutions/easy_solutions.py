"""Worked solutions: EASY exercises. Read the WHY, not just the code."""


# --- Solution 1: check_number -----------------------------------------------
def check_number(number: int) -> str:
    """Return "positive", "negative", or "zero"."""
    if number > 0:
        return "positive"
    if number < 0:
        return "negative"
    return "zero"


# WHY THIS WORKS:
# Returning directly from each branch means the final `return "zero"` only
# runs when neither condition matched - so no `else` is needed.
# COMMON MISTAKE: writing `if number > 0:` without indentation under it. The
# indented block IS the body of the if; Python refuses to run without it.
# COMMON MISTAKE: `return "Positive"` with a capital P. The test wants exact
# lowercase. Computers compare strings character by character.


# --- Solution 2: sum_evens ---------------------------------------------------
def sum_evens(limit: int) -> int:
    """Sum every even number from 1 to limit inclusive."""
    total = 0
    for n in range(2, limit + 1, 2):   # start at 2, step by 2: 2, 4, 6...
        total += n
    return total


# WHY THIS WORKS:
# range(2, limit + 1, 2) produces only the even numbers, so no `if` is needed
# inside the loop. `limit + 1` because range's stop value is excluded - the
# single most common range() mistake.
# Averages note: the counter pattern `total = 0` before the loop, `total += n`
# inside it, `return total` after it, is one of the most reused shapes in
# all of programming. Memorise it.


# --- Solution 3: countdown ---------------------------------------------------
def countdown(start: int) -> list[int]:
    """Count down from start to 1."""
    result = []
    for n in range(start, 0, -1):   # negative step walks backwards
        result.append(n)
    return result


# WHY THIS WORKS:
# A negative step makes range count down: range(5, 0, -1) is 5, 4, 3, 2, 1.
# The stop value 0 is excluded, which is exactly what we want here.
# COMMON MISTAKE: range(start, 1, -1) - this stops at 2 and drops the 1.


# --- Try them ---------------------------------------------------------------
if __name__ == "__main__":
    print(check_number(7), check_number(-5), check_number(0))
    print(sum_evens(10))
    print(countdown(5))
