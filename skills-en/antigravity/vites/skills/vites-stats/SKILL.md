---
name: vites-stats
description: "Only when /vites-stats is typed: Summarizes how well each model has done"
---

# vites-stats

Read `.vites/scorecard.csv` yourself with one command; don't open a subagent. Reply in the user's language. In a small table, show per gear and model the number of tasks, failures and shift-ups, and in how many tasks the cross-check found bugs. If the file does not exist, say there are no records yet.

Work the main session does itself is recorded only if unfinished or shifted up to gear 3: the counts are of records, not a success rate, especially in gears 2 and 3; say so in one line under the table.

If there are fewer than 10 records in total, add the note `too few to judge`; the proposal below still applies.

Then, over the whole file, look at the last 10 records (or all, if fewer) of each platform, gear and model. A problem is a `failed` line, or a `shifted_up=yes` task of the gear above that has no `failed` line at this gear (never count one task twice). With 3 or more problems, name what the failing tasks have in common, from the `task` column, and make a concrete proposal: which model for that gear (usually the next gear's), `(yes / no)`. Don't ask again about a `Declined: <platform> <gear> <model>` in the settings.

The user's settings, if any, are in `~/.vites/models.md`; read it before opening a subagent or writing the plan, with a command and not the file tool (`gc ~/.vites/models.md -Encoding utf8` or `cat`); outside the project the file tool gets stuck on a permission prompt. This platform's column is `antigravity`. Change nothing without approval, leave the skill files alone, add no gear. `yes`: change only that platform's cell for that gear (if the settings file is missing, create it from `vites-models`). `no`: add the line `- Declined: <platform> <gear> <model>` to the settings.
