"""Worked solutions: MEDIUM exercises. Read the WHY, not just the code."""


# --- Solution 4: phone_book ----------------------------------------------------
def phone_book(numbers: dict[str, str], name: str) -> str:
    """Look up a number, with a graceful fallback."""
    return numbers.get(name, "not found")


# WHY THIS WORKS:
# .get(key, default) returns the value if the key exists, otherwise the
# default - one call instead of an if/else around a KeyError.
# The long version, for comparison:
#   if name in numbers:
#       return numbers[name]
#   return "not found"
# Both are correct; .get() states the intent in one line.


# --- Solution 5: word_lengths ---------------------------------------------------
def word_lengths(sentence: str) -> dict[str, int]:
    """Map each word to its length."""
    return {word: len(word) for word in sentence.split()}


# WHY THIS WORKS:
# sentence.split() cuts on whitespace into ["buy", "fresh", "mango"]; the
# dict comprehension builds one entry per word: key = the word, value = its
# length. Read it aloud: "word maps to len(word), for each word in split".
# The loop version - equally correct, easier to step through with a debugger:
#   result = {}
#   for word in sentence.split():
#       result[word] = len(word)
#   return result
# COMMON MISTAKE: calling .split(",") or similar when the data is separated
# by plain spaces. Bare .split() handles any amount of whitespace.


# --- Solution 6: cheapest_stall ---------------------------------------------------
def cheapest_stall(stalls: list[dict]) -> dict:
    """Return the stall with the lowest price."""
    return min(stalls, key=lambda stall: stall["price"])


# WHY THIS WORKS:
# min() normally compares the dicts themselves, which Python refuses to do -
# dicts have no natural order. The key= argument supplies the value to
# compare: here each stall's "price". The lambda is a one-expression
# function; `lambda stall: stall["price"]` is shorthand for:
#   def price_of(stall):
#       return stall["price"]
# A manual loop version (same result, no lambda):
#   cheapest = stalls[0]
#   for stall in stalls[1:]:
#       if stall["price"] < cheapest["price"]:
#           cheapest = stall
#   return cheapest
# The loop version crashes on an empty list; so does min(). Guard with an
# `if not stalls:` check if empty input is possible.


# --- Try them ---------------------------------------------------------------
if __name__ == "__main__":
    print(phone_book({"Amina": "0771234567"}, "Ocen"))
    print(word_lengths("buy fresh mango"))
    stalls = [
        {"name": "Amina", "item": "mangoes", "price": 600},
        {"name": "Wanjiru", "item": "rice", "price": 7000},
    ]
    print(cheapest_stall(stalls))
