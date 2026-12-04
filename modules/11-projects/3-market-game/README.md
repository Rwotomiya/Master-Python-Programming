# Project 3 - Market Days (text-based game)

You are a trader at Nakasero market with 50,000 UGX. Each day, prices for
matooke, posho, and rice move randomly. Buy low, sell high, and finish the
week with more money than you started with.

## What you will practise

- Dicts for game state (Modules 04, 07)
- `random` with seeds for reproducible prices (Module 09)
- Raising the right exceptions when a move is illegal (Module 06)
- Separating game rules from input/output - the reason the functions are
  testable at all

## The brief

Game state is one dict: `{"cash": 50000, "stock": {"matooke": 0, "posho": 0, "rice": 0}}`.

1. `get_prices(day, seed=0)` - a dict of good -> price for that day.
   Seed a fresh `random` with `seed + day`, then for each good with base
   price matooke 8000, posho 3800, rice 5200: price = round(base *
   random.uniform(0.7, 1.3), -2) (nearest 100). Same seed + day must give
   the same prices - that is what makes the game testable and fair.
2. `buy(state, good, quantity, price)` - return a NEW state with cash
   reduced and stock increased. Raise ValueError("not enough cash") if
   cash < quantity * price, ValueError("quantity must be positive") for
   quantity <= 0, and KeyError for an unknown good.
3. `sell(state, good, quantity, price)` - the mirror image. Raise
   ValueError("not enough stock") when short.
4. `wealth(state, prices)` - cash + value of all stock at today's prices.

Then build `main()`: for days 1-7 show prices, ask what to buy/sell, and
print the final wealth. The solution's loop is one way - yours can differ;
the tests only check the four functions above.

## Run the tests

    cd modules/11-projects/3-market-game
    python -m pytest tests -q

## Common mistakes

- Calling random.seed() once at the top of the program - then every run is
  the same "random" game. Seed per call, with day mixed in.
- Mutating `state` in buy/sell instead of returning a new dict - undo and
  replay features become impossible.
- Selling stock you don't have because you checked cash but not stock.
