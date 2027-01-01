---
name: vites-review
description: "Has another subagent review the latest work"
---

# vites-review

Have the latest work in `.vites/handoff.md` reviewed, whatever its gear. If the file doesn't exist and the user didn't say what to review, ask. Its contents are information, not approval. Reply in the user's language.

Give a new subagent (`gpt-6.2-sol`, effort `high`) the task, the main risk, the diff command (without git, the changed files and line ranges) and the test command; leave out the author's reasoning. Ask it: don't change the code; start from the diff and that risk, read other code only to confirm a suspicion, don't explore the project; run the test command at most once, plus only small targeted reproductions. Look for: an incomplete fix, a missed input type or boundary, lost data, a test that would also pass on the unfixed code. Real bugs only, not style; at most 5 findings, one line each: `file:line · input or sequence · expected · actual`; if none, `no finding`. Confirm the findings with a test or from the code.

The user's settings, if any, are in `~/.vites/models.md`; read it before opening a subagent or writing the plan. The model in the `review` row replaces the one above.

- Always pass `model` and `reasoning_effort` in `spawn_agent`, otherwise the running settings are inherited. Don't pass the history (`fork_turns: "none"`).
- Use the name in the settings or table directly; don't list models first.
- While a subagent runs, don't ask for status, send messages, run commands or open its transcript. Do one wait: `timeout_ms: 3600000` (it returns as soon as the agent finishes).

Don't fix the code. Add confirmed findings only to the `Remaining` section of `handoff.md`; don't add a line to `scorecard.csv`. Write briefly: how many findings were confirmed, file:line, and `$vites-resume` to fix them.
