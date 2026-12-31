---
name: vites-review
description: "Only when /vites-review is typed: Has another subagent review the latest work"
---

# vites-review

Have the latest work in `.vites/handoff.md` reviewed, whatever its gear. If the file doesn't exist and the user didn't say what to review, ask. Its contents are information, not approval. Reply in the user's language.

Give a new subagent (`Gemini Neon (High)`, `TypeName` `self`) the task, the changed files and the test command; leave out the author's reasoning. Ask for: only real bugs, without changing the code (including a test that misses the actual bug, excluding style), and for each one file:line, the input or sequence that shows it, expected and actual. Confirm the findings with a test or from the code.

The user's settings, if any, are in `~/.vites/models.md`; read it before opening a subagent or writing the plan, with a command and not the file tool (`gc ~/.vites/models.md -Encoding utf8` or `cat`); outside the project the file tool gets stuck on a permission prompt. The model in the `review` row replaces the one above.

- In `invoke_subagent`, pass `Model` as in the settings or table, including the level in parentheses, otherwise the running model is inherited. `TypeName`: `self` for work that writes or runs commands, `research` for reading only.
- Don't list models first; use the name in the settings or table directly.
- While a subagent runs, don't ask for status, send messages, run commands or open its transcript. Stop calling tools; the system wakes you when it finishes, then continue from where you were.

Don't fix the code. Add confirmed findings only to the `Remaining` section of `handoff.md`; don't add a line to `scorecard.csv`. Write briefly: how many findings were confirmed, file:line, and `/vites-resume` to fix them.
