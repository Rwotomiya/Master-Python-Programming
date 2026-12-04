# Project 2 - Mobile-Money Expense Tracker

Log what you spend, see totals per category, and apply the mobile-money
transaction fees you met in Module 02 - but this time as clean, tested
functions.

## What you will practise

- Dicts and aggregation (Module 04)
- The fee-tier rules, now written properly (Module 02)
- CSV files with `csv.DictWriter` / `DictReader` (Module 05/09)
- Choosing good exceptions (Modules 06, 10)

## The brief

1. `transaction_fee(amount)` - the fee tiers: 25 UGX up to 2,500; 60 up to
   10,000; 150 up to 100,000; 300 above that. Raise ValueError("amount
   must be positive") for zero or negative amounts.
2. `add_expense(expenses, item, category, amount)` - return a NEW list
   with {"item", "category", "amount"} appended. Also raise ValueError
   for non-positive amounts.
3. `total_spent(expenses)` - sum of all amounts (0 for empty).
4. `by_category(expenses)` - dict of category -> total, e.g.
   {"food": 9200, "transport": 4000}.
5. `biggest_expense(expenses)` - the expense dict with the largest amount,
   or None for an empty list.
6. `save_expenses(path, expenses)` / `load_expenses(path)` - CSV with a
   header row item,category,amount.

Optional: a `main()` loop that asks for expenses until the user types
"done", then prints the summary - see the solution.

## Run the tests

    cd modules/11-projects/2-expense-tracker
    python -m pytest tests -q

## Common mistakes

- Fee tiers as a pyramid of if/else with the bounds in the wrong order -
  test each boundary value (2500 is 25, 2501 is 60).
- Floating-point surprises when summing money: fine here at UGX scale,
  but read the solution's note about it.
- Forgetting the CSV header row on write, then failing on read.
