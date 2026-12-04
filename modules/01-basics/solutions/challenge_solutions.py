"""Worked solutions: CHALLENGE exercises. Read the WHY, not just the code."""


# --- Solution 7: simple_calculator ------------------------------------------
def simple_calculator(a: float, b: float, operation: str) -> float:
    """Apply 'operation' to a and b; return -1.0 for unknown operations."""
    if operation == "add":
        return a + b
    if operation == "subtract":
        return a - b
    if operation == "multiply":
        return a * b
    if operation == "divide":
        return a / b
    return -1.0


# WHY THIS WORKS:
# Each `if` returns immediately, so we never need `elif` - if the first
# branch matched, the function is already finished. The final `return -1.0`
# only runs when nothing matched.
# COMMON MISTAKE: forgetting the quotes around "add" and writing if
# operation == add - Python would look for a *variable* named add and raise
# a NameError. Text values need quotes.
# COMMON MISTAKE: using input() inside this function. Functions that take
# parameters should compute from their parameters. Keep input() at the edges
# of your program, then everything stays easy to test.
# Note: dividing by zero still crashes here (a / b with b == 0). Module 06
# shows how to handle that properly.


# --- Solution 8: swap_variables ---------------------------------------------
def swap_variables(a: str, b: str) -> tuple[str, str]:
    """Swap two values without a temporary variable."""
    a, b = b, a
    return (a, b)


# WHY THIS WORKS:
# The right side `b, a` is packed into a tuple FIRST, before any assignment
# happens. Then the left side unpacks it: a gets the old b, b gets the old a.
# Order of operations is what makes the trick safe.
# COMMON MISTAKE: writing a = b then b = a on two lines. After the first
# line, the original value of a is gone forever.
# The parentheses in `return (a, b)` are optional: `return a, b` also
# returns a tuple. We keep them for clarity.


# --- Try the solutions -----------------------------------------------------
if __name__ == "__main__":
    print(simple_calculator(10, 5, "add"))      # 15.0
    print(simple_calculator(10, 5, "divide"))   # 2.0
    print(simple_calculator(10, 5, "power"))    # -1.0
    print(swap_variables("mango", "banana"))    # ('banana', 'mango')
