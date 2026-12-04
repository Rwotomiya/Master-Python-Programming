# Module 05 - Strings and Files

## Who is this for?

You can juggle lists and dicts (Module 04). Almost every real program's
input and output is *text*: names, prices, log lines, CSV files. This
module covers working with strings and reading/writing files safely.

## Prerequisites

- Modules 01-04.

## Learning objectives

1. Slice and index strings (they work like read-only lists).
2. Use the everyday string methods: `strip`, `lower`, `upper`, `split`,
   `join`, `replace`, `startswith`, `find`.
3. Format output with f-strings, including aligned columns with `:>10`.
4. Read and write text files using `with open(...)`.
5. Append to files and create CSV files.
6. Use `pathlib.Path` for file locations (the modern way).

## Key concepts in plain language

**Strings are immutable.** `"mango".upper()` does not change the original -
it hands back a NEW string. That is why `name.strip()` alone does nothing;
you must assign: `name = name.strip()`.

**Slicing works on strings too**: `"Kampala"[0:3]` is `"Kam"`, `"Kampala"[-3:]`
is `"ala"`.

**`with open(...)`** - opens a file and guarantees it is closed afterwards,
even if an error happens midway. Always use `with`; never a bare `open()`
without closing.

**File modes**: `"r"` read (default), `"w"` write (OVERWRITES the file!),
`"a"` append to the end, `"r"` with `encoding="utf-8"` for text safety.

**CSV** - comma-separated values, the universal spreadsheet format. The
`csv` module handles quoting so you do not have to.

**`pathlib.Path`** - an object representing a file location; it joins paths
with `/` and works the same on Windows, macOS, and Linux.

## How to use this module

1. Read and run `lesson.py` (it writes and reads real files in a `demo_files`
   folder next to the lesson).
2. Do the TODOs in `exercises.py`, check `solutions/`.
3. Run `pytest modules/05-strings-and-files`.
4. Build the mini-project: a mobile-money statement writer and reader.

## Glossary

- **Whitespace**: spaces, tabs, and newlines - the invisible characters that
  `strip()` removes from the ends of strings.
- **Encoding**: how characters become bytes. `utf-8` handles every language
  (Luo, Luganda, Swahili names included) and is the modern default.
- **Newline**: the `\n` character that ends a line. Windows files often use
  `\r\n`; Python's text mode sorts this out for you.
- **CSV**: "comma-separated values", one row per line, fields separated by commas.

## Common mistakes

1. `"abc".append("d")` - strings have no append. Build a list and `join` it,
   or use `+` (slow for big loops).
2. Forgetting that `str` methods return new strings: `text.strip()` with no
   assignment changes nothing.
3. Opening with `"w"` to "add" data - it wipes the file. Appending is `"a"`.
4. Hard-coding `"C:\\Users\\data.txt"` - paths differ per machine. Use
   `Path(__file__).parent` to anchor files next to your script.
5. Reading a file with the wrong encoding and getting `UnicodeDecodeError`
   - pass `encoding="utf-8"` explicitly.
