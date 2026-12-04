"""Module 05 exercises: strings and text processing.

(File exercises live in the mini-project - here we master the strings.)
Fill in the TODOs, then check with:  pytest modules/05-strings-and-files
"""
# ===========================================================================
# EASY
# ===========================================================================


def clean_name(name: str) -> str:
    """Return the name with surrounding whitespace removed and in Title Case.

    Example: clean_name("  amina okello ") -> "Amina Okello"
    """
    # TODO: your answer (strip + title)
    return None  # type: ignore[return-value]


def is_phone_number(text: str) -> bool:
    """Return True if text is a valid Ugandan-style number: 10 digits
    starting with "07" or "078"-style prefix "07"/"03".

    Rules: exactly 10 characters, all digits, starts with "07" or "03".
    Example: is_phone_number("0771234567") -> True,
             is_phone_number("07123") -> False
    """
    # TODO: your answer (startswith + isdigit + len)
    return None  # type: ignore[return-value]


def initials_v2(full_name: str) -> str:
    """Return the initials with dots, like "D.V.R." (note trailing dot).

    Example: initials_v2("Daudi Vincent Rwotomiya") -> "D.V.R."
    Reuse your Module 03 thinking, but now with join().
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


# ===========================================================================
# MEDIUM
# ===========================================================================


def slugify(title: str) -> str:
    """Turn a title into a URL-friendly slug: lowercase, words joined by
    single hyphens.

    Example: slugify("  Mobile Money &   Savings Guide ") ->
             "mobile-money-savings-guide"
    Note: "&" and any other punctuation should become part of a word only if
    alphanumeric - drop everything that is not a letter or digit.
    """
    # TODO: your answer (split, filter with isalnum, join)
    return None  # type: ignore[return-value]


def count_vowels(text: str) -> int:
    """Count a, e, i, o, u (either case) in text.

    Example: count_vowels("Mangoes are sweet") -> 7
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def format_receipt_line(name: str, qty: int, unit_price: int) -> str:
    """Return one aligned receipt line exactly in this shape:

    "Tomatoes     x2     5,000"
    - name left-aligned in 12 characters
    - "x<qty>" right-aligned in 7 characters
    - total (qty * unit_price), with thousands separators, right-aligned in 10
    """
    # TODO: your answer (f-string with :<12, :>7, :>10,)
    return None  # type: ignore[return-value]


# ===========================================================================
# CHALLENGE
# ===========================================================================


def censor_words(text: str, banned: list[str]) -> str:
    """Replace every banned word (case-insensitive) with asterisks of the
    same length, keeping punctuation and spacing intact.

    Example: censor_words("This price is CRAZY!", ["crazy"]) ->
             "This price is *****!"
    """
    # TODO: your answer (split is NOT enough here - punctuation. Consider
    # looping over banned words and using str.replace on each lowercase
    # variant... but beware: replace cannot match case-insensitively in one
    # call. A clean approach: build the result word by word, stripping
    # punctuation for the comparison but keeping the original characters.)
    return None  # type: ignore[return-value]


def parse_prices(csv_text: str) -> dict[str, int]:
    """Parse CSV text of the form "item,price" per line (with a header row)
    into a dict of item -> price (price as int).

    Example input:
        "item,price\\nmango,600\\nposho,3800"
    Result: {"mango": 600, "posho": 3800}
    Ignore blank lines. (No csv module needed - split is fine.)
    """
    # TODO: your answer
    return None  # type: ignore[return-value]


def caesar_shift(text: str, shift: int) -> str:
    """Shift each letter forward through the alphabet by 'shift' positions,
    wrapping from z back to a. Leave everything else unchanged; keep case.

    Example: caesar_shift("mango", 1) -> "nbohp"
             caesar_shift("Zaza", 2) -> "Bcbc"
    """
    # TODO: your answer. Hints: ord() gives a character's code number,
    # chr() converts back; (code - base + shift) % 26 wraps around.
    return None  # type: ignore[return-value]
