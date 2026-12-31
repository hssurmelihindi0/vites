---
name: vites-project
description: "Only when /vites-project is typed: Creates the project note"
---

# vites-project

Have a gear 1 subagent (Gemini Helium (Medium)) write `.vites/project.md`, at most 30 lines: what the project is, main folders, the test, build and run commands seen in the files, what not to touch, and paths that always count as gear 3 (such as payments, permissions, data migration). If the file exists, keep what the user wrote word for word. No passwords or keys. Don't research it yourself. Reply in the user's language.

The user's settings, if any, are in `~/.vites/models.md`; read it before opening a subagent or writing the plan, with a command and not the file tool (`gc ~/.vites/models.md -Encoding utf8` or `cat`); outside the project the file tool gets stuck on a permission prompt. The model in the gear 1 row replaces the one above.

- In `invoke_subagent`, pass `Model` as in the settings or table, including the level in parentheses, otherwise the running model is inherited. `TypeName`: `self` for work that writes or runs commands, `research` for reading only.
- Don't list models first; use the name in the settings or table directly.
- While a subagent runs, don't ask for status, send messages, run commands or open its transcript. Stop calling tools; the system wakes you when it finishes, then continue from where you were.

Show the result to the user; say they can edit it by hand.
