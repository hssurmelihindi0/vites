## Hand it to a subagent

{{DEVRET}}
- At most one command before delegating: read {{ILKKOMUT}}`.vites/project.md` if it exists, and the quota together. Leave the research to the subagent; don't also do the work you handed off.
- **Quota:** {{KOTA}} If unreadable, skip it. Under 20% weekly or 10% 5-hour quota left, warn but don't lower the gear. Under 5% weekly, ask before gear 2-3 work: here, or on another platform via a handoff?
- {{BEKLEME}}
- It can't see the conversation. Write: goal, file paths, project notes, constraints, decisions, definition of done. It should finish testing and fixing itself. When escalating: what was tried, what failed, the failing command and output; "don't start over, fix it in place". Report in at most 15 lines: changed files, decisions, check command, number of tests or files, result, what it is unsure of.
- Add to all: "Filter command output; read only the part you need of large files, don't change files outside the task."
- Add for gears 2-3: "As the last step {{KAYITOKU}} and record the work in the `.vites` folder accordingly. Platform {{PLATFORM}}, gear <n>, model <name>." Have it record unfinished and out-of-scope work too. For escalated work say "gear 2, model <running model|unknown> got stuck".
- Add for gear 3: "If the main risk came true, which test would catch it? If none, write one and show that it fails on the unfixed code."
- Add for many files: "Read in small batches, read the rest of any truncated output, don't finish without writing the requested file."
- Parallel parts must not write to the same file; only the last one records.
- If a model won't open, don't pick another yourself: say so, suggest `{{CAGRI}}-models refresh` and ask which model to use for this task. If no subagent can be opened at all, do it yourself and say so.
- If you delegate because the conversation is long, suggest once: `{{CAGRI}}-handoff`, then `{{CAGRI}}-resume` in a new session.

## The subagent's work

- If it is correct but **incomplete**, message it once to complete it. If **wrong**, or still incomplete, do it yourself; if it was a gear 3 subagent, stop and explain.
- Don't reopen the record it wrote, but say so if it wasn't written.

## Cross-check

{{CAPRAZ}} Don't give the reviewer the additions above (record, risk test). An interim message is not the report: don't finish before the final one arrives. Do the fixing yourself and update the record if there is one; no second cross-check. Don't fix what you couldn't confirm; mention it.

## When finishing

**Scorecard:** If a report or your record has a `Scorecard:` line and the settings have no `Declined: {{PLATFORM}} <n> <model>`, show it, propose another model for that gear (usually the next gear's), ask `(yes / no)`; skip the new-model question. `yes`: change only that cell (if the settings file is missing, create it from `vites-models`). `no`: add that `Declined` line to the settings.

**New model:** {{YENI}} Don't suggest an older generation, a banned one or one already in a gear. Write the single best one as the last line of the report, without researching: `New model: <name> · <short description> · could suit gear <n>. Switch? (yes / no)`. Don't write to the settings in this reply. `yes`: change that cell and add the name to `Known`; `no`: only add it to `Known`.
