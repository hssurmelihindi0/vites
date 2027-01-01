"""Stop hook tests: python test_dur.py (standard library only). Runs the source and both generated copies."""
import json, os, shutil, subprocess, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
SH = shutil.which("sh") or r"C:\Program Files\Git\usr\bin\sh.exe"
TMP = tempfile.mkdtemp()
# script, settings file it reads, subagent skill it names
SCRIPTS = [("kaynak/dur.sh", "ayar.md", "vites-altagent"),
           ("skills/claude/vites/dur.sh", "ayar.md", "vites-altagent"),
           ("skills-en/claude/vites/dur.sh", "models.md", "vites-subagent")]
script = SCRIPTS[0][0]


def user(text, **kw):
    return dict(type="user", isSidechain=False, message=dict(role="user", content=text), **kw)


def slash(args, name="vites"):
    return user(f"<command-message>{name}</command-message>\n<command-name>/{name}</command-name>\n<command-args>{args}</command-args>")


def tool(tool_name, **inp):
    return {"type": "assistant", "isSidechain": False, "message": {"model": "claude-haiku-x", "role": "assistant",
            "content": [{"type": "tool_use", "id": "t1", "name": tool_name, "input": inp}]}}


RESULT = user([{"type": "tool_result", "tool_use_id": "t1", "content": "ok /vites-2"}])
EDIT = tool("Edit", file_path="C:\\p\\a.py", old_string="a", new_string="b")
BASH = tool("Bash", command="python -m unittest")
TR, EN = "/vites testi düzelt", "/vites fix the test"


def run(msg, lines, home=None, raw=None, **extra):
    tp = os.path.join(TMP, "t.jsonl")
    with open(tp, "w", encoding="utf-8", newline="\n") as f:
        for x in lines:
            f.write((x if isinstance(x, str) else json.dumps(x, ensure_ascii=False, separators=(",", ":"))) + "\n")
    data = dict(hook_event_name="Stop", transcript_path=tp, stop_hook_active=False,
                last_assistant_message=msg, background_tasks=[])
    data.update(extra)
    stdin = raw if raw is not None else json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    p = subprocess.run([SH, os.path.join(HERE, script)], input=stdin.encode(), capture_output=True,
                       env=dict(os.environ, HOME=home or TMP), timeout=20)
    assert p.returncode == 0 and p.stderr == b"", (p.returncode, p.stderr)
    return json.loads(p.stdout)["reason"] if p.stdout.strip() else None


n = fails = 0


def check(name, got, want):
    global n, fails
    name = f"{script}: {name}"
    n += 1
    ok = got is None if want is None else bool(got) and want in got and got.startswith("[vites-stop]")
    if not ok:
        fails += 1
        print("FAIL", name, got)


for script, settings, skill in SCRIPTS:
    red = [slash("testi düzelt"), EDIT, RESULT, BASH, RESULT]
    # rule 1: both languages
    for m in ("Kısmen (kalan: 2 test)", "Bitmedi (test kırmızı)", "**Kısmen** (kalan: x)", "## Bitmedi (x)",
              "🕹️ Vites 2 · kendim\n\nKısmen (kalan: x)"):
        check(m, run(m, red), "vites 3 modeli (opus)")
    for m in ("Partly done (left: x)", "Not done (tests red)", "**Not done** (x)"):
        check(m, run(m, [user(EN), EDIT, BASH]), "gear 3 model (opus)")
    check("skill tool call, no slash text", run("Not done (x)", [user("fix it"), tool("Skill", skill="vites-en:vites"), BASH]), "gear 3")
    check("slash mid-message", run("Bitmedi (x)", [user("şunu yap /vites lütfen"), BASH]), "vites 3")
    check("weaker agent does not count", run("Bitmedi (x)", red + [tool("Agent", model="sonnet", prompt="review")]), "vites 3")
    check("model word in prompt does not count", run("Bitmedi (x)", red + [tool("Agent", model="sonnet", prompt='"model":"opus"')]), "vites 3")
    check("strong agent from previous turn does not count", run("Bitmedi (x)", [slash("a"), tool("Agent", model="opus")] + red), "vites 3")
    check("strong agent started", run("Bitmedi (x)", red + [tool("Agent", model="opus", prompt="p")]), None)
    check("strong agent started, EN, Task name", run("Not done (x)", [user(EN), tool("Task", model="opus")]), None)
    check("task notification keeps the turn", run("Bitmedi (x)", red + [tool("Agent", model="opus"), user("<task-notification>done</task-notification>")]), None)
    check("tool result is not a user message", run("Bitmedi (x)", [user(TR), tool("Agent", model="opus"), RESULT]), None)

    # gear 3 from the settings file
    home = os.path.join(TMP, "home")
    os.makedirs(os.path.join(home, ".vites"), exist_ok=True)
    with open(os.path.join(home, ".vites", settings), "w", encoding="utf-8") as f:
        f.write("| Vites | claude | codex |\n|---|---|---|\n| 1 | haiku | x |\n| 3 | fable high | y |\n")
    check("custom gear 3 named", run("Bitmedi (x)", red, home=home), "(fable)")
    check("custom gear 3 started", run("Bitmedi (x)", red + [tool("Agent", model="fable")], home=home), None)

    # rule 2
    for m, t, w in (("Bitti", TR, "komut çalışmadı"), ("**Bitti.** 1 dosya", TR, "komut"), ("Done", EN, "no command ran"), ("Done: fixed", EN, "no command")):
        check("unchecked " + m, run(m, [user(t), EDIT, RESULT]), w)
    check("command before edit only", run("Bitti", [user(TR), BASH, EDIT]), "komut")
    check("write counts", run("Done", [user(EN), tool("Write", file_path="a.js", content="x")]), "no command")
    for name, t in (("bash", BASH), ("powershell", tool("PowerShell", command="x")), ("ctx", tool("mcp__plugin_context-mode_context-mode__ctx_execute", code="x")), ("agent", tool("Agent", model="sonnet"))):
        check("checked by " + name, run("Bitti", [user(TR), EDIT, t]), None)
    check("no change", run("Bitti", [user(TR), tool("Read", file_path="a")]), None)
    check("only .vites record", run("Bitti", [user(TR), EDIT, BASH, tool("Write", file_path="C:\\p\\.vites\\devir.md")]), None)
    check("edit in previous turn", run("Done", [user(EN), EDIT, user(EN)]), None)

    # must not block
    check("stop_hook_active", run("Bitmedi (x)", red, stop_hook_active=True), None)
    fb = user("Stop hook feedback:\n[vites-stop] x", isMeta=True)
    check("already blocked this message", run("Bitmedi (x)", red + [fb]), None)
    check("blocked again after a new message", run("Bitmedi (x)", red + [fb] + red), "vites 3")
    check("no vites", run("Bitmedi (x)", [user("testi düzelt"), EDIT]), None)
    check("vites only earlier", run("Bitmedi (x)", red + [user("teşekkürler, şunu da yap"), EDIT]), None)
    check("a folder called vites", run("Bitmedi (x)", [user("C:/repo/vites/README.md oku"), EDIT]), None)
    check("skill text injected", run("Bitmedi (x)", [user("yap"), user("/vites rules", isMeta=True)]), None)
    check("subagent lines ignored", run("Bitti", [user(TR), dict(EDIT, isSidechain=True)]), None)
    for m in ("Bitmedi (x)\nHangi sürümü istiyorsun?", "Kısmen (kalan: x)\n**Devam edeyim mi?**\nVitesler: uygulama haiku",
              "Bitmedi (x)\nGeçeyim mi? (evet / hayır)", "Not done (x)\nSwitch? (yes / no)", "Bitti\nCommit atayım mı?"):
        check("question " + m[-25:], run(m, [user(TR), EDIT]), None)
    for m in ("Merhaba", "Doneness check", "Bittiği zaman haber veririm", "Plan:\nBitmedi", ""):
        check("other first line " + m, run(m, [user(TR), EDIT]), None)
    check("background agent running", run("Bitmedi (x)", red, background_tasks=[{"id": "a"}]), None)
    check("plan mode", run("Bitmedi (x)", red, permission_mode="plan"), None)
    check("SubagentStop", run("Bitmedi (x)", red, hook_event_name="SubagentStop"), None)

    # malformed / unreadable
    for name, raw in (("empty", ""), ("garbage", "not json {{{"), ("truncated", '{"hook_event_name":"Stop","last_assistant_message":"Bit'),
                      ("no transcript field", '{"hook_event_name":"Stop","last_assistant_message":"Bitmedi"}'),
                      ("missing file", '{"hook_event_name":"Stop","last_assistant_message":"Bitmedi","transcript_path":"/no/such"}')):
        check(name, run("", [], raw=raw), None)
    check("garbage transcript", run("Bitmedi", ["{{{", "\x01\x02"]), None)
    check("garbage between good lines", run("Bitmedi", [user(TR), "{{{", BASH]), "vites 3")
    check("windows path escaping", run("Bitmedi (x)", [user('/vites "a\\b" yap'), BASH]), "vites 3")

    # a requested gear 3 is not an exemption; the removed 1 and 2 forms are ordinary task text
    for name, lines in (("typed /vites-3", [user("/vites-3 bak")]), ("/vites 3", [slash("3 testi düzelt")]),
                        ("plugin", [slash("3 fix", "vites-en:vites")]), ("typed /vites 1", [user("/vites 1 tara")])):
        check("unfinished " + name, run("Bitmedi (x)", lines + [EDIT]), "vites 3")
        check("unchecked " + name, run("Bitti", lines + [EDIT]), "komut")

    # the running model already is gear 3
    OPUS = tool("Bash", command="x")
    OPUS["message"]["model"] = "claude-opus-x"
    check("already on gear 3", run("Bitmedi (x)", [user(TR), OPUS]), None)
    check("gear 3 model only in an earlier turn", run("Bitmedi (x)", [user(TR), OPUS] + red), "vites 3")
    check("names the subagent skill", run("Bitmedi (x)", red), skill)

    # settings file: only a plain model name reaches the reason, and the JSON stays valid
    for cell, want in (('a"b', "(opus)"), ("a\\q", "(opus)"), ("`fable` high\r", "(fable)"), ("fable\r", "(fable)")):
        with open(os.path.join(home, ".vites", settings), "w", encoding="utf-8", newline="") as f:
            f.write(f"| Vites | claude |\r\n|---|---|\r\n| 3 | {cell}\r\n")
        check("settings cell " + repr(cell), run("Bitmedi (x)", red, home=home), want)

script = SCRIPTS[0][0]
# large transcript: ~40 MB, must return fast
big = [user(TR)] + [tool("Bash", command="x" * 2000), user([{"type": "tool_result", "content": "y" * 18000}])] * 2000
t0 = time.time()
got = run("Bitmedi (x)", big)
secs = time.time() - t0
check("large", got, "vites 3")
size = os.path.getsize(os.path.join(TMP, "t.jsonl")) / 1e6

# the frontmatter command of every skill that carries the hook finds the right script
payload = '{"hook_event_name":"Stop","last_assistant_message":"Bitti","transcript_path":"%s"}'
tp = os.path.join(TMP, "c.jsonl").replace("\\", "/")
with open(tp, "w", encoding="utf-8") as f:
    f.write("\n".join(json.dumps(x, separators=(",", ":")) for x in (slash("x"), EDIT)) + "\n")
skills = [("skills", k) for k in ("vites", "vites-3", "vites-devam")] + [("skills-en", k) for k in ("vites", "vites-3", "vites-resume")]
for i, (lang, name) in enumerate(skills):
    with open(os.path.join(HERE, lang, "claude", name, "SKILL.md"), encoding="utf-8") as f:
        cmd = next(l for l in f if "command: '" in l).split("'", 1)[1].rsplit("'", 1)[0]
    # (layout, CLAUDE_PLUGIN_ROOT, folder holding dur.sh)
    for layout, root, sub in (("skill folders", f"a/b c/{name}", "a/b c/vites"), ("plugin", "plug", f"plug/{lang}/claude/vites"),
                              ("home", None, ".claude/skills/vites"), ("nothing", "none", None)):
        base = os.path.join(TMP, f"l{i}-{layout}")
        os.makedirs(os.path.join(base, root or ""), exist_ok=True)
        if sub:
            os.makedirs(os.path.join(base, sub), exist_ok=True)
            shutil.copy(os.path.join(HERE, lang, "claude", "vites", "dur.sh"), os.path.join(base, sub))
        env = dict(os.environ, HOME=base.replace("\\", "/"), CLAUDE_PLUGIN_ROOT=os.path.join(base, root).replace("\\", "/") if root else "")
        p = subprocess.run([SH, "-c", cmd], input=(payload % tp).encode(), capture_output=True, env=env, timeout=20)
        check(f"{lang}/{name} {layout}", None if p.returncode or p.stderr else ("[vites-stop]" if b"block" in p.stdout else None),
              "[vites-stop]" if sub else None)
    # the plugin must take its own language even though both copies sit under the same root
    assert cmd.index(f"/{lang}/claude/vites/dur.sh") and ("skills-en" in cmd) == (lang == "skills-en")

shutil.rmtree(TMP)
print(f"{n - fails}/{n} passed; large transcript {size:.0f} MB in {secs:.1f}s (incl. writing it)")
raise SystemExit(bool(fails))
