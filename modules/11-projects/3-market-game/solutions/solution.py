"""Project 3 solution - Market Days (text-based game).

WHY THIS WORKS / COMMON MISTAKE comments explain the key decisions.

Play:  python solutions/solution.py
"""

from __future__ import annotations

import random

BASE_PRICES = {"matooke": 8000, "posho": 3800, "rice": 5200}
START_CASH = 50000


def get_prices(day: int, seed: int = 0) -> dict[str, int]:
    # WHY THIS WORKS: seeding with (seed + day) makes each day a fresh but
    # reproducible market - the same day always has the same prices, so
    # tests can pin them and two players see the same market.
    # COMMON MISTAKE: random.uniform(0.7, 1.3) * base then round(x, -2):
    # the -2 rounds to hundreds (1234 -> 1200). Forgetting it gives prices
    # like 4137 UGX, which no market stall has ever charged.
    random.seed(seed + day)
    return {
        good: int(round(base * random.uniform(0.7, 1.3), -2))
        for good, base in BASE_PRICES.items()
    }


def buy(state: dict, good: str, quantity: int, price: int) -> dict:
    # WHY THIS WORKS: validation order matters - unknown good (KeyError),
    # bad quantity, then affordability. Each failure names its reason.
    # The new state is built with a dict copy so the old state survives.
    # COMMON MISTAKE: state["cash"] -= cost mutates the shared state; with
    # a UI that redraws from state, the player can end up both debited and
    # not debited depending on call order.
    if good not in BASE_PRICES:
        raise KeyError(f"unknown good: {good}")
    if quantity <= 0:
        raise ValueError("quantity must be positive")
    cost = quantity * price
    if cost > state["cash"]:
        raise ValueError("not enough cash")
    return {
        "cash": state["cash"] - cost,
        "stock": dict(state["stock"], **{good: state["stock"][good] + quantity}),
    }


def sell(state: dict, good: str, quantity: int, price: int) -> dict:
    # WHY THIS WORKS: the mirror of buy - check stock, not cash. Selling
    # everything at once (quantity = stock) is legal and common.
    if good not in BASE_PRICES:
        raise KeyError(f"unknown good: {good}")
    if quantity <= 0:
        raise ValueError("quantity must be positive")
    if quantity > state["stock"][good]:
        raise ValueError("not enough stock")
    return {
        "cash": state["cash"] + quantity * price,
        "stock": dict(state["stock"], **{good: state["stock"][good] - quantity}),
    }


def wealth(state: dict, prices: dict[str, int]) -> int:
    # WHY THIS WORKS: wealth is cash + inventory value. Tracking wealth
    # instead of just cash is what stops players from "winning" by
    # dumping everything at any price.
    stock_value = sum(state["stock"][good] * prices[good] for good in state["stock"])
    return state["cash"] + stock_value


# ---------------------------------------------------------------------------
# The game loop
# ---------------------------------------------------------------------------
def main() -> None:
    state = {"cash": START_CASH, "stock": {g: 0 for g in BASE_PRICES}}
    print("Welcome to Market Days! Buy low, sell high, 7 days.")

    for day in range(1, 8):
        prices = get_prices(day)
        print(f"\n--- Day {day} --- cash: {state['cash']:,.0f} UGX")
        for good, price in prices.items():
            held = state["stock"][good]
            print(f"  {good}: {price:,.0f} UGX  (you hold {held})")

        action = input("buy / sell / skip? ").strip().lower()
        if action in ("buy", "sell"):
            good = input("which good? ").strip().lower()
            try:
                quantity = int(input("quantity? "))
            except ValueError:
                print("  that is not a number - day skipped")
                continue
            try:
                if action == "buy":
                    state = buy(state, good, quantity, prices[good])
                else:
                    state = sell(state, good, quantity, prices[good])
            except (KeyError, ValueError) as err:
                print(f"  {err} - nothing happened")
        elif action == "skip":
            continue
        else:
            print("  unknown action - day skipped")

    prices = get_prices(8)  # final day: everything valued at market price
    print(f"\nWeek over! Final wealth: {wealth(state, prices):,.0f} UGX")
    if wealth(state, prices) > START_CASH:
        print("Profit! The market gods smile on you.")
    else:
        print("A loss. Even Wanjiru has bad weeks - try again!")


if __name__ == "__main__":
    main()
