The gears' models are in `~/.vites/models.md`; all three platforms share it. This platform's column is `{{PLATFORM}}`. Don't open a subagent or research online. Reply in the user's language. Never change a gear's model unless the user asks for it or approves it.

{{AYAR}}

If the file does not exist, first create it with this content (UTF-8):

```
{{AYARMETNI}}```

Depending on the task text:

- **Empty:** show the table and give an example: `{{CAGRI}}-models 2 {{PLATFORM}} <model> <effort>`. Do nothing else.
- **`<1|2|3|review|banned> [platform] <model> [effort]`:** if no platform is given, it is this one. For this platform, first check the name and level against the model list; if it isn't there, don't write it, show the closest names. For another platform, say you can't check it. If the model is in the `banned` row, ask first. Then change only that cell; write the old and new value in one line.
- **`refresh`:** look at the model list. For each model not in the `Known` line, and each newer version of a family used in a gear, write one line: name, short description from the list, gear it could suit. Skip banned ones. Ask whether the user wants to switch and stop; don't write in this reply. When the user answers, change only what they approved and add the names you showed to the `Known` line. If there is nothing new, say so in one line.

Gears can't be added or removed; if asked, say the number is fixed at 3.

**Model list:** {{LISTE}}
