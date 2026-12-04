"""Worked solutions: MEDIUM exercises. Read the WHY, not just the code."""


# --- Solution 4: highest_score ------------------------------------------------
def highest_score(scores: list[int]) -> int:
    """Return the highest score without using max()."""
    best = scores[0]                 # start with the first value
    for score in scores[1:]:         # then compare every other one
        if score > best:
            best = score
    return best


# WHY THIS WORKS:
# `best` starts as the first score and is replaced whenever a bigger one
# appears. After the loop it is guaranteed to be the maximum.
# COMMON MISTAKE: starting with best = 0. It works for scores but breaks the
# moment the data can be negative (temperatures, debts). Starting from an
# actual element of the list is always safe.
# In real code you would just call max(scores) - the exercise builds the
# understanding that makes max() feel obvious.


# --- Solution 5: count_passes --------------------------------------------------
def count_passes(scores: list[int], pass_mark: int = 50) -> int:
    """Count the scores that reach the pass mark."""
    count = 0
    for score in scores:
        if score >= pass_mark:
            count += 1
    return count


# WHY THIS WORKS:
# The counter pattern again (Module 02): zero before the loop, add inside,
# return after. The pass mark is a parameter so the same function works for
# any grading system.
# The Pythonic one-liner once you know sum():
#   return sum(1 for score in scores if score >= pass_mark)
# (Module 04 introduces these "generator expressions" properly.)


# --- Solution 6: initials -------------------------------------------------------
def initials(full_name: str) -> str:
    """Return uppercase initials with no spaces."""
    parts = full_name.split()             # split() on any whitespace
    letters = []
    for part in parts:
        letters.append(part[0].upper())
    return "".join(letters)


# WHY THIS WORKS:
# split() cuts the name into words, part[0] takes the first character of
# each, upper() capitalises it (in case the name was typed lowercase), and
# join() glues the letters together.
# COMMON MISTAKE: full_name[0] instead of part[0] - that gives the first
# letter of the whole string only, missing "Vincent" and "Rwotomiya".
# COMMON MISTAKE: "".join(letters) written as " ".join(letters), producing
# "D V R" instead of "DVR". Read the example output carefully: no spaces.


# --- Try them ---------------------------------------------------------------
if __name__ == "__main__":
    print(highest_score([87, 42, 91]))
    print(count_passes([87, 42, 64, 38]))
    print(initials("Daudi Vincent Rwotomiya"))
