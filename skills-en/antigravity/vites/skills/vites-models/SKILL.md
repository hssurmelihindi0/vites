---
name: vites-models
description: "Only when /vites-models is typed: Shows and changes the gears' models"
---

# vites-models

The gears' models are in `~/.vites/models.md`; all three platforms share it. This platform's column is `antigravity`. Don't open a subagent or research online. Reply in the user's language. Never change a gear's model unless the user asks for it or approves it.

The user's settings, if any, are in `~/.vites/models.md`; read it before opening a subagent or writing the plan, with a command and not the file tool (`gc ~/.vites/models.md -Encoding utf8` or `cat`); outside the project the file tool gets stuck on a permission prompt.

If the file does not exist, first create it with this content (UTF-8):

```
# vites models

To change: /vites-models ($vites-models in Codex) or by hand.

| Gear | claude | codex | antigravity |
|---|---|---|---|
| 1 | haiku | gpt-6-luna low | Gemini Helium (Medium) |
| 2 | sonnet medium | gpt-6.2-sol medium | Gemini Neon (Medium) |
| 3 | opus high | gpt-6.3-astra high | Gemini Neon (High) |
| review | sonnet high | gpt-6.2-sol high | Gemini Neon (High) |
| banned | fable | - | Gemini Carbon, Orchestrator |

Known models are not suggested again.

- Known: claude ;haiku;sonnet;opus;fable;
- Known: codex ;gpt-6.3-astra;gpt-6.2-astra;gpt-6-astra;gpt-6.2-sol;gpt-6.1-sol;gpt-6-sol;gpt-6.1-terra;gpt-6-luna;gpt-5.6-luna;
- Known: antigravity ;Gemini Neon;Gemini Helium;Gemini Hydrogen;Gemini Carbon;Orchestrator;
```

Depending on the task text:

- **Empty:** show the table and give an example: `/vites-models 2 antigravity <model> <effort>`. Do nothing else.
- **`<1|2|3|review|banned> [platform] <model> [effort]`:** if no platform is given, it is this one. For this platform, first check the name and level against the model list; if it isn't there, don't write it, show the closest names. For another platform, say you can't check it. If the model is in the `banned` row, ask first. Then change only that cell; write the old and new value in one line.
- **`refresh`:** look at the model list. For each model not in the `Known` line, and each newer version of a family used in a gear, write one line: name, short description from the list, gear it could suit. Skip banned ones. Ask whether the user wants to switch and stop; don't write in this reply. When the user answers, change only what they approved and add the names you showed to the `Known` line. If there is nothing new, say so in one line.

Gears can't be added or removed; if asked, say the number is fixed at 3.

**Model list:** The options in the `invoke_subagent` tool's `Model` field (they have no descriptions); don't run a command, `agy models` doesn't work in the sandbox.
