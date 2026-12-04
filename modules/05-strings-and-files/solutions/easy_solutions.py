"""Worked solutions: EASY exercises. Read the WHY, not just the code."""


# --- Solution 1: clean_name ----------------------------------------------------
def clean_name(name: str) -> str:
    """Trim whitespace and use Title Case."""
    return name.strip().title()


# WHY THIS WORKS:
# Methods chain left to right: first strip the whitespace off the original,
# then title-case the result. `.title()` capitalises the first letter of
# EVERY word, which is usually what a report card wants.
# COMMON MISTAKE: title-casing first and stripping second. It happens to
# work here, but reading order should follow the story: clean, then format.


# --- Solution 2: is_phone_number --------------------------------------------------
def is_phone_number(text: str) -> bool:
    """Ugandan-style check: 10 digits starting 07 or 03."""
    return len(text) == 10 and text[:2] in ("07", "03") and text.isdigit()


# WHY THIS WORKS:
# Three conditions joined by `and` - all must hold. Python evaluates them
# left to right and stops at the first False (short-circuiting), so a short
# wrong string never reaches isdigit().
# WHY NOT text[0] == "0" and text[1] in ("7", "3")? Same result, but slicing
# text[:2] states the rule the way a human would say it: "starts with 07 or
# 03". Write conditions the way you would explain them aloud.


# --- Solution 3: initials_v2 --------------------------------------------------------
def initials_v2(full_name: str) -> str:
    """Initials with dots: 'D.V.R.'."""
    parts = full_name.split()
    return ".".join(part[0].upper() for part in parts) + "."


# WHY THIS WORKS:
# The generator expression feeds one initial at a time to join(), which
# glues them with dots. Appending "." at the end adds the trailing dot the
# example requires.
# ALTERNATIVE without join:
#   result = ""
#   for part in full_name.split():
#       result += part[0].upper() + "."
#   return result
# Both are correct; join() is preferred because repeated += on strings
# builds a brand-new string every time, which gets slow for large text.


# --- Try them -------------------------------------------------------------------
if __name__ == "__main__":
    print(clean_name("  amina okello "))
    print(is_phone_number("0771234567"), is_phone_number("07123"))
    print(initials_v2("Daudi Vincent Rwotomiya"))
