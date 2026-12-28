---
name: vites-project
description: "Creates the project note"
---

# vites-project

Have a gear 1 subagent (gpt-6-luna, low) write `.vites/project.md`, at most 30 lines: what the project is, main folders, the test, build and run commands seen in the files, what not to touch, and paths that always count as gear 3 (such as payments, permissions, data migration). If the file exists, keep what the user wrote. No passwords or keys. Don't research it yourself. Reply in the user's language.

The user's settings, if any, are in `~/.vites/models.md`; read it before opening a subagent or writing the plan. The model in the gear 1 row replaces the one above.

- Always pass `model` and `reasoning_effort` in `spawn_agent`, otherwise the running settings are inherited. Don't pass the history (`fork_turns: "none"`).
- Use the name in the settings or table directly; don't list models first.
- While a subagent runs, don't ask for status, send messages or run commands. Do one long wait.

Show the result to the user; say they can edit it by hand.
