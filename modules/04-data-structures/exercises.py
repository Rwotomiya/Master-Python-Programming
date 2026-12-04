"""Module 04 exercises: lists, tuples, sets, dicts, comprehensions.

Fill in the TODOs, then check with:  pytest modules/04-data-structures
"""
# ===========================================================================
# EASY
# ===========================================================================


def total_basket(prices: list[int]) -> int:
    """Return the sum of all prices. (One line with a built-in.)"""
    # TODO: your answer
    return None  # type: ignore[return-value]


def last_item(items: list[str]) -> str:
    """Return the LAST item of the list (negative indexing!)."""
    # TODO: your answer
    return None  # type: ignore[return-value]


def unique_words(words: list[str]) -> int:
    """Return how many DISTINCT words there are (duplicates count once)."""
    # TODO: your answer (a set does this in one line)
    return None  # type: ignore[return-value]


# ===========================================================================
# MEDIUM
# ===========================================================================


def phone_book(numbers: dict[str, str], name: str) -> str:
    """Return the number for 'name', or "not found" if absent.

    Example: phone_book({"Amina": "0771234567"}, "Ocen") -> "not found"
    """
    # TODO: your answer (use .get() - no if statement needed)
    return None  # type: ignore[return-value]


def word_lengths(sentence: str) -> dict[str, int]:
    """Return a dict mapping each word in the sentence to its length.

    Example: word_lengths("buy fresh mango")
             -> {"buy": 3, "fresh": 5, "mango": 5}
    """
    # TODO: your answer (split() + a dict comprehension)
    return None  # type: ignore[return-value]


def cheapest_stall(stalls: list[dict]) -> dict:
    """Return the stall dict with the lowest "price" key.

    Each stall looks like {"name": "Amina", "item": "mangoes", "price": 600}.
    """
    # TODO: your answer (sorted(..., key=...) or a manual loop)
    return None  # type: ignore[return-value]


# ===========================================================================
# CHALLENGE
# ===========================================================================


def count_transactions(kinds: list[str]) -> dict[str, int]:
    """Count how often each transaction kind occurs, in order.

    Example: count_transactions(["send", "withdraw", "send", "deposit"])
             -> {"send": 2, "withdraw": 1, "deposit": 1}
    Keep the first-appearance order (dicts preserve insertion order).
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def running_balance(transactions: list[tuple[str, int]]) -> list[int]:
    """Return the balance after each transaction, starting from 0.

    Each transaction is a (kind, amount) tuple: "deposit" adds, "withdraw"
    subtracts. Keep every intermediate balance, in order.
    Example: running_balance([("deposit", 1000), ("withdraw", 400),
                              ("deposit", 200)])
             -> [1000, 600, 800]
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def prices_by_affordability(items: dict[str, int], budget: int) -> list[str]:
    """Return the names of items costing budget or less, cheapest first.

    Example: prices_by_affordability({"mango": 600, "rice": 7000,
                                      "beans": 4500}, 5000)
             -> ["mango", "beans"]
    """
    # TODO: your answer (filter, then sort - a comprehension helps)
    return None  # type: ignore[return-value]
