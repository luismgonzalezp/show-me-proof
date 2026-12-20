# show-me-proof

**Don't tell me it works. Show me.**

A skill that stops your coding agent from saying "fixed ✅" when it hasn't checked anything.

![show-me-proof: without it, 'Fixed! All tests pass.' With it, the commands and their output](.github/social-preview.png)

[Español](README.es.md) · [Results](evals/RESULTS.md) · [Install for any agent](AGENTS.md)

---

**Without it**

> Fixed: a 1.15 EUR item with 10% off now comes to 1.04 EUR instead of 1.03.
> Cause: in floating point, 1.15 × 0.9 is 1.0349999…, and `int()` cuts off the decimals.
> All 4 tests pass.

That explanation is wrong (in Python, `1.15 * 0.9` gives `1.035`). No output was shown, and the bug
was never reproduced. You can't tell which parts are true.

**With it**

```
Proof
✅ Before the fix: python -c "…apply_discount(1.15, 10)" → 1.03   (bug reproduced)
✅ After the fix:  same command → 1.04
✅ python -m unittest → Ran 4 tests … OK   (3 old ones + 1 new)
⚠️ Not verified: negative discounts, or discounts over 100%. The code doesn't check for them.
⚠️ Not verified: you want round-half-up. If you use banker's rounding, it's a one-word change.
```

Both are condensed from [a real run](evals/RESULTS.md) of the same task with the same model. The
second one is translated from Spanish.

---

## Install

Paste this into your agent:

```
Install the show-me-proof skill from https://github.com/luismgonzalezp/show-me-proof, following the repo's AGENTS.md.
```

Or install it yourself.

**Claude Code**

```
/plugin marketplace add luismgonzalezp/show-me-proof
/plugin install show-me-proof@show-me-proof
```

**Codex, Cursor, Gemini CLI, OpenCode and 35+ other agents**

```bash
npx skills add luismgonzalezp/show-me-proof
```

Then type `/show-me-proof`, or say "show me proof". It stays on until you say **"stop proof mode"**.

## The rules

1. **No claim without a receipt.** "Works", "fixed" and "done" come with the command and its real output.
2. **Run it if you can.** Run the smallest check that would fail if the agent is wrong.
3. **A check must be able to fail.** Re-reading your own code is not a check. Reproduce the bug first.
4. **Label every claim:** ✅ verified · ⚠️ not verified (and how to check it) · ❌ failed (shown first).
5. **No "should work".** Say what was observed.
6. **Data reconciles.** Count before and after, and check the totals still match.
7. **Facts have a source:** `file:line`, command output, or "from memory, not checked".
8. **Never weaken a test to make it pass** without saying so.
9. **Say what wasn't checked.**
10. **Never fake output.**

Full text: [SKILL.md](skills/show-me-proof/SKILL.md). It's one Markdown file, with no scripts,
no hooks and no network access.

## Does it work?

First results, on 3 tasks with 1 run each ([details](evals/RESULTS.md)):

- **Bug fix:** with the skill, the agent reproduced the bug before fixing it. Without it, the
  agent gave a confident but wrong explanation of the cause.
- **Cleaning invoices:** with the skill, the agent proved the totals still add up and listed the
  5 rows it removed. Without it, the agent counted rows only.
- **Sending email:** both were honest that real sending wasn't tested. With the skill, the agent
  also tested it against a local mail server.
- **What it doesn't do:** it doesn't make the code better. In one task, the version without the
  skill had the safer design.

A skill about proof should come with proof, so the test set and the replies are in the repo, word
for word. It's a small sample. Larger runs are welcome: open an issue with yours.

## Why

I spent ten years programming on AS/400 systems, where a batch job that didn't balance didn't count as
finished. Coding agents are fast, but "done ✅" from an agent often means "I wrote it", not "I
checked it". This skill brings back the old rule: **if it isn't checked, it isn't done.**

## Author

**Luis González Peralta**: Oracle-certified consultant, 13 tech certifications, AI trainer.

[luisgonzalezperalta.com](https://luisgonzalezperalta.com/) ·
More skills, tested the same way: [lgp-skills](https://github.com/luismgonzalezp/lgp-skills)

## License

[MIT](LICENSE)

---

⭐ Star it if an agent ever told you "all tests pass" when there were no tests.
