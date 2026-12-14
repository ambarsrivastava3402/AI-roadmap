# A.3 Conditionals and loops

Status: done (2026-12-15)

## Concepts

- Blocks are defined by a colon and indentation (4 spaces), not braces.
- `if` / `elif` / `else`; conditions need no brackets. Logical operators are the words `and`, `or`, `not`.
- `for item in collection:` visits each item directly; there is no index variable unless you ask for one.
- `range(n)` gives 0 to n-1; `range(start, stop)` stops before `stop`.
- `while condition:` repeats until the condition is false; `break` leaves a loop, `continue` skips to the next pass.

## Try it

Write `projects/prerequisites/long_sentences.py`: loop over a list of 10 sentences and print only those longer than 50 characters.

## Result

Printed exactly 5 of 10 sentences (all those > 50 chars). Loop with `if len(s) > 50`.

## Summary
- `for item in list:` visits each item directly — no index needed.
- `if(condition)` works but `if condition:` is the Python style (no brackets, colon ends the line).
- Indentation must be consistent; mixing 2-space and 4-space in the same block is legal but confusing — pick 4.
- The `else: print("\n")` prints blank lines for short sentences; the exercise only asks to print the long ones, so the `else` branch isn't needed here.
