"""Solution for the Module 03 mini-project: Class Grade Analyzer.

Run:  python mini_project_solution.py
"""

SCORES = [87, 42, 64, 91, 55, 38, 76, 68, 50, 95, 61, 47]


def class_average(scores: list[int]) -> float:
    """Return the mean score."""
    return sum(scores) / len(scores)


def letter_grade(score: int) -> str:
    """Return the letter grade for one score."""
    if score >= 80:
        return "A"
    if score >= 70:
        return "B"
    if score >= 60:
        return "C"
    if score >= 50:
        return "D"
    return "F"


def grade_distribution(scores: list[int]) -> dict[str, int]:
    """Count students per letter grade, including zero counts."""
    distribution = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    for score in scores:
        distribution[letter_grade(score)] += 1
    return distribution


def pass_rate(scores: list[int], pass_mark: int = 50) -> float:
    """Return the fraction of scores at or above the pass mark."""
    passing = sum(1 for score in scores if score >= pass_mark)
    return passing / len(scores)


if __name__ == "__main__":
    average = class_average(SCORES)
    distribution = grade_distribution(SCORES)
    rate = pass_rate(SCORES)

    print(f"Class average: {average:.1f}")
    print(f"Pass rate: {rate:.0%}")
    print("Grade distribution:")
    for letter in ["A", "B", "C", "D", "F"]:
        print(f"  {letter}: {distribution[letter]}")

# WHY THE SHAPE OF THIS SOLUTION MATTERS:
# grade_distribution() does not contain any grading rules of its own - it
# calls letter_grade(). When the school changes the grade boundaries, you
# fix ONE function and everything else updates. That is what composing small
# functions buys you.
#
# `sum(1 for score in scores if score >= pass_mark)` is a generator
# expression: it adds 1 for every passing score. Module 04 unpacks the idea;
# a plain loop with a counter is an equally correct answer here.
