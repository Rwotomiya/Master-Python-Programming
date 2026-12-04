# Module 09 - The Standard Library

## Who is this for?

You can organise code across modules (Module 08). Python ships with
"hundreds of batteries included" - this module tours the ones you will use
weekly, using the original course's practice tasks (password generator,
directory listing) among the exercises.

## Prerequisites

- Modules 01-08.

## Learning objectives

1. Reach for `datetime` instead of hand-rolling dates.
2. Use `random` for games and simulation - and know when NOT to use it
   (security: use `secrets`).
3. Read directories with `pathlib` and data files with `json`.
4. Know the "big four" data helpers: `collections.Counter`,
   `defaultdict`, `itertools`, `statistics`.
5. Find documentation yourself: `help()`, `dir()`, and the official docs.

## Key concepts in plain language

**`datetime`** - dates and times as objects you can subtract, format, and
compare. `date.today()`, `datetime.now()`, `timedelta(days=3)`.

**`random`** - pseudo-random numbers. Fine for games, dice, sampling.
**Never** for passwords or tokens - that is `secrets`.

**`json`** - the universal data format of the web. `json.dumps(obj)` turns
a dict/list into text; `json.loads(text)` turns it back. JSON supports
dict, list, str, int, float, bool, None - nothing else (no tuples, no dates).

**`pathlib.Path`** - `Path(".").glob("*.csv")` lists files; `p.read_text()`
reads one; `p.exists()` checks it. Module 05 introduced it; here it goes
further with `iterdir()`, `mkdir()`, `stat()`.

**`collections.Counter`** - a dict that counts. `Counter(words).most_common(3)`
- the Module 04 tally pattern, already written for you.

**`statistics`** - `mean`, `median`, `stdev` without any third-party install.

## How to use this module

1. Read and run `lesson.py`.
2. Do the TODOs in `exercises.py`, check `solutions/`.
3. Run `pytest modules/09-standard-library`.

## Glossary

- **Batteries included**: Python's philosophy that everyday tools ship with
  the language - no installs needed.
- **Timestamp**: one moment in time, often stored as seconds or an ISO
  string like "2025-01-15T09:30:00".
- **ISO 8601**: the international date format `YYYY-MM-DD` - sorts
  correctly as text, unlike "15/01/2025".
- **Deterministic randomness**: random numbers that follow a seed - same
  seed, same sequence. `random.seed(42)` makes tests reproducible.

## Common mistakes

1. Storing dates as strings and comparing them as strings ("15/1/2025" vs
   "2/3/2025"). Convert with `datetime.strptime(text, "%d/%m/%Y")`.
2. `random` for anything security-related. Use `secrets.token_hex(16)`.
3. `datetime.now()` vs `datetime.utcnow()` confusion - for 3.12+, prefer
   `datetime.now(timezone.utc)` for UTC.
4. JSON round-trips silently changing data: tuples become lists, dict keys
   must be strings, `NaN` sneaks in for missing floats.
5. Reinventing `Counter`, `defaultdict`, or `groupby` by hand - you did it
   once in Module 04 for understanding; now use the built-ins.
