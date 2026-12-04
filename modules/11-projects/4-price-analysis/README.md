# Project 4 - Market Price Analysis

You have a CSV of daily prices from two markets. Turn it into answers:
which product varies most, where is it cheaper, and how did prices move
over the week? Only `csv`, `pathlib`, and `statistics` - the analysis
workflow of pandas, minus the install.

## What you will practise

- Reading CSV files with `csv.DictReader` (Module 05/09)
- Aggregation with dicts and `statistics` (Modules 04, 09)
- Structuring an analysis: load -> clean -> summarise -> report

## The data

Create a file like this (or use the sample the tests generate) as
`prices.csv` next to your code:

```csv
date,market,product,price
2025-01-06,nakasero,matooke,8000
2025-01-06,nakasero,posho,3800
2025-01-06,owino,matooke,7500
2025-01-06,owino,posho,4100
...
```

## The brief

1. `load_prices(path)` - read the CSV; return a list of dicts with
   `price` converted to float (it arrives as text). Raise FileNotFoundError
   naturally (don't catch it - a missing data file SHOULD stop the show).
2. `price_summary(rows, product)` - for one product across all rows:
   {"mean": ..., "median": ..., "min": ..., "max": ...} using statistics.
3. `by_market(rows, product)` - dict of market -> mean price for that
   product, so you can answer "where is matooke cheaper?"
4. `daily_change(rows, product, market)` - a list of day-to-day differences
   in price order: [day2-day1, day3-day2, ...]. Empty list if fewer than
   2 rows match.
5. `most_volatile(rows)` - the product with the largest max-min spread.

Optional: a `report(rows)` that prints everything nicely - see the solution.

## Run the tests

    cd modules/11-projects/4-price-analysis
    python -m pytest tests -q

## Common mistakes

- Sorting dates as strings like "6/1/2025" - use ISO dates (2025-01-06)
  in your data, which sort correctly as text.
- Averaging prices as strings: sum(["8000", "7500"]) is a TypeError.
- `min()`/`max()` on an empty list crashes - decide and document what
  happens with no matching rows.
