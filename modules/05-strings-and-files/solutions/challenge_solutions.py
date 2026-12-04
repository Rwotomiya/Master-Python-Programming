"""Worked solutions: CHALLENGE exercises. Read the WHY, not just the code."""


# --- Solution 7: censor_words -------------------------------------------------------
def censor_words(text: str, banned: list[str]) -> str:
    """Replace banned words (case-insensitive) with same-length asterisks."""
    banned_lower = {word.lower() for word in banned}
    censored = []
    for chunk in text.split(" "):         # split on single spaces on purpose
        # Find the alphanumeric core of the chunk, e.g. "CRAZY!" -> "CRAZY".
        start, end = 0, len(chunk)
        while start < end and not chunk[start].isalnum():
            start += 1
        while end > start and not chunk[end - 1].isalnum():
            end -= 1
        core = chunk[start:end]
        if core.lower() in banned_lower:
            censored.append(chunk[:start] + "*" * len(core) + chunk[end:])
        else:
            censored.append(chunk)
    return " ".join(censored)


# WHY THIS WORKS:
# Splitting on single spaces keeps the text's structure; each chunk is then
# examined for its alphanumeric core - the two while loops walk inward past
# punctuation like "!" so "CRAZY!" is recognised as the banned word "crazy"
# (case-insensitively, thanks to the lowered set). The output rebuilds the
# chunk with the same punctuation around same-length asterisks.
# WHY A SET FOR THE BANNED WORDS: `in` on a set is a constant-time check;
# on a list it scans every entry. Small input, small difference - good
# habit, big input.
# THE STRAIGHTFORWARD ALTERNATIVE (misses capitalised words):
#   for word in banned:
#       text = text.replace(word, "*" * len(word))
# Case-insensitive replace does not exist in one call, which is exactly why
# the word-by-word version is worth the extra lines.


# --- Solution 8: parse_prices ----------------------------------------------------------
def parse_prices(csv_text: str) -> dict[str, int]:
    """Parse 'item,price' lines (with a header) into a dict."""
    prices: dict[str, int] = {}
    for line in csv_text.splitlines():
        line = line.strip()
        if not line or line.startswith("item,"):
            continue                     # skip blanks and the header row
        name, price_text = line.split(",")
        prices[name] = int(price_text)
    return prices


# WHY THIS WORKS:
# splitlines() splits on newlines WITHOUT leaving "\n" on each line (unlike
# readlines()). The `continue` guard skips two kinds of junk lines: blanks
# and the header. int() converts the text price so maths becomes possible.
# COMMON MISTAKE: forgetting prices arrive as TEXT. "600" + 1 is a
# TypeError; int("600") + 1 is 601. Convert at the boundary, immediately.
# COMMON MISTAKE: line.split(",") on values that CONTAIN commas ("posho,
# 2 kg"). Real CSV needs the csv module (see the lesson) - this exercise
# keeps the format simple on purpose.


# --- Solution 9: caesar_shift ------------------------------------------------------------
def caesar_shift(text: str, shift: int) -> str:
    """Shift letters through the alphabet, wrapping z->a."""
    shifted = []
    for ch in text:
        if "a" <= ch <= "z":
            base = ord("a")
        elif "A" <= ch <= "Z":
            base = ord("A")
        else:
            shifted.append(ch)           # spaces, digits, punctuation: keep
            continue
        offset = (ord(ch) - base + shift) % 26
        shifted.append(chr(base + offset))
    return "".join(shifted)


# WHY THIS WORKS:
# ord("a") is 97, so ord(ch) - base turns a letter into its alphabet
# position 0..25 (a=0, m=12...). Adding the shift and taking % 26 wraps
# around: 25 + 1 = 26 % 26 = 0, so z shifts to a. chr() converts back.
# Using the right `base` per case keeps "Zaza" -> "Bcbc" instead of mixing
# cases into gibberish.
# WHY (x % 26) AND NOT if offset > 25: the modulo IS the wrap-around - it
# also makes NEGATIVE shifts work for free, which is how the round-trip
# test caesar_shift("nbohp", -1) == "mango" passes.
# WHY BUILD A LIST AND JOIN: appending to a list and joining once is much
# faster than building a string with += in a loop (each += copies the whole
# string so far). For short strings you will not notice; for big ones you
# will. Make the efficient version a habit.


# --- Try them -------------------------------------------------------------------
if __name__ == "__main__":
    print(censor_words("This price is CRAZY!", ["crazy"]))
    print(parse_prices("item,price\nmango,600\n"))
    print(caesar_shift("mango", 1), caesar_shift("nbohp", -1))
