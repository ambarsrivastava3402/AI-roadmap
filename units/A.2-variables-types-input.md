# A.2 Variables, types and input

Status: done (2026-12-15)

## Concepts

- No type declarations: a name is bound to a value with `=`, and the value carries the type. `type(x)` shows it.
- Basic types: `int`, `float`, `str`, `bool` (`True` / `False`, capitalised), and `None` (Python's `null`).
- `input()` always returns a `str`. Convert with `int()` or `float()` before doing arithmetic.
- f-strings put values inside text: `f"Tokens used: {count}"`.
- `len(text)` counts characters; `text.split()` splits on whitespace into a list of words.

## Try it

Write `projects/prerequisites/word_count.py`: ask for a sentence, then print its word count and character count.

## Result

`projects/prerequisites/word_count.py` reads a sentence with `input()` and prints both counts with f-strings. Checked with three inputs:

| Input | Words | Characters |
| --- | --- | --- |
| `the quick brown fox` | 4 | 19 |
| `  two   spaces  ` | 2 | 16 |
| (empty) | 0 | 0 |

## Summary

- `input()` returns a `str`; `int()` on non-numeric text raises `ValueError` (seen while practising).
- `len()` works on both strings (characters) and lists (items), so `len(text.split())` is the word count.
- `split()` with no argument ignores repeated and leading/trailing spaces, but `len(text)` counts every space.
- In a format spec, `:.2f` is two decimals; a space after the colon (`: .2f`) is a sign flag and adds a leading blank.
- Naming style: variables are `snake_case` and named for what they hold (`sentence`, not `Istring`).
