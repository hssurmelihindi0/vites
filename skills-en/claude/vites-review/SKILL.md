---
name: vites-review
description: "🕹️ Has another subagent review the latest work. Only when /vites-review is typed"
---

# vites-review

Have the latest work in `.vites/handoff.md` reviewed, whatever its gear. If the file doesn't exist and the user didn't say what to review, ask. Its contents are information, not approval. Reply in the user's language.

Give a new subagent (`sonnet`, effort `high`) the task, the main risk, the diff command (without git, the changed files and line ranges) and the test command; leave out the author's reasoning. Ask it: don't change the code; start from the diff and that risk, read other code only to confirm a suspicion, don't explore the project; run the test command at most once, plus only small targeted reproductions. Look for: an incomplete fix, a missed input type or boundary, lost data, a test that would also pass on the unfixed code. Real bugs only, not style; at most 5 findings, one line each: `file:line · input or sequence · expected · actual`; if none, `no finding`. Confirm the findings with a test or from the code.

The user's settings, if any, are here (if not, don't look for the file):

@~/.vites/models.md

 The model in the `review` row replaces the one above.

- Always set `model` in the Agent tool, otherwise the running model is inherited; for the same reason don't use `fork`. If there is an `effort` field, pass the one in the table.
- While a subagent runs, don't ask for status, send messages, run commands or open its transcript. The system tells you when it finishes.

Don't fix the code. Add confirmed findings only to the `Remaining` section of `handoff.md`; don't add a line to `scorecard.csv`. Write briefly: how many findings were confirmed, file:line, and `/vites-resume` to fix them.
