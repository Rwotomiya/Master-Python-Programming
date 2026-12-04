"""Solution for the Module 02 mini-project: Number Guessing Game.

Run:  python mini_project_solution.py
"""
import random

LOW, HIGH = 1, 50


def new_guess_feedback(secret: int, guess: int) -> str:
    """Return "correct", "higher", or "lower" for one guess."""
    if guess == secret:
        return "correct"
    if guess < secret:
        return "higher"     # the secret is higher - the player must go up
    return "lower"


def play_round(secret: int, guesses: list[int]) -> int:
    """Play one game; return how many guesses were needed."""
    for turn, guess in enumerate(guesses, start=1):
        feedback = new_guess_feedback(secret, guess)
        print(f"Guess {turn}: {guess} -> {feedback}")
        if feedback == "correct":
            return turn       # found it: stop here, later guesses ignored
    return 0                  # secret never found in the given guesses


if __name__ == "__main__":
    secret = random.randint(LOW, HIGH)
    print(f"Secret chosen between {LOW} and {HIGH}.")
    simulated_player = [25, 37, 43, 40, 41, 41]
    turns = play_round(secret, simulated_player)
    if turns == 0:
        print("The player never found the secret!")
    else:
        print(f"Found the secret in {turns} guesses.")

# WHY `return turn` INSIDE the loop works:
# A return statement ends the whole function immediately - it is `break`
# with a result attached. When you need to leave a loop AND hand back a
# value, returning from inside the loop is the Pythonic move.
#
# UPGRADE IDEA (real input version): replace the simulated list with
#   guess_text = input("Your guess: ")
#   if not guess_text.isdigit(): continue   # skip invalid input
#   guess = int(guess_text)
# The loop structure does not change at all - that is the benefit of keeping
# the game logic in functions.
