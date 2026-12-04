"""Module 02 mini-project: Number Guessing Game.

The original course README promised this game - here it is. The computer
picks a secret number between 1 and 50; the player keeps guessing until
they find it, getting "higher"/"lower" hints each turn.

YOUR JOB: fill in the TODOs in `new_guess_feedback` and `play_round`.
Run it with:  python mini_project.py
The completed version is in solutions/mini_project_solution.py and is
checked by tests/test_mini_project.py.

This project is written with a *simulated player* instead of input(), so it
runs on its own. After finishing, try swapping in real input() - the
structure of the loop stays exactly the same.
"""
import random

LOW, HIGH = 1, 50


def new_guess_feedback(secret: int, guess: int) -> str:
    """Return "correct", "higher", or "lower" for one guess.

    "higher"  means the secret is HIGHER than the guess - guess bigger.
    "lower"   means the secret is LOWER than the guess - guess smaller.
    """
    # TODO: your answer (3 comparisons)
    return None  # type: ignore[return-value]


def play_round(secret: int, guesses: list[int]) -> int:
    """Play one game using the given sequence of guesses.

    Loop over `guesses` in order. For each one, call new_guess_feedback.
    Count and return how many guesses were needed. Stop as soon as the
    secret is found - later guesses must be ignored.
    """
    # TODO: your answer
    # Hints:
    #   for i, guess in enumerate(guesses, start=1):  gives you the turn number
    #   `break` leaves a loop early
    return 0


if __name__ == "__main__":
    secret = random.randint(LOW, HIGH)
    print(f"Secret chosen between {LOW} and {HIGH}.")
    simulated_player = [25, 37, 43, 40, 41, 41]
    turns = play_round(secret, simulated_player)
    print(f"Found the secret in {turns} guesses.")
