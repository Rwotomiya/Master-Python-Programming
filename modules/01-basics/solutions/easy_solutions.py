"""Worked solutions: EASY exercises. Read the WHY, not just the code."""


# --- Solution 1: greet -----------------------------------------------------
def greet(name: str) -> str:
    """Return 'Hello, [name]! Welcome to Python.'"""
    return f"Hello, {name}! Welcome to Python."


# WHY THIS WORKS:
# An f-string drops the variable's value straight into the text. No str()
# conversion needed, no + stitching, no awkward spaces like with print commas.
# COMMON MISTAKE: "Hello, " + name + "! Welcome..." also works, but the
# f-string scales better once you insert several values.


# --- Solution 2: introduce -------------------------------------------------
def introduce(name: str, age: int, town: str) -> str:
    """Return '[name] is [age] years old and lives in [town].'"""
    return f"{name} is {age} years old and lives in {town}."


# WHY THIS WORKS:
# f-strings accept any expression inside the braces, but plain variables keep
# the sentence readable. Notice the full stop at the end - read the expected
# output character by character before you code. Hidden requirements like
# punctuation are the #1 cause of failing tests.


# --- Solution 3: divide_fairly ---------------------------------------------
def divide_fairly(total: int, people: int) -> tuple[int, int]:
    """Split 'total' evenly, returning (amount_each, leftover)."""
    each = total // people      # floor division: round down to whole shillings
    leftover = total % people   # modulo: what remains after even splitting
    return (each, leftover)


# WHY THIS WORKS:
# 2500 // 3 = 833 (three people get 833 each = 2499) and 2500 % 3 = 1, the
# one shilling that cannot be split. // and % are two halves of one division.
# COMMON MISTAKE: using / here. 2500 / 3 is 833.333... a float, and the test
# wants whole numbers. Use / when a fraction makes sense, // when it does not.


# --- Try the solutions -----------------------------------------------------
if __name__ == "__main__":
    print(greet("Ocen"))
    print(introduce("Amina", 19, "Kampala"))
    print(divide_fairly(2500, 3))
