"""Worked solutions: CHALLENGE exercises. Read the WHY, not just the code."""


# --- Solution 7: guess_feedback ----------------------------------------------
def guess_feedback(secret: int, guess: int) -> str:
    """One turn of feedback for a guessing game."""
    if guess == secret:
        return "correct"
    distance = abs(guess - secret)     # abs() removes the minus sign
    if distance <= 5:
        closeness = "close"
    else:
        closeness = "cold"
    if guess < secret:
        direction = "go higher"
    else:
        direction = "go lower"
    return f"{closeness}: {direction}"


# WHY THIS WORKS:
# Two separate questions are answered separately: HOW FAR (close/cold) and
# WHICH WAY (higher/lower). Mixing them into one big if/elif tree creates
# 2 x 2 = 4 nearly identical branches; splitting them keeps each decision
# simple. This "decompose the decision" habit pays off in every project.
# COMMON MISTAKE: comparing guess < secret as strings - with numbers only,
# here it is fine, but remember input() gives strings and "9" > "10" is
# True for strings. Convert to int first.


# --- Solution 8: savings_days -------------------------------------------------
def savings_days(daily_saving: int, goal: int) -> int:
    """Days needed so that daily_saving x days >= goal."""
    total = 0
    days = 0
    while total < goal:
        total += daily_saving
        days += 1
    return days


# WHY THIS WORKS:
# The loop keeps going while the goal is not yet reached; each turn adds one
# day AND one saving, so the two counters stay in step. When the condition
# flips to False, `days` is exactly the number of turns taken.
# COMMON MISTAKE: returning `days` before the loop finishes, or updating
# `days` but not `total` (infinite loop - the condition never changes).


# --- Try them ---------------------------------------------------------------
if __name__ == "__main__":
    print(guess_feedback(42, 45))   # close: go lower
    print(guess_feedback(42, 10))   # cold: go higher
    print(savings_days(200, 1000))  # 5
