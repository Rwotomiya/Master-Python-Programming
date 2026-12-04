"""Module 03 mini-project: Class Grade Analyzer.

You are a teacher with a list of student scores. Build the functions a
report card needs, then combine them.

YOUR JOB: fill in the TODOs. Run with:  python mini_project.py
Compare with solutions/mini_project_solution.py; checked by
tests/test_mini_project.py.
"""

# Class scores for Term 2 Mathematics.
SCORES = [87, 42, 64, 91, 55, 38, 76, 68, 50, 95, 61, 47]


def class_average(scores: list[int]) -> float:
    """Return the mean score as a float."""
    # TODO: your answer
    return None  # type: ignore[return-value]


def letter_grade(score: int) -> str:
    """Return "A" (80+), "B" (70-79), "C" (60-69), "D" (50-59), "F" (<50)."""
    # TODO: your answer (you built this in Module 02 - reuse that logic)
    return None  # type: ignore[return-value]


def grade_distribution(scores: list[int]) -> dict[str, int]:
    """Count how many students earned each letter grade.

    Return a dict with keys "A", "B", "C", "D", "F" - include every key,
    even when its count is 0.
    Example shape: {"A": 3, "B": 1, "C": 2, "D": 2, "F": 4}
    """
    # TODO: your answer. Hint: start every count at 0, then loop the scores,
    # calling YOUR OWN letter_grade() for each one.
    return None  # type: ignore[return-value]


def pass_rate(scores: list[int], pass_mark: int = 50) -> float:
    """Return the fraction of passing scores as a value between 0 and 1."""
    # TODO: your answer
    return None  # type: ignore[return-value]


if __name__ == "__main__":
    average = class_average(SCORES)
    distribution = grade_distribution(SCORES)
    rate = pass_rate(SCORES)

    print(f"Class average: {average:.1f}")
    print(f"Pass rate: {rate:.0%}")
    print("Grade distribution:")
    for letter in ["A", "B", "C", "D", "F"]:
        print(f"  {letter}: {distribution[letter]}")
