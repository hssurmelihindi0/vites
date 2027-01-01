![vites: every task goes to the model that fits it](gorsel/kapak-en.png)

# vites

[Türkçe](README.md) | **English**

Don't spend your strongest model on every task. You open the session with the mid-strength **gear 2** model ("vites" means gear in Turkish), and it tries the work first, hard work included. **vites** brings in a strong model only when it gets stuck.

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
    A["/vites task"] --> B[The running model does it]
    B --> C{Test passes?}
    C -->|no| D[Fixes it once itself]
    D --> F{Still failing?}
    F -->|yes: stuck| E[Gear 3 model]
    F -->|no| C
    C -->|yes| G[Done]
    E -->|it can't either| H[Stops and explains]
```

Stuck means: a test or check still fails after the fix, or the cause can't be found, or no test showing the risk is handled can be written and run. The strong model doesn't start over; it gets what was tried and the failing command, and fixes the work in place.

Gear 3 work (money, security, data-loss risk and the like) needs a test that shows the actual risk; when the work is done you are asked whether you want a cross-check. Work also goes to a subagent when you type `/vites-3`, when large independent parts can run at once, or when the conversation has grown very long.

## Open the session with the gear 2 model

vites can't change the session's model; you choose it.

| Platform | How |
|---|---|
| Claude Code | Type `/model sonnet` (or `claude --model sonnet`) |
| Codex | Start with `codex -m gpt-6.2-sol` or pick it with `/model` |
| Antigravity | Pick `Gemini Neon (Medium)` in the model menu |

If you want the strong model from the start, type `/vites-3`.

## Gears

| Gear | Work | Claude Code | Codex | Antigravity |
|---|---|---|---|---|
| 0 | Short question, fix in one place | the running model | the running model | the running model |
| 1 | Scanning, listing, short summaries, records | Haiku | gpt-6-luna, low | Gemini Helium (Medium) |
| 2 | Well-specified code, tests, docs | Sonnet, medium | gpt-6.2-sol, medium | Gemini Neon (Medium) |
| 3 | Architecture, bugs with unknown cause, money, security | Opus, high | gpt-6.3-astra, high | Gemini Neon (High) |

These are the starting models; [you can change them](#changing-the-models). The gear 1 and 2 models in the table are used only when a subagent is opened; the gear 3 model is opened only when the running model is stuck, or with `/vites-3`. If unsure about the risk, it counts as gear 3. When gear 3 work that changes code or data passes its test, vites offers to have a new subagent review it; since that uses extra quota, it does so only if you say `yes`. The reviewer looks only at the change and the main risk.

## Install

In Claude Code, as a plugin, without Git or Python:

```text
/plugin marketplace add hssurmelihindi0/vites
/plugin install vites-en@vites
```

Then open a new session and type `/vites-models`. The long names (`/vites-en:vites`) work too. The Turkish plugin is `vites@vites`; install only one of the two, their command names clash. Don't keep it together with an install made the way below.

For Codex and Antigravity (Claude Code works too), with Git and Python 3:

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
| `/vites-3 <task>` | Gives the task straight to the strong model |
| `/vites-plan <task>` | Shows only the plan |
| `/vites-project` | Writes a project note: test commands, risky paths |
| `/vites-handoff` | Writes the work in the conversation to `handoff.md` |
| `/vites-resume` | Continues the work left in `handoff.md` |
| `/vites-review` | Has another subagent review the latest work |
| `/vites-models` | Shows and changes the gears' models |
| `/vites-stats` | Summarizes how well each model has done, names the kind of work it fails at and proposes a model |

In Codex, type `$` instead of `/`: `$vites`, `$vites-plan`.

The command can be at the start, middle or end of the message. The spaced form (`/vites resume`) works too; the hyphenated form costs less because it loads only the rules it needs.

## Changing the models

The gears' models are in `~/.vites/models.md`. All three platforms use the same file, and updating vites doesn't delete it. If the file doesn't exist, the table above applies; `/vites-models` creates it on first use.

| Type | What it does |
|---|---|
| `/vites-models` | Shows which model is in which gear |
| `/vites-models 2 codex gpt-6.2-sol high` | Changes the Codex model of gear 2 |
| `/vites-models refresh` | Looks for new models and asks whether you want to switch |

When a new model appears, vites suggests it in one line at the end of a task that used a subagent. No gear changes until you say "yes"; if you say "no", that model isn't suggested again. The number of gears is fixed at 3.

For subagents, Claude Code accepts only family names such as `haiku`, `sonnet` and `opus`. Claude Code decides which version of the family opens.

## Continuing on another platform

Notes live in the `.vites` folder in the project root and are shared by all three platforms. If you run out of quota on one, type `/vites-handoff` there and `/vites-resume` on another.

| File | What's in it |
|---|---|
| `project.md` | Project note; you can edit it by hand |
| `handoff.md` | What was done, decisions, remaining work |
| `scorecard.csv` | Record of gear, model and result |

`handoff.md` and `scorecard.csv` stay out of git.

Work the running model finishes without trouble is not recorded. So the counts, especially for gear 2, are not a success rate.

The scorecard also spots trouble by itself: if 3 or more of the last 10 (or fewer) records of the same gear and model failed, it proposes another model at the end of the task and asks `yes / no`. Nothing changes without your `yes`; after a `no` it doesn't repeat the proposal.

## Good to know

- **Errors the tests don't show can slip through.** The strong model steps in only when the mid model is stuck. Only the cross-check can catch a wrong result that passes its test, and not always. That is why `yes` makes sense when money, security or data loss is at stake.
- **The mid model alone is cheaper.** The checks vites adds use tokens too; see [the measurement](#measurement) below.
- **Shifting up when stuck isn't guaranteed.** On Claude Code a small hook stops the session once if it is about to finish stuck. In one live test a light model then handed the work to the strong one; in another it declined with a reason. Codex and Antigravity have no hook, and the earlier result stands there (0 of 8 with a very light model), so if you see it stuck, type `$vites-3` / `/vites-3`.
- **The hook is a local script** (`dur.sh`). It reads the session's own transcript and your vites settings, sends nothing and writes no files. It also stops once if files were changed and it says "Done" without having run any command. On Windows it needs Git Bash.
- **Long conversations are expensive.** The main session rereads the whole conversation at every step; using vites in a new session costs less.
- **Gear 3 is slow.** In trials, a single task took about 2 to 10 minutes.
- **In Antigravity, automatic activation can't be turned off completely.** The skill says not to apply itself unless the message contains `/vites`.
- **Model names go out of date.** The starting models are from December 2026 and may not be available in your account. If a model won't open, vites doesn't pick another one itself; it asks you.

## Measurement

Six small coding tasks on Codex, 9 runs. The cost is one run of each task added up at list prices.

| Setup | Cost | Passed the hidden test |
|---|---|---|
| Mid model alone (gpt-6.2-sol medium) | $0.49 | 7/9 |
| Mid model + vites | $0.98 | 7/9 |
| Strong model alone (gpt-6.3-astra high) | $2.24 | 7/9 |

Most of the saving comes from opening the session with the mid model. The vites rows in these tables belong to the earlier rule, where risky work was cross-checked automatically. Most of the extra cost came from that: it found a few errors the tests missed, but didn't change how many runs passed. The sample is small and the tasks are artificial; this way of working hasn't been measured on Antigravity.

Four of the same small tasks on Claude Code, one run each.

| Setup | Cost | Passed the hidden test |
|---|---|---|
| Sonnet (medium) alone | $0.68 | 3/4 |
| Sonnet (medium) + vites | $1.15 | 3/4 |
| Opus (high) alone | $2.43 | 3/4 |

All three failed the same data migration task and reported it as done. The session with vites didn't count that task as risky, so it had no cross-check done; in the same situation it wouldn't ask now either.

Now vites asks before a cross-check. Cost of the same money task without a `yes` (last column two runs each; the other Claude Code columns one run; all passed):

| Platform | Mid model alone | vites, automatic check | vites, asks first |
|---|---|---|---|
| Claude Code | $0.12 | $0.49 | $0.18 |
| Codex | $0.08 | $0.18 | $0.08 |

## Developing the skill

Don't edit the files under `skills/` and `skills-en/`; they are generated. The code and its comments are in Turkish.

- English rules: [kaynak/en/](kaynak/en/)
- English commands and platform texts: [ingilizce.py](ingilizce.py)
- Starting models: `PLATFORMLAR` in [uret.py](uret.py)

Then run `python uret.py`. If you changed the hook (`kaynak/dur.sh`), also run `python test_dur.py`.

## License

[MIT](LICENSE)
