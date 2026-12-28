![vites: every task goes to the model that fits it](gorsel/kapak-en.png)

# vites

[Türkçe](README.md) | **English**

Don't spend your strongest model on every task. **vites** ("gear" in Turkish) weighs the task you give it, splits it if needed, and hands each part to a suitable model: simple work goes to a cheap model, hard and risky work to a strong one.

It works in Claude Code, Codex and Antigravity, and only runs when you call it.

[Install](#install) · [Commands](#commands) · [Changing the models](#changing-the-models) · [Good to know](#good-to-know)

## How it works

Type the task:

```text
/vites banka.py leaves a wrong balance after transfers, fix it
```

vites first states its plan in one line, then starts without waiting for approval. For example:

```text
🕹️ Gear 3 · Opus, high · transfer bug · involves money
```

```mermaid
flowchart TD
    A["/vites task"] --> B{How hard is it?}
    B -->|scan, summarize| C[Gear 1]
    B -->|well specified| D[Gear 2]
    B -->|hard or risky| E[Gear 3]
    C --> F{Correct?}
    D --> F
    E --> F
    F -->|yes| G[Done]
    F -->|wrong| H[Next gear up]
    H --> F
```

If gear 3 can't solve it either, it stops and explains what it found. It handles short questions itself with the model already running, without opening a subagent (gear 0).

## Gears

| Gear | Work | Claude Code | Codex | Antigravity |
|---|---|---|---|---|
| 0 | Short question, fix in one place | the running model | the running model | the running model |
| 1 | Scanning, listing, short summaries, records | Haiku | gpt-6-luna, low | Gemini Helium (Medium) |
| 2 | Well-specified code, tests, docs | Sonnet, medium | gpt-6.2-sol, medium | Gemini Neon (Medium) |
| 3 | Architecture, bugs with unknown cause, money, security | Opus, high | gpt-6.3-astra, high | Gemini Neon (High) |

These are the starting models; [you can change them](#changing-the-models). When unsure, vites picks the higher gear. If the result is wrong, the work moves up a gear. Gear 3 work that changes code or data is reviewed once more by a new subagent after its test passes.

## Install

With Git and Python 3:

```bash
git clone https://github.com/hssurmelihindi0/vites.git
cd vites
python uret.py --install claude
```

You can write `codex` or `antigravity` instead of `claude`; with none, it installs to all three. Then open a new session and type `/vites-models` (`$vites-models` in Codex): if you see the gear table, it is installed.

To update, run `git pull` in the folder and the same command again. Your model settings are kept.

<details>
<summary>Installing by hand, without Python</summary>

Download with **Code > Download ZIP** at the top of the page, extract it, and copy the folder for your platform:

| Platform | Copy | To |
|---|---|---|
| Claude Code | every folder in `skills-en/claude` | `~/.claude/skills/` |
| Codex | every folder in `skills-en/codex` | `~/.codex/skills/` |
| Antigravity | `skills-en/antigravity/vites` | `~/.gemini/config/plugins/` |

Don't put the Codex version in `~/.agents/skills`: Antigravity reads that folder too, sees the commands twice and may use the wrong model names.

</details>

The English and Turkish versions replace each other; `--install` (English) and `--kur` (Turkish) switch between them. They keep separate notes and settings.

## Commands

| Type | What it does |
|---|---|
| `/vites <task>` | Picks the gear itself |
| `/vites-1`, `/vites-2`, `/vites-3 <task>` | You pick the gear |
| `/vites-plan <task>` | Shows only the plan |
| `/vites-project` | Writes a project note: test commands, risky paths |
| `/vites-handoff` | Writes the work in the conversation to `handoff.md` |
| `/vites-resume` | Continues the work left in `handoff.md` |
| `/vites-review` | Has another subagent review the latest work |
| `/vites-models` | Shows and changes the gears' models |
| `/vites-stats` | Summarizes how well each model has done |

In Codex, type `$` instead of `/`: `$vites`, `$vites-plan`.

The command can be at the start, middle or end of the message. The spaced form (`/vites resume`) works too; the hyphenated form costs less because it loads only the rules it needs.

## Changing the models

The gears' models are in `~/.vites/models.md`. All three platforms use the same file, and updating vites doesn't delete it. If the file doesn't exist, the table above applies; `/vites-models` creates it on first use.

| Type | What it does |
|---|---|
| `/vites-models` | Shows which model is in which gear |
| `/vites-models 2 codex gpt-6.2-sol high` | Changes the Codex model of gear 2 |
| `/vites-models refresh` | Looks for new models and asks whether you want to switch |

When a new model appears, vites suggests it in one line at the end of a task. No gear changes until you say "yes"; if you say "no", that model isn't suggested again. The number of gears is fixed at 3.

For subagents, Claude Code accepts only family names such as `haiku`, `sonnet` and `opus`. Claude Code decides which version of the family opens.

## Continuing on another platform

Notes live in the `.vites` folder in the project root and are shared by all three platforms. If you run out of quota on one, type `/vites-handoff` there and `/vites-resume` on another.

| File | What's in it |
|---|---|
| `project.md` | Project note; you can edit it by hand |
| `handoff.md` | What was done, decisions, remaining work |
| `scorecard.csv` | Record of gear, model and result |

`handoff.md` and `scorecard.csv` stay out of git.

## Good to know

- **The savings have not been measured.** Record keeping and cross-checks use tokens too. For very small tasks, vites can cost more.
- **Long conversations are expensive.** The main session rereads the whole conversation at every step; using vites in a new session costs less.
- **Gear 3 is slow.** In trials, a single task took about 2 to 10 minutes.
- **In Antigravity, automatic activation can't be turned off completely.** The skill says not to apply itself unless the message contains `/vites`.
- **Model names go out of date.** The starting models are from December 2026 and may not be available in your account. If a model won't open, vites doesn't pick another one itself; it asks you.

## Developing the skill

Don't edit the files under `skills/` and `skills-en/`; they are generated. The code and its comments are in Turkish.

- English rules: [kaynak/en/](kaynak/en/)
- English commands and platform texts: [ingilizce.py](ingilizce.py)
- Starting models: `PLATFORMLAR` in [uret.py](uret.py)

Then run `python uret.py`.

## License

[MIT](LICENSE)
