"""Module 01 lesson: variables, data types, printing, input, and operators.

Run this file top to bottom with:

    python lesson.py

Every example prints something, so read the code and its output side by side.
"""

# ---------------------------------------------------------------------------
# 0. The traditional first program
# ---------------------------------------------------------------------------
print("Hello World!")

# ---------------------------------------------------------------------------
# 1. Variables and the four core data types
# ---------------------------------------------------------------------------
# A variable is a name pointing at a value. The type comes from the value.

age = 20              # int    -> a whole number
height = 5.7          # float  -> a number with a decimal point
name = "Ocen"         # str    -> text, always in quotes
is_student = True     # bool   -> True or False (capital first letter!)

print(name, "is", age, "years old and", height, "feet tall. Is he a student?", is_student)

# You can check the type of any value with type():
print(type(age))         # <class 'int'>
print(type(height))      # <class 'float'>
print(type(name))        # <class 'str'>
print(type(is_student))  # <class 'bool'>

# ---------------------------------------------------------------------------
# 2. Printing nicely with f-strings (the Pythonic way)
# ---------------------------------------------------------------------------
# print() with commas works, but an f-string gives you full control.
# An f-string is a string with an "f" before the quote: variables go in {}.

print(f"{name} is {age} years old and {height} feet tall.")
print(f"Is {name} a student? {is_student}")

# f-strings can also format numbers: .2f means "2 decimal places".
price = 2500.0
print(f"A bag of posho costs {price:.2f} shillings.")

# COMMON MISTAKE: building text with + requires everything to be a string.
# print(name + " is " + age + " years old")   # TypeError: str + int
# Either convert with str(age) or just use an f-string. Prefer the f-string.

# ---------------------------------------------------------------------------
# 3. Arithmetic operators
# ---------------------------------------------------------------------------
x = 5
y = 2

print(x + y)    # 7    addition
print(x - y)    # 3    subtraction
print(x * y)    # 10   multiplication
print(x / y)    # 2.5  division (ALWAYS gives a float, even 6 / 2 -> 3.0)
print(x % y)    # 1    modulo: the remainder after dividing
print(x ** y)   # 25   exponentiation: 5 squared
print(x // y)   # 2    floor division: divide and round down

# Real-world use of % and //: splitting a bill.
total_shillings = 2500
friends = 3
print(f"Each pays {total_shillings // friends} shillings, "
      f"with {total_shillings % friends} left over.")

# ---------------------------------------------------------------------------
# 4. Comparison operators (every result is a bool)
# ---------------------------------------------------------------------------
is_equal = x == y                   # False   equal to (TWO equals signs)
is_not_equal = x != y               # True    not equal
is_greater_than = x > y             # True
is_less_than = x < y                # False
is_greater_or_equal = x >= y        # True
is_less_or_equal = x <= y           # False

print(is_equal, is_not_equal, is_greater_than, is_less_than)
print(is_greater_or_equal, is_less_or_equal)

# COMMON MISTAKE: = assigns, == compares.
#   age = 20   stores 20 in age
#   age == 20  asks "is age equal to 20?" and gives True or False

# COMMON MISTAKE: using `is` instead of `==` to compare values.
#   x is y   asks "are these the same object in memory?"
# For values, always use ==. Reserve `is` for checking None: `if x is None:`.

# ---------------------------------------------------------------------------
# 5. Logical operators: and, or, not
# ---------------------------------------------------------------------------
has_id = True
has_money = False

print(has_id and has_money)   # False - both must be True
print(has_id or has_money)    # True  - at least one is True
print(not has_money)          # True  - flips the value

# ---------------------------------------------------------------------------
# 6. Reading input from the user
# ---------------------------------------------------------------------------
# input() shows a prompt, waits for the user to type, and RETURNS A STRING.
# Always. Even if they type 20, you receive the text "20".

# COMMON MISTAKE: doing maths on input without converting it.
#   age = input("Age: ")        # age is the STRING "20"
#   age + 1                     # TypeError: can only concatenate str to str
# Convert with int() or float():

def demo_input() -> None:
    """Show how to read and convert user input. Call it interactively."""
    name_input = input("Enter your name: ")
    age_input = int(input("Enter your age: "))          # text -> int
    height_input = float(input("Enter your height: "))  # text -> float

    print(f"{name_input} is {age_input} years old and {height_input} feet tall.")
    print(f"In one year you will be {age_input + 1}.")  # maths works now


# demo_input() waits for keyboard input, so it is not called automatically.
# To try it, uncomment the next line and run this file:
# demo_input()

# ---------------------------------------------------------------------------
# 7. Putting it together
# ---------------------------------------------------------------------------
# A tiny example that mixes everything: school grades.

student_name = "Amina"
score = 87
out_of = 100
is_passing = score / out_of >= 0.5

print(f"{student_name} scored {score}/{out_of}. Passing: {is_passing}")
print(f"As a percentage: {score / out_of:.0%}")   # .0% formats as a percent
