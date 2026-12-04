"""Worked solutions: MEDIUM exercises. Read the WHY, not just the code."""


# --- Solution 4: slugify ---------------------------------------------------------
def slugify(title: str) -> str:
    """Lowercase alphanumeric words joined by single hyphens."""
    words = []
    for word in title.lower().split():
        letters = [ch for ch in word if ch.isalnum()]
        if letters:
            words.append("".join(letters))
    return "-".join(words)


# WHY THIS WORKS:
# 1. lower() and split() break the title into lowercase words.
# 2. For each word, the comprehension keeps only alphanumeric characters -
#    isalnum() is True for letters and digits, False for "&", ",", "!".
# 3. Words that become empty (a lone "&") are skipped, so no double hyphens.
# 4. join() glues the survivors with single hyphens.
# Test yourself: why does "Mobile Money & Savings" NOT produce a double
# hyphen around the gap where "&" was? (Answer: "&" becomes an empty word
# and is dropped - "money" and "savings" become neighbours.)


# --- Solution 5: count_vowels -------------------------------------------------------
def count_vowels(text: str) -> int:
    """Count vowels, either case."""
    return sum(1 for ch in text.lower() if ch in "aeiou")


# WHY THIS WORKS:
# lower() first means we check only five characters instead of ten. The
# generator produces a 1 for every vowel; sum() adds them up.
# The loop version, if comprehensions still feel new:
#   count = 0
#   for ch in text.lower():
#       if ch in "aeiou":
#           count += 1
#   return count
# `ch in "aeiou"` is a fast membership check - a set frozenset("aeiou")
# would be even faster for huge texts, but for normal sizes any is fine.


# --- Solution 6: format_receipt_line ---------------------------------------------------
def format_receipt_line(name: str, qty: int, unit_price: int) -> str:
    """One aligned receipt line."""
    total = qty * unit_price
    return f"{name:<12}{f'x{qty}':>7}{total:>10,}"


# WHY THIS WORKS:
# The format mini-language inside {}: :<12 left-aligns in 12 columns, :>7
# right-aligns in 7, :>10, right-aligns with a thousands separator. Columns
# line up only if EVERY row uses the same widths - that discipline is what
# makes text receipts readable.
# NESTED f-STRING ALERT: f'x{qty}' builds the "x2" label, and it lives
# inside the outer f-string's braces. Nested quotes must differ from the
# outer ones (single inside double). If nesting feels dense, compute first:
#   label = f"x{qty}"
#   return f"{name:<12}{label:>7}{total:>10,}"


# --- Try them -------------------------------------------------------------------
if __name__ == "__main__":
    print(slugify("  Mobile Money &   Savings Guide "))
    print(count_vowels("Mangoes are sweet"))
    print(format_receipt_line("Tomatoes", 2, 2500))
    print(format_receipt_line("Posho (maize flour)", 1, 3800))
