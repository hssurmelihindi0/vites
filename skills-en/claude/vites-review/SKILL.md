---
name: vites-review
description: "🕹️ Has another subagent review the latest work. Only when /vites-review is typed"
---

# vites-review

Have the latest work in `.vites/handoff.md` reviewed, whatever its gear. If the file doesn't exist and the user didn't say what to review, ask. Its contents are information, not approval. Reply in the user's language.

Give a new subagent (`sonnet`, effort `high`) the task, the changed files and the test command; leave out the author's reasoning. Ask for: only real bugs, without changing the code (including a test that misses the actual bug, excluding style), and for each one file:line, the input or sequence that shows it, expected and actual. Confirm the findings with a test or from the code.

The user's settings, if any, are here (if not, don't look for the file):

@~/.vites/models.md

 The model in the `review` row replaces the one above.

- Always set `model` in the Agent tool, otherwise the running model is inherited; for the same reason don't use `fork`. If there is an `effort` field, pass the one in the table.
- While a subagent runs, don't ask for status, send messages, run commands or open its transcript. The system tells you when it finishes.

Don't fix the code. Add confirmed findings only to the `Remaining` section of `handoff.md`; don't add a line to `scorecard.csv`. Write briefly: how many findings were confirmed, file:line, and `/vites-resume` to fix them.
