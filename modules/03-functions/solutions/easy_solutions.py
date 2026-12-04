"""Worked solutions: EASY exercises. Read the WHY, not just the code."""


# --- Solution 1: repeat_greeting ---------------------------------------------
def repeat_greeting(name: str, times: int = 3) -> str:
    """Repeat a greeting, 'times' times."""
    return ("Hello " + name + " ") * (times - 1) + "Hello " + name


# WHY THIS WORKS:
# Multiplying a string repeats it: "ab" * 3 is "ababab". The fiddly part is
# the separator - a space AFTER each greeting would leave a trailing space.
# Building "all but the last, each with a space" then adding the last one
# avoids it.
# THE SIMPLER PYTHONIC WAY - " ".join():
#   return " ".join(["Hello " + name] * times)
# join() glues a list of strings with a separator and never leaves a stray
# trailing space. Reach for join() whenever the task says "separated by".
# COMMON MISTAKE: forgetting the default value `= 3`, so the test call
# repeat_greeting("Amina") fails with a TypeError about a missing argument.


# --- Solution 2: to_shillings -------------------------------------------------
def to_shillings(us_dollars: float, rate: float = 3800.0) -> float:
    """Convert dollars to shillings."""
    return us_dollars * rate


# WHY THIS WORKS:
# The rate is a parameter with a default, so both to_shillings(10.0) and
# to_shillings(5.0, 4000.0) work. Defaults belong on parameters that most
# callers will leave alone but some need to change - exactly like an
# exchange rate.


# --- Solution 3: is_even -------------------------------------------------------
def is_even(n: int) -> bool:
    """Return True if n is even."""
    return n % 2 == 0


# WHY THIS WORKS:
# n % 2 is 0 for even numbers, 1 for odd ones. Comparing to 0 already gives
# a bool, so no if is needed.
# COMMON MISTAKE (the non-Pythonic version):
#   if n % 2 == 0:
#       return True
#   else:
#       return False
# This works but says in five lines what the expression already says.
# The comparison IS the answer - return it directly.


# --- Try them ---------------------------------------------------------------
if __name__ == "__main__":
    print(repeat_greeting("Ocen", 2))
    print(repeat_greeting("Amina"))          # uses the default of 3
    print(to_shillings(10.0))
    print(is_even(4), is_even(7))
