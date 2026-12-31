---
name: vites-project
description: "🕹️ Creates the project note. Only when /vites-project is typed"
---

# vites-project

Have a gear 1 subagent (haiku) write `.vites/project.md`, at most 30 lines: what the project is, main folders, the test, build and run commands seen in the files, what not to touch, and paths that always count as gear 3 (such as payments, permissions, data migration). If the file exists, keep what the user wrote word for word. No passwords or keys. Don't research it yourself. Reply in the user's language.

The user's settings, if any, are here (if not, don't look for the file):

@~/.vites/models.md

 The model in the gear 1 row replaces the one above.

- Always set `model` in the Agent tool, otherwise the running model is inherited; for the same reason don't use `fork`. If there is an `effort` field, pass the one in the table.
- While a subagent runs, don't ask for status, send messages, run commands or open its transcript. The system tells you when it finishes.

Show the result to the user; say they can edit it by hand.
