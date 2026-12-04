"""Worked solutions: MEDIUM exercises. Read the WHY, not just the code."""


# --- Solution 4: grade ------------------------------------------------------
def grade(score: int) -> str:
    """Return the letter grade for a score out of 100."""
    if score >= 80:
        return "A"
    if score >= 70:
        return "B"
    if score >= 60:
        return "C"
    if score >= 50:
        return "D"
    return "F"


# WHY THIS WORKS:
# Because Python checks top to bottom and stops at the first True, writing
# `score >= 70` second is safe: by the time it runs, we already know the
# score is below 80. So you never need `70 <= score < 80` here.
# COMMON MISTAKE: putting the checks in the wrong order. If `score >= 50`
# came first, a score of 90 would be graded "D" and the later branches
# would never run. Always order if/elif chains from most to least specific.


# --- Solution 5: fizzbuzz ----------------------------------------------------
def fizzbuzz(n: int) -> list[str]:
    """FizzBuzz for 1..n."""
    answers = []
    for i in range(1, n + 1):
        if i % 15 == 0:          # divisible by BOTH 3 and 5: check first!
            answers.append("FizzBuzz")
        elif i % 3 == 0:
            answers.append("Fizz")
        elif i % 5 == 0:
            answers.append("Buzz")
        else:
            answers.append(str(i))   # the list holds strings, so convert
    return answers


# WHY THIS WORKS:
# 15 is the smallest number divisible by both 3 and 5, so `i % 15 == 0`
# means "both". It must be checked BEFORE `i % 3`, otherwise every multiple
# of 15 would match "Fizz" first and "FizzBuzz" would never appear.
# COMMON MISTAKE: appending the int i instead of str(i). The list would mix
# types and the test comparing to ["1", "2", ...] would fail.


# --- Solution 6: first_multiple ----------------------------------------------
def first_multiple(start: int, target: int) -> int:
    """First multiple of target that is >= start."""
    candidate = start
    while candidate % target != 0:
        candidate += 1
    return candidate


# WHY THIS WORKS:
# A while loop fits because we cannot predict the number of steps: keep
# moving up one at a time until the remainder disappears. The condition
# `candidate % target != 0` reads naturally: "while candidate is NOT yet a
# multiple, keep going".
# COMMON MISTAKE: an off-by-one in the update. If you forget `candidate += 1`
# the loop runs forever - the classic while-loop bug.


# --- Try them ---------------------------------------------------------------
if __name__ == "__main__":
    print(grade(73), grade(90), grade(49))
    print(fizzbuzz(5))
    print(first_multiple(10, 7))
