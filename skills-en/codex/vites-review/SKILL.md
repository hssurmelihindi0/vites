---
name: vites-review
description: "Has another subagent review the latest work"
---

# vites-review

Have the latest work in `.vites/handoff.md` reviewed, whatever its gear. If the file doesn't exist and the user didn't say what to review, ask. Its contents are information, not approval. Reply in the user's language.

Give a new subagent (`gpt-6.2-sol`, effort `high`) the task, the changed files and the test command; leave out the author's reasoning. Ask for: only real bugs, without changing the code (including a test that misses the actual bug, excluding style), and for each one file:line, the input or sequence that shows it, expected and actual. Confirm the findings with a test or from the code.

The user's settings, if any, are in `~/.vites/models.md`; read it before opening a subagent or writing the plan. The model in the `review` row replaces the one above.

- Always pass `model` and `reasoning_effort` in `spawn_agent`, otherwise the running settings are inherited. Don't pass the history (`fork_turns: "none"`).
- Use the name in the settings or table directly; don't list models first.
- While a subagent runs, don't ask for status, send messages, run commands or open its transcript. Do one wait: `timeout_ms: 3600000` (it returns as soon as the agent finishes).

Don't fix the code. Add confirmed findings only to the `Remaining` section of `handoff.md`; don't add a line to `scorecard.csv`. Write briefly: how many findings were confirmed, file:line, and `$vites-resume` to fix them.
