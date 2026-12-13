# AI Roadmap

## Goal

Become a backend engineer with strong AI engineering skills. Starting point: 5 years of software experience, Python not yet strong.

No specific target role or company type: the aim is to skill up across the whole plan.

## Plan order

1. **Prerequisites** (`curriculum/00-prerequisites.md`): Part A Python, Part B APIs, Part C Git, then the readiness check.
2. **100 Days of AI Engineering** (`curriculum/full-curriculum.md`), 86 units:
   - Module 1: LLM Fundamentals (Days 1-6)
   - Module 2: Building with LLM APIs (Days 7-17)
   - Module 3: Prompt Engineering (Days 18-24)
   - Module 4: RAG (Days 25-56)
   - Module 5: Agents (Days 57-83)
   - Module 6: Shipping to Production (Days 84-100)
3. **Add-ons**, in this order:
   - Add-on A: Level 9, AI System Design
   - Add-on B: Level 10, LLMOps
   - Add-on C: Level 11, Managed AI Platforms

`progress.md` is the source of truth for where we are and why the add-ons are in that order.

## Layout

| Path | Contents |
| --- | --- |
| `curriculum/` | The plan itself |
| `progress.md` | Checklist of every unit with status and completion date |
| `units/` | One notes file per unit, created when the unit starts |
| `projects/` | Code, starting with `rag-service/` |

## How we work

- One unit at a time, in order. No skipping ahead unless I ask.
- Before each unit: check `progress.md` and read the unit's notes file if it exists.
- Each unit: concepts explained with examples, then I do the "Try it" task, then we review my result together.
- On finishing a unit: update `progress.md`, write a short summary in `units/`, and commit as `Complete unit X.Y: <title>`.
- If I am stuck on Python or Git, we pause the curriculum, cover the missing basics, then return to the unit.
- API keys never go in files. Use environment variables and keep `.env` out of git.
