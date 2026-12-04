# Module 04 - Data Structures

## Who is this for?

You can write functions (Module 03). Real programs juggle *many* values at
once - a market basket, a class of students, a month of mobile-money
transactions. This module teaches the four containers Python gives you and
when to reach for each.

## Prerequisites

- Modules 01-03.

## Learning objectives

1. Store ordered items in a **list**: index, slice, append, remove.
2. Store fixed groups in a **tuple** and explain why tuples exist.
3. Store unique items in a **set** and use it to remove duplicates.
4. Store key-value pairs in a **dictionary**: lookup, add, update, iterate.
5. Choose the right structure for a given problem.
6. Write list comprehensions and know when a plain loop is clearer.

## Key concepts in plain language

| Structure | Written like | Ordered? | Changeable? | Duplicates? | Use it for |
|---|---|---|---|---|---|
| list | `[1, 2, 3]` | yes | yes | yes | shopping lists, queues, any sequence |
| tuple | `(1, 2, 3)` | yes | **no** | yes | fixed pairs like (lat, lon), records |
| set | `{1, 2, 3}` | no | yes | **no** | uniqueness, fast membership checks |
| dict | `{"a": 1}` | insertion order | yes | keys: no | lookups by name: prices, phonebook |

**Indexing** starts at 0: `prices[0]` is the first price. Negative indexes
count from the end: `prices[-1]` is the last.

**Slicing** takes a range: `prices[1:4]` gives items 1, 2, 3 (stop excluded,
just like `range`). A full copy is `prices[:]`.

**Dictionary lookup**: `stock["mango"]` finds the value for that key. A
missing key raises `KeyError`; use `stock.get("apple", 0)` to supply a
default instead.

**Comprehension** - a loop compressed into one expression:
`[p * 1.1 for p in prices]` builds a new list. Read it as "for each p in
prices, produce p * 1.1". With a filter: `[p for p in prices if p > 1000]`.

## How to use this module

1. Read and run `lesson.py`.
2. Do the TODOs in `exercises.py`, check `solutions/`.
3. Run `pytest modules/04-data-structures`.
4. Build the mini-project: a market stock tracker.

## Glossary

- **Element / item / value**: one thing stored in a container.
- **Key**: the name you look a dictionary value up by.
- **Mutable / immutable**: changeable after creation (list, dict, set) vs
  frozen after creation (tuple, str, int). This explains several odd errors.
- **Alias**: two names pointing at the SAME list. Changing one "both" changes.
- **Nested structure**: containers inside containers, e.g. a list of dicts -
  the shape of almost all real-world data.

## Common mistakes

1. `prices[4]` on a 4-item list - indexes stop at len - 1 (0..3). `IndexError`.
2. Copying with `=` and then editing the "copy": `copy = prices` is an alias,
   not a copy. Use `copy = prices[:]` or `list(prices)`.
3. Tuples are immutable: `point[0] = 5` fails with `TypeError`. Use a list.
4. Looping over a dict and expecting sorted order - dicts keep *insertion*
   order, not sorted order. Sort explicitly when you need it.
5. Modifying a list while looping over it (revisited from Module 02 -
   build a new list instead).
