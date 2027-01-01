#!/bin/sh
# vites Stop hook (Claude Code). Blocks a finish at most once per user message; any doubt or error = let it finish.
# stdin: Stop hook JSON. stdout: nothing, or {"decision":"block",...}. Writes no files, uses no network.
LC_ALL=C awk '
# uret.py rewrites this line for the English copy
BEGIN { AYAR = "models.md"; ALT = "vites-subagent" }
{ inp = inp $0 }

# first JSON string value of key k in s, unescaped enough for matching
function str(s, k,   v) {
  if (!match(s, "\"" k "\":[ ]*\"([^\"\\\\]|\\\\.)*\"")) return ""
  v = substr(s, RSTART, RLENGTH); sub("^\"" k "\":[ ]*\"", "", v); sub(/"$/, "", v)
  gsub(/\\\\/, "\001", v); gsub(/\\n/, "\n", v); gsub(/\\r/, "", v); gsub(/\\t/, " ", v)
  gsub(/\\"/, "\"", v); gsub(/\001/, "\\", v)
  return v
}

# model of gear 3 from the settings file, column "claude"
function gear3(   f, l, c, n, i, col, m) {
  f = ENVIRON["HOME"] "/.vites/" AYAR
  while ((getline l < f) > 0) {
    gsub(/[\r`]/, "", l); n = split(l, c, "|")
    if (!col) for (i = 2; i <= n; i++) if (c[i] ~ /^[ ]*claude[ ]*$/) col = i
    if (col && c[2] ~ /^[ ]*3[ ]*$/) { split(c[col], m, " "); close(f); return (m[1] ~ /^[A-Za-z][A-Za-z0-9._-]*$/) ? m[1] : "opus" }
  }
  return "opus"
}

END {
  if (inp !~ /"hook_event_name":[ ]*"Stop"/ || inp ~ /"stop_hook_active":[ ]*true/) exit
  if (inp ~ /"permission_mode":[ ]*"plan"/ || inp ~ /"background_tasks":[ ]*\[[ ]*\{/) exit
  msg = str(inp, "last_assistant_message"); tp = str(inp, "transcript_path")
  if (msg == "" || tp == "") exit

  # first line decides; skip blank lines and the plan line, strip markdown
  n = split(msg, L, "\n")
  for (i = 1; i <= n; i++) {
    t = L[i]; sub(/^[ #>*_`-]+/, "", t)
    if (t != "" && index(t, "\360\237\225\271") != 1) { first = t; break }
  }
  if (first ~ /^(Partly done|Not done)/) { kind = "open"; en = 1 }
  else if (first ~ /^(K\304\261smen|Bitmedi)/) kind = "open"
  else if (first ~ /^Done([ .,:;!*(]|$)/) { kind = "done"; en = 1 }
  else if (first ~ /^Bitti([ .,:;!*(]|$)/) kind = "done"
  else exit

  # a question to the user is waiting
  for (i = 1; i <= n; i++) {
    t = L[i]; sub(/[ *_`")]+$/, "", t)
    if (t ~ /\?$/ || t ~ /\((evet \/ hay\304\261r|yes \/ no)$/) exit
  }

  g = gear3()
  while ((r = (getline l < tp)) > 0) {
    if (l ~ /"isSidechain":[ ]*true/) continue
    if (index(l, "[vites-stop]")) blocked = 1
    if (l ~ /"type":[ ]*"assistant"/) {
      am = str(l, "model")   # the running model is gear 3: nothing to hand to
      if (am != "" && (index(am, g) || index(g, am))) strong = 1
      m = split(l, B, /"type":[ ]*"tool_use"/)
      for (i = 2; i <= m; i++) {
        b = B[i]; name = str(b, "name")
        if (name == "Skill") {
          s = str(b, "skill")
          if (s ~ /^([A-Za-z0-9_-]+:)?vites($|-)/) used = 1
        } else if (name == "Agent" || name == "Task") {
          am = str(b, "model")
          if (am != "" && (index(am, g) || index(g, am))) strong = 1
          changed = 0
        } else if (name ~ /^(Edit|Write|MultiEdit|NotebookEdit)$/) {
          if (str(b, "file_path") !~ /\.vites[\/\\]|[\/\\]memory[\/\\]/) changed = 1
        } else if (name ~ /^(Bash|PowerShell)$|ctx_execute|ctx_batch|run_in_terminal/) changed = 0
      }
    } else if (l ~ /"type":[ ]*"user"/) {
      # only a message the user really typed starts a new turn
      if (l ~ /"isMeta":[ ]*true|"isCompactSummary":[ ]*true|"type":[ ]*"tool_result"|<task-notification>|<local-command-stdout>/) continue
      used = strong = changed = blocked = 0
      u = l; gsub(/<\/?command-name>/, " ", u); gsub(/<\/command-message>/, " ", u)
      if (u ~ /(^|[ "(>]|\\n)\/([A-Za-z0-9_-]+:)?vites(-[a-z0-9-]+)?($|[ ".,:!?)<]|\\n)/) used = 1
    }
  }
  if (r < 0 || !used || blocked) exit

  if (kind == "open" && !strong) {
    if (en) why = "The report says partly done or not done, but the gear 3 model (" g ") has not tried. Hand the work to it now: load " ALT " and start an Agent with model " g ". If you are waiting for missing information or the user\047s approval, or you already are " g ", say so in one line and finish."
    else why = "Rapor K\304\261smen veya Bitmedi diyor ama vites 3 modeli (" g ") denemedi. \305\236imdi ona ver: " ALT " skill\047ini y\303\274kle ve Agent arac\304\261n\304\261 model " g " ile \303\247a\304\237\304\261r. Eksik bilgi veya kullan\304\261c\304\261 onay\304\261 bekliyorsan ya da a\303\247\304\261k model zaten " g " ise bunu tek sat\304\261rla s\303\266yleyip bitir."
  } else if (kind == "done" && changed) {
    if (en) why = "Files changed but no command ran after the last change. Run a check (test, build or diff) and report the result; if you cannot, say so."
    else why = "Dosya de\304\237i\305\237ti ama son de\304\237i\305\237iklikten sonra komut \303\247al\304\261\305\237mad\304\261. Bir kontrol \303\247al\304\261\305\237t\304\261r (test, derleme veya diff) ve sonucu yaz; \303\247al\304\261\305\237t\304\261ram\304\261yorsan bunu s\303\266yle."
  } else exit
  printf "{\"decision\":\"block\",\"reason\":\"[vites-stop] %s\"}\n", why
}
' 2>/dev/null
exit 0
