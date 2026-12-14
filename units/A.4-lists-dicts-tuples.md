# A.4 Lists, dictionaries and tuples

Status: done (2026-12-15)

## Concepts

- **List** — ordered, mutable: `items = ["a", "b"]`; `items.append("c")`; `items[0]` = `"a"`.
- **Dictionary** — key-value store, mutable: `user = {"name": "Asha", "plan": "pro"}`; `user["name"]`; `user["role"] = "admin"`.
- **Tuple** — ordered, immutable: `point = (1, 2)`; use when data shouldn't change.
- Loop over a dict with `.items()`: `for key, val in user.items(): print(key, val)`.

## Try it

Write `projects/prerequisites/messages.py`:
- Store 5 messages in a list of dicts, each with `"role"` (`"user"` or `"assistant"`) and `"content"` keys.
- Loop over the list and print each message as: `[role] content`.

## Result

Printed 6 messages (all with correct `[role] content` format) using a list of dicts.

## Summary
- A list of dicts is how LLM chat history is structured — this exact pattern appears in every unit from Module 2 onward.
- Quotes inside f-strings must differ from the outer quotes: `f"[{m['role']}]"` works; `f"[{m["role"]}]"` is a SyntaxError.
- Inner `for key, val in m.items()` with a `break` works but is roundabout — if you know the key, access it directly with `m['key']`.
