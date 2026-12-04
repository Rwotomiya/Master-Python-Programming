"""Project 4 solution - Market Price Analysis.

WHY THIS WORKS / COMMON MISTAKE comments explain the key decisions.

This is the load -> clean -> summarise -> report shape that data tools
like pandas formalise. Build it once by hand and pandas will feel familiar.
"""

from __future__ import annotations

import csv
import statistics
from pathlib import Path


def load_prices(path: str | Path) -> list[dict]:
    # WHY THIS WORKS: DictReader uses the header row as keys, so the file
    # can gain columns later without breaking this code. We convert price
    # immediately - downstream code should never see a numeric string.
    # COMMON MISTAKE: wrapping everything in try/except FileNotFoundError
    # and returning [] - silently analysing nothing. A missing data file
    # is a real error; let it crash with a traceback that says where.
    with Path(path).open("r", encoding="utf-8", newline="") as f:
        return [
            {"date": row["date"],
             "market": row["market"],
             "product": row["product"],
             "price": float(row["price"])}
            for row in csv.DictReader(f)
        ]


def _prices_for(rows: list[dict], product: str) -> list[float]:
    # A tiny private helper shared by three functions below: the prices
    # of one product, in row (date) order.
    return [r["price"] for r in rows if r["product"] == product]


def price_summary(rows: list[dict], product: str) -> dict[str, float]:
    # WHY THIS WORKS: the empty case gets an explicit zero-filled summary
    # instead of a statistics.StatisticsError from mean([]) - "no data" is
    # a report, not a crash.
    # COMMON MISTAKE: calling statistics.mean on the raw rows - it needs
    # the numbers, not the dicts.
    prices = _prices_for(rows, product)
    if not prices:
        return {"mean": 0.0, "median": 0.0, "min": 0.0, "max": 0.0}
    return {
        "mean": statistics.mean(prices),
        "median": statistics.median(prices),
        "min": min(prices),
        "max": max(prices),
    }


def by_market(rows: list[dict], product: str) -> dict[str, float]:
    # WHY THIS WORKS: group first (dict of market -> price list), then
    # summarise each group. The same two-step pattern scales up to any
    # grouping question.
    groups: dict[str, list[float]] = {}
    for r in rows:
        if r["product"] == product:
            groups.setdefault(r["market"], []).append(r["price"])
    return {market: statistics.mean(prices) for market, prices in groups.items()}


def daily_change(rows: list[dict], product: str, market: str) -> list[float]:
    # WHY THIS WORKS: zip(prices, prices[1:]) walks each consecutive pair
    # - the idiomatic way to diff a series without index arithmetic.
    # COMMON MISTAKE: sorting by a non-ISO date string; "9/1" > "10/1" as
    # text. Keep ISO dates in the CSV and row order is already date order.
    prices = [
        r["price"] for r in rows
        if r["product"] == product and r["market"] == market
    ]
    return [b - a for a, b in zip(prices, prices[1:])]


def most_volatile(rows: list[dict]) -> str:
    # WHY THIS WORKS: spread (max - min) is the simplest volatility
    # measure. max(...) with a key function finds the winning product in
    # one pass; set() de-duplicates product names first.
    # COMMON MISTAKE: comparing mean prices instead of spread - "most
    # expensive" and "most volatile" are different questions.
    products = {r["product"] for r in rows}
    if not products:
        return ""
    return max(products, key=lambda p: max(_prices_for(rows, p)) - min(_prices_for(rows, p)))


# ---------------------------------------------------------------------------
# The report
# ---------------------------------------------------------------------------
def report(rows: list[dict]) -> None:
    products = sorted({r["product"] for r in rows})
    print(f"{len(rows)} price records, products: {', '.join(products)}\n")

    for product in products:
        s = price_summary(rows, product)
        print(f"{product}: mean {s['mean']:,.0f} | median {s['median']:,.0f} "
              f"| range {s['min']:,.0f} - {s['max']:,.0f}")
        markets = by_market(rows, product)
        cheapest = min(markets, key=markets.get)
        print(f"  by market: {markets} -> cheapest: {cheapest}")
        for market in sorted(markets):
            changes = daily_change(rows, product, market)
            if changes:
                print(f"  {market} day-to-day: {changes}")

    print(f"\nMost volatile product: {most_volatile(rows)}")


if __name__ == "__main__":
    # Demo with a small generated file so the example is runnable as-is.
    sample = Path("sample_prices.csv")
    sample.write_text(
        "date,market,product,price\n"
        "2025-01-06,nakasero,matooke,8000\n"
        "2025-01-06,nakasero,posho,3800\n"
        "2025-01-06,owino,matooke,7500\n"
        "2025-01-06,owino,posho,4100\n"
        "2025-01-07,nakasero,matooke,8400\n"
        "2025-01-07,nakasero,posho,3800\n"
        "2025-01-07,owino,matooke,7800\n"
        "2025-01-07,owino,posho,4000\n",
        encoding="utf-8",
    )
    report(load_prices(sample))
    sample.unlink()
