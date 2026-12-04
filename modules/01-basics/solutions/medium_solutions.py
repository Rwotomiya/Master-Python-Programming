"""Worked solutions: MEDIUM exercises. Read the WHY, not just the code."""
from math import pi


# --- Solution 4: circle_area -----------------------------------------------
def circle_area(radius: float) -> float:
    """Return the area of a circle: pi * r^2."""
    return pi * radius ** 2


# WHY THIS WORKS:
# ** binds tighter than *, so pi * radius ** 2 is pi * (r^2), which matches
# the formula. If you wrote (pi * radius) ** 2 you would square pi too.
# COMMON MISTAKE: typing 3.14159 by hand and misreading a digit. Importing pi
# from the math module is safer. The test compares against 3.14159 with a
# tolerance, so either choice passes here - but professionals import it.


# --- Solution 5: celsius_to_fahrenheit --------------------------------------
def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


# WHY THIS WORKS:
# Python reads left to right for * and /, then does +, so the formula needs
# no parentheses: (celsius * 9 / 5) + 32. Writing celsius * (9 / 5) + 32
# would also work because 9 / 5 is 1.8 - but keep formulas readable.


# --- Solution 6: seconds_to_minutes -----------------------------------------
def seconds_to_minutes(seconds: int) -> str:
    """Return a duration like '2 min 5 s'."""
    minutes = seconds // 60       # whole minutes
    remaining = seconds % 60      # seconds that do not fill a minute
    return f"{minutes} min {remaining} s"


# WHY THIS WORKS:
# // and % split an amount into "how many whole groups" and "what is left".
# 125 seconds = 2 whole minutes (120 s) plus 5 leftover seconds.
# COMMON MISTAKE: 125 / 60 gives 2.0833... and int(125 / 60) happens to give
# 2, but int() truncates toward zero - for negative inputs that rounds the
# wrong way. // is the honest tool for "whole groups".


# --- Try the solutions -----------------------------------------------------
if __name__ == "__main__":
    print(circle_area(2.0))             # 12.56636
    print(celsius_to_fahrenheit(30.0))  # 86.0
    print(seconds_to_minutes(125))      # 2 min 5 s
