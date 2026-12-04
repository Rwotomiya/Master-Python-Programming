"""Solution for the Module 01 mini-project: Market Receipt Calculator.

Each step below maps to a TODO in ../mini_project.py, with the reasoning.
Run it:  python mini_project_solution.py
"""

# Prices in shillings; quantities in units.
item1_name, item1_price, item1_qty = "Tomatoes", 2500, 2
item2_name, item2_price, item2_qty = "Posho (maize flour)", 3800, 1
item3_name, item3_price, item3_qty = "Onions", 1500, 3

# TODO 1: cost = price x quantity. Straightforward multiplication per item.
item1_cost = item1_price * item1_qty
item2_cost = item2_price * item2_qty
item3_cost = item3_price * item3_qty

# TODO 2: add the three costs.
total = item1_cost + item2_cost + item3_cost

# TODO 3: 10% of the total is total * 10 / 100, or shorter: total * 0.10.
# Why multiply by 0.10 and not write 10% in code? % is the modulo operator in
# Python, not percent - a very common beginner trap.
loyal_customer = True
if loyal_customer:
    discount = total * 0.10
else:
    discount = 0
final_total = total - discount

# TODO 4: the receipt. One f-string per line keeps it easy to adjust later.
print("===== RECEIPT =====")
print(f"{item1_name} x{item1_qty}        {item1_cost}")
print(f"{item2_name} x{item2_qty}  {item2_cost}")
print(f"{item3_name} x{item3_qty}        {item3_cost}")
print(f"Total:               {total}")
print(f"Discount:            -{discount:.0f}")
print(f"To pay:              {final_total:.0f}")
print("===================")

# TODO 5: rounding up with (x + 4999) // 5000.
# WHY IT WORKS: // rounds down. Adding 4999 pushes any total that is even
# one shilling over a multiple of 5000 into the next block of 5000, while a
# total that is an exact multiple (5000, 10000...) stays in its own block.
# Example: 11970 + 4999 = 16969, and 16969 // 5000 = 3 notes.
notes_needed = (final_total + 4999) // 5000
change = notes_needed * 5000 - final_total

print(f"Pay with {notes_needed} note(s) of 5000; change: {change:.0f}")
