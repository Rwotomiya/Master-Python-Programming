"""Module 01 mini-project: Market Receipt Calculator.

You are buying food at Nakasero market. The program totals a small basket,
applies a discount for loyal customers, and prints a neat receipt.

YOUR JOB: fill in the TODOs. Run it with:

    python mini_project.py

When you are done, compare with solutions/mini_project_solution.py.
The completed version is checked by tests/test_mini_project.py.
"""

# Prices in shillings; quantities in units (kg, bunches, ...).
item1_name = "Tomatoes"
item1_price = 2500
item1_qty = 2

item2_name = "Posho (maize flour)"
item2_price = 3800
item2_qty = 1

item3_name = "Onions"
item3_price = 1500
item3_qty = 3

# TODO 1 (easy): compute the cost of each item (price times quantity).
item1_cost = None
item2_cost = None
item3_cost = None

# TODO 2 (easy): compute the total of the three costs.
total = None

# TODO 3 (medium): a loyal customer gets 10% off the total.
# Save the discount amount in `discount` and the final price in `final_total`.
loyal_customer = True
discount = None
final_total = None

# TODO 4 (medium): print a receipt using f-strings, in roughly this shape:
#
#   ===== RECEIPT =====
#   Tomatoes x2             5000
#   Posho (maize flour) x1  3800
#   Onions x3               4500
#   Total:                  13300
#   Discount:               -1330
#   To pay:                 11970
#   ===================
#
# Hints: print("===== RECEIPT =====") for the border lines, and one f-string
# per item, like print(f"{item1_name} x{item1_qty}   {item1_cost}").
# Exact spacing does not matter yet - Module 05 teaches tidy columns.

# (Write your printing code here.)

# TODO 5 (challenge): work out how many 5000-shilling notes a customer needs
# to cover `final_total` (round UP - they must pay at least the amount), and
# how much change they get back.
# Hint: rounding up whole numbers without importing anything:
#   (final_total + 4999) // 5000
# Why does that work? Think about what adding 4999 does to the floor division.
notes_needed = None
change = None
