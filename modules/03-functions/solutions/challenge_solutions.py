"""Worked solutions: CHALLENGE exercises. Read the WHY, not just the code."""


# --- Solution 7: mobile_money_fee ---------------------------------------------
def mobile_money_fee(amount: int) -> int:
    """Return the withdrawal fee for an amount, by tier."""
    if amount <= 2500:
        return 25
    if amount <= 10_000:
        return 60
    if amount <= 100_000:
        return 150
    return 300


# WHY THIS WORKS:
# An if/elif chain checked from the smallest tier upward. The top-to-bottom
# rule from Module 02 does the work: when `amount <= 10_000` is tested, we
# already know the amount is above 2,500, so no lower bound is needed.
# COMMON MISTAKE: testing the big tiers first. `amount <= 100_000` is True
# for 5,000 too, so every small withdrawal would be charged 150.
# STYLE NOTE: 10_000 is the same number as 10000 - underscores make big
# numbers readable and cost nothing at runtime.


# --- Solution 8: is_prime --------------------------------------------------------
def is_prime(n: int) -> bool:
    """Return True if n is a prime number."""
    if n < 2:
        return False
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False
    return True


# WHY THE SQUARE ROOT:
# Divisors come in pairs. If n = a * b and a is bigger than sqrt(n), then b
# must be smaller than sqrt(n) - so one of the pair is always below the
# square root. Checking up to sqrt(n) is therefore enough: for n = 10,000
# that is 100 candidates instead of 9,998. int(n ** 0.5) + 1 because range's
# stop value is excluded, and ** 0.5 is how you write a square root.
# WHY `return False` INSIDE the loop:
# One found divisor proves n is not prime - no reason to keep looking.
# The `return True` after the loop runs only if no divisor was ever found.
# COMMON MISTAKE: forgetting `if n < 2`. 0 and 1 are not prime, and without
# the guard, range(2, int(1 ** 0.5) + 1) is empty so 1 would wrongly pass.


# --- Solution 9: collatz_steps ----------------------------------------------------
def collatz_steps(n: int) -> int:
    """Count the Collatz steps needed for n to reach 1."""
    steps = 0
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps


# WHY THIS WORKS:
# A while loop, because nobody knows in advance how many steps a number
# needs (that is the famous unsolved Collatz conjecture!). Each turn applies
# the rule, then counts the turn.
# COMMON MISTAKE: testing `if n % 2 == 0` AFTER already halving n, or
# incrementing steps before applying the rule. Keep the order: decide,
# change n, then count.


# --- Try them -------------------------------------------------------------------
if __name__ == "__main__":
    print(mobile_money_fee(5000))    # 60
    print(is_prime(13), is_prime(15))
    print(collatz_steps(6))          # 8
