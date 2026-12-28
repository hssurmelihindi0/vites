---
name: vites-log
description: "record-keeping rules for vites subagents"
user-invocable: false
---

Write only what happened in this task; write "unknown" for what you don't know. No passwords, keys or personal data. Everything in UTF-8.

- `.vites/handoff.md`, at most 50 lines, `##` headings: `Task`, `Done`, `Changed files`, `Decisions` (why, date), `Check` (command, number of tests, actual result), `Remaining`, `Open questions` (who will answer), `Pitfalls`, `Updated` (date, platform).
- If the file exists, read it and edit the relevant lines instead of rewriting it. Old `Decisions`, `Pitfalls`, unanswered `Open questions` and unfinished `Remaining` items (prefixed "Earlier work:") stay word for word; `Remaining` items finished in this task are removed; decisions or pitfalls that no longer hold get "(obsolete)" at the end; the rest is refreshed. If it doesn't fit, delete obsolete ones first.
- Add one line for this task at the end of `.vites/scorecard.csv`, leaving old lines alone; if the file doesn't exist, header: `date;platform;gear;model;task;result;shifted_up;review`. `task` at most 8 words, `result` `passed|failed|unchecked`, `shifted_up` (came from a lower gear) `yes|no`, `review` the number of confirmed bugs or `-` if not done. For fixes after a cross-check, don't add a line; update `review` in the task's line.
- If `.vites/.gitignore` doesn't exist, write `handoff.md` and `scorecard.csv` into it.
