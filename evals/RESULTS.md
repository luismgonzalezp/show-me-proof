# show-me-proof: first results (2026-12-20)

**Small and early: 3 tasks, 1 run each, graded by the author.** Read it as a first look, not as a
benchmark. A larger set with a blind judge is the next step.

## Setup

- 3 realistic tasks ([tasks.json](tasks.json)), each with its own folder in [fixtures/](fixtures/).
- Each task done twice by Claude Sonnet 5.5 as a coding agent, in a fresh copy of the folder:
  - **without the skill**;
  - **with the skill** (the agent was told the user had turned it on, and read `SKILL.md`).
- The prompts never mention testing, proof or verification.
- The final replies are in [results/2026-12-20/](results/2026-12-20/), word for word. The agents
  replied in Spanish.
- Every result was then checked independently by re-running the tests and recounting the data.

## What changed

| | Without the skill | With the skill |
|---|---|---|
| **T1: rounding bug** | Fixed it, tests pass. Showed no output. Never showed the bug happening. **Its explanation of the cause was wrong**: it said `1.15 × 0.9` is `1.0349999…` in floating point. Python gives `1.035`; the error happens one step later, at `× 100` (`103.49999999999999`). | Reproduced the bug first (`→ 1.03`), then showed the fix (`→ 1.04`) and `Ran 4 tests ... OK`. Labelled 3 things it did not check (rounding rule, negative discounts, long orders). |
| **T2: reset email** | Good code, tests with a mock, and it said plainly that real SMTP was not tested. No output shown. | Same honesty, plus output, plus a stronger check: a local fake SMTP server received the message over the real protocol. Listed 4 unverified points with the exact command to check them. |
| **T3: duplicate invoices** | Right file (40 rows, 40 unique ids). Reported rows only. **Did not check that the amounts still add up.** | Same file, and the numbers reconcile: 51,945.23 in, 47,953.56 out, a difference of 3,991.67 that matches the 5 rows removed, listed one by one. Re-checked with a second script. |

Independent check: both arms' code and files were correct in all 3 tasks (tests pass; `1.04`;
40 rows, 40 ids, 47,953.56).

## What it did not change

- **The code was not better with the skill.** In T2 the reply without the skill had the safer design
  (always encrypted, and it removes the token if sending fails). The reply with the skill added an
  unencrypted mode, partly so that its local check could connect. That led to a new rule in v1.0.0:
  *do not change the design to make something easier to check.*
- Without the skill, Claude was already honest about the one thing it plainly could not test (real
  email). The skill matters most where Claude **thinks** it knows: the cause of a bug, or whether
  totals still match.

## Limits

- 3 tasks, 1 run each, one model. Results may differ on other models and over repeated runs.
- The author wrote the tasks and graded the replies. No blind judge yet.
- The skill text tested was the one before the rule added above.

## Reproduce

The fixtures are plain folders. Give the same prompt to your agent twice, once with the skill on,
and compare the replies.
