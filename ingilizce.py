"""İngilizce sürümün metinleri. Modeller ve üretim uret.py'dedir; kurallar kaynak/en/ altındadır."""

DIL = dict(kaynak="kaynak/en", skills="skills-en", ek="-en", ayar="~/.vites/models.md")
ISLER = [
    "Work of a few tool calls with little reading, short question, fix in one place",
    "No reasoning needed: scanning, listing, data extraction, short per-file summary, bulk change with a clear rule, record keeping",
    "Well-specified work, even if big: code, tests, docs, report, bug with a known cause",
    "Architecture decision, bug with unknown cause, security, money, data-loss risk, concurrency, change that is hard to undo",
]
KOMUTLAR = {
    "vites": ("ana", None, "Pick the gear yourself. If the task is only `resume`, `handoff`, `review`, `project` or `stats`, or starts with `models`, {{ALTKOMUT}}. If it starts with `plan`, write only the plan. If it starts with `3`, gear 3 is requested (not when the number is part of the task, as in `3 files to summarize`)."),
    "vites-3": ("ana", "Runs the task in gear 3: hard or risky work", "Gear 3 is requested."),
    "vites-plan": ("ana", "Shows only the plan and the gears", "Write only the plan. Change nothing, open no subagent. End by saying that `{{CAGRI}} <task>` starts it."),
    "vites-resume": ("ana", "Continues the work left in handoff.md", "The task is the `Remaining` section of `.vites/handoff.md`; if the user wrote something more, narrow it accordingly. The note may be stale: first compare its files, done and remaining items with today's code in one command, point out mismatches and trust the code. Don't redo finished items. Move each finished item from `Remaining` to `Done` with a single edit, even if you did the work yourself. If there is no file or nothing remains, say so and stop. Pick the gear yourself."),
    "vites-handoff": ("devir", "Writes the work in this conversation to handoff.md", ""),
    "vites-review": ("kontrol", "Has another subagent review the latest work", ""),
    "vites-project": ("proje", "Creates the project note", ""),
    "vites-models": ("ayar", "Shows and changes the gears' models", ""),
    "vites-stats": ("karne", "Summarizes how well each model has done", ""),
}
CAPRAZ = "Give a new subagent ({}) the task, the main risk, the diff command (without git, the changed files and line ranges) and the test command; leave out the author's reasoning. Ask it: don't change the code; start from the diff and that risk, read other code only to confirm a suspicion, don't explore the project; run the test command at most once, plus only small targeted reproductions. Look for: an incomplete fix, a missed input type or boundary, lost data, a test that would also pass on the unfixed code. Real bugs only, not style; at most 5 findings, one line each: `file:line · input or sequence · expected · actual`; if none, `no finding`. Confirm the findings with a test or from the code."
GOREV = "The task is the user's message without `{}`; the command can be at the start, middle or end of the message."
METIN = dict(
    vites="Gear", ne_zaman="When", verme="omit", kontrol="review", yasak="banned", bilinen="Known",
    ayar_baslik="# vites models", ayar_not="To change: /vites-models ($vites-models in Codex) or by hand.",
    ayar_bilinen="Known models are not suggested again.",
    bos=" If there is no other text, ask and stop.", devam="vites-resume", kayit="vites-log", altagent="vites-subagent",
    altagent_aciklama="rules for opening vites subagents and cross-checks",
    alt_oku_skill="load the `vites-subagent` skill with the Skill tool", alt_oku_dosya="read {}/vites/altagent.md",
    kayit_aciklama="record-keeping rules for vites subagents",
    alt_skill="load the `vites-<name>` skill with the Skill tool and follow it", alt_dosya="read {}/vites-<name>/SKILL.md and follow it",
    kayit_skill="load the `vites-log` skill with the Skill tool", kayit_dosya="read {}/vites/kayit.md",
    menu_claude="🕹️ {menu}. Only when {cagri} is typed", menu_antigravity="Only when {cagri} is typed: {menu}",
    kisa="Hands a task to the model that fits its difficulty",
)
_BEKLE = "While a subagent runs, don't ask for status, send messages, run commands or open its transcript."
# Yalnızca çevrilen alanlar; gerisi (modeller, kurulum yeri, bilinen adlar) uret.py'den gelir.
PLATFORMLAR = {
    "claude": dict(
        ACIKLAMA="🕹️ If the user's message contains /vites (start, middle or end), use this skill; if it contains /vites-…, use the skill with that name; otherwise don't use it. Hands a task to the model that fits its difficulty.",
        YUKSEK_EFFORT="If the session effort is `xhigh` or above, suggest `medium`.",
        BEKLEME=_BEKLE + " The system tells you when it finishes.",
        MODELIM="The running model's name is in your system prompt.",
        AYAR="The user's settings, if any, are here (if not, don't look for the file):\n\n@~/.vites/models.md\n\n",
        LISTE="The options in the Agent tool's `model` field; don't run a command. A version can't be chosen, Claude Code opens its own version of that family; say so if asked.",
        YENI="When finishing, compare the `model` options in the Agent tool's definition with the `Known: claude` line of the settings; a name missing there is new. Don't call a tool. Skip if there are no settings or nothing is new.",
        KOTA="If there is a `get_usage` tool (desktop app), use it once before gear 2-3 work; loading it doesn't count toward the one-command limit.",
        YASAK="Don't use `fable`, `xhigh` or `max`.",
        DEVRET="- Always set `model` in the Agent tool, otherwise the running model is inherited; for the same reason don't use `fork`. If there is an `effort` field, pass the one in the table.",
    ),
    "codex": dict(
        ACIKLAMA="Hands a task to the model that fits its difficulty. Runs only when called with $vites.",
        YUKSEK_EFFORT="If the session effort is `xhigh` or above, suggest `medium`.",
        BEKLEME=_BEKLE + " Do one wait: `timeout_ms: 3600000` (it returns as soon as the agent finishes).",
        MODELIM="Only just before handing over, read the running model with this command; empty output means you don't know: `if($env:CODEX_THREAD_ID){gci ~/.codex/sessions -r \"*$env:CODEX_THREAD_ID.jsonl\" -ea 0 | gc -Encoding utf8 | sls '\"type\":\"turn_context\"' | select -Last 1 | % { [regex]::Match($_.Line,'\"model\":\"([^\"]+)\"').Groups[1].Value }}`.",
        AYAR="The user's settings, if any, are in `~/.vites/models.md`; read it before opening a subagent or writing the plan.",
        ILKKOMUT="the settings and new models (`$a=gc ~/.vites/models.md -Raw -Encoding utf8; $a; if($a){gc ~/.codex/models_cache.json -Raw -Encoding utf8 | ConvertFrom-Json | % models | ? visibility -eq list | ? {!$a.Contains(\";$($_.slug);\")} | % {'NEW '+$_.slug+': '+$_.description}}`), ",
        LISTE="`gc ~/.codex/models_cache.json -Raw -Encoding utf8 | ConvertFrom-Json | % models | ? visibility -eq list | % {$_.slug+': '+$_.description+' ['+($_.supported_reasoning_levels.effort -join ',')+']'}`. Don't print the file.",
        YENI="The `NEW` lines of your first command are the new models; skip if there are none.",
        KOTA="The last `used_percent` in the newest `.jsonl` under `~/.codex/sessions` (left = 100 - value; `window_minutes` 10080 is weekly). Don't print the file. PowerShell: `gci ~/.codex/sessions -r *.jsonl -ea 0 | sort LastWriteTime | select -Last 5 | sls 'used_percent\":[0-9.]+,\"window_minutes\":[0-9]+' | select -Last 1 | % { $_.Matches.Value }`",
        YASAK="Don't use `xhigh`, `max` or `ultra` effort.",
        DEVRET="""- Always pass `model` and `reasoning_effort` in `spawn_agent`, otherwise the running settings are inherited. Don't pass the history (`fork_turns: "none"`).
- Use the name in the settings or table directly; don't list models first.""",
    ),
    "antigravity": dict(
        ACIKLAMA="Use only if the user types /vites. Hands a task to the model that fits its difficulty.",
        YUKSEK_EFFORT="If the session's thinking level is `XHigh` or above, suggest `Medium`.",
        BEKLEME=_BEKLE + " Stop calling tools; the system wakes you when it finishes, then continue from where you were.",
        MODELIM="You know the running model only if your system prompt names it with its level (like `(High)`); don't guess.",
        AYAR="The user's settings, if any, are in `~/.vites/models.md`; read it before opening a subagent or writing the plan, with a command and not the file tool (`gc ~/.vites/models.md -Encoding utf8` or `cat`); outside the project the file tool gets stuck on a permission prompt.",
        ILKKOMUT="the settings, ",
        LISTE="The options in the `invoke_subagent` tool's `Model` field (they have no descriptions); don't run a command, `agy models` doesn't work in the sandbox.",
        YENI="When finishing, take the `Model` options in the `invoke_subagent` tool's definition, drop the levels (`Gemini Neon (High)` → `Gemini Neon`) and compare with the `Known: antigravity` line of the settings; a `Gemini …` name missing there is new. Don't call a tool. Skip if there is no settings file or nothing is new. If you don't know its description, write `no description`.",
        KOTA="`remaining_fraction` for `gemini-weekly` and `gemini-5h` in `agy usage --json` (0.2 = 20%). Doesn't work in the sandbox.",
        YASAK="Never use Carbon in any gear, not as a fallback or when shifting up either; don't use `XHigh` or `Orchestrator`.",
        DEVRET="""- In `invoke_subagent`, pass `Model` as in the settings or table, including the level in parentheses, otherwise the running model is inherited. `TypeName`: `self` for work that writes or runs commands, `research` for reading only.
- Don't list models first; use the name in the settings or table directly.""",
    ),
}
