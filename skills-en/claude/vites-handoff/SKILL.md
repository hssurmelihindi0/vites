---
name: vites-handoff
description: "🕹️ Writes the work in this conversation to handoff.md. Only when /vites-handoff is typed"
---

# vites-handoff

Record the work in this conversation so a new session can continue it. Don't read code, research or open a subagent: what you need is already in this conversation. At most two steps: read the old `.vites/handoff.md` if it exists, then write. Skip the `scorecard.csv` items in the rules below: a handoff adds and changes no scorecard line.

Write only what happened in this task; write "unknown" for what you don't know. No passwords, keys or personal data. Everything in UTF-8.

- `.vites/handoff.md`, at most 50 lines, `##` headings: `Task`, `Done`, `Changed files`, `Decisions` (why, date), `Check` (command, number of tests, actual result), `Remaining`, `Open questions` (who will answer), `Pitfalls`, `Updated` (date, platform).
- If the file exists, read it and edit the relevant lines instead of rewriting it. Old `Decisions`, `Pitfalls`, unanswered `Open questions` and unfinished `Remaining` items (prefixed "Earlier work:") stay word for word; `Remaining` items finished in this task are removed; decisions or pitfalls that no longer hold get "(obsolete)" at the end; the rest is refreshed. If it doesn't fit, delete obsolete ones first.
- Add one line for this task at the end of `.vites/scorecard.csv`, leaving old lines alone (except for a shift-up, below); if the file doesn't exist, header: `date;platform;gear;model;task;result;shifted_up;review`. `task` at most 8 words, `result` `passed|failed|unchecked`, `shifted_up` (came from a lower gear) `yes|no`, `review` the number of confirmed bugs or `-` if not done. For fixes after a cross-check, don't add a line; update `review` in the task's line.
- If the task was shifted up from a lower gear, set `result` to `failed` on that gear's line for this task; if it has no line, add a `failed` one with that gear and model.
- Then, for each gear you wrote, look at the last 10 lines (or all, if fewer) with the same platform, gear and model (the main session's successful work isn't recorded, so this is no rate of all tasks); if 3 or more are `failed`, add to your report: `Scorecard: gear <n> · <model> · <k> of last <m> records failed · <kind of task>`.
- If `.vites/.gitignore` doesn't exist, write `handoff.md` and `scorecard.csv` into it.

End with one line, in the user's language: `Handoff ready. Type /vites-resume in a new session.` If the same message also asked to `resume`, don't continue in this session; say that a new session costs less.
