#!/usr/bin/env python3
"""Lit les quotas en direct depuis la machine locale et écrit quotas.json.
Claude : commande officielle `claude -p /usage`. OpenCode Go : /inference/go/v1/usage (clé dans OPENCODE_GO_KEY_FILE).
Un fournisseur sans lecture possible est absent du résultat (état « inconnu »)."""
import json, os, re, shutil, subprocess, sys, pathlib, tempfile, urllib.request
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo

now = datetime.now(timezone.utc)
iso = lambda d: d.astimezone(timezone.utc).isoformat(timespec="seconds")

def claude():
    exe = shutil.which("claude") or os.environ["CLAUDE_BIN"]
    txt = subprocess.run([exe, "-p", "/usage", "--no-session-persistence"], capture_output=True, text=True, timeout=90,
                         stdin=subprocess.DEVNULL, cwd=tempfile.gettempdir()).stdout
    w = []
    for label, kind in (("Current session", "session"), (r"Current week \(all models\)", "weekly")):
        m = re.search(label + r": (\d+)% used · resets (\w{3} \d+), ([\d:]+)(am|pm) \(([^)]+)\)", txt)
        if not m:
            continue
        pct, jour, h, ap, tz = m.groups()
        fmt = "%Y %b %d %I:%M%p" if ":" in h else "%Y %b %d %I%p"
        fin = datetime.strptime(f"{now.year} {jour} {h}{ap}", fmt).replace(tzinfo=ZoneInfo(tz))
        if fin < now - timedelta(days=180):
            fin = fin.replace(year=now.year + 1)
        w.append({"id": "claude_" + kind, "kind": kind, "usedPercent": int(pct), "resetsAt": iso(fin)})
    return w

def opencode():
    f = os.environ.get("OPENCODE_GO_KEY_FILE", "")
    if not os.path.exists(f):
        return []
    req = urllib.request.Request("https://opencode.ai/inference/go/v1/usage",
        headers={"Authorization": "Bearer " + pathlib.Path(f).read_text().strip(), "User-Agent": "quota-reader"})
    u = json.load(urllib.request.urlopen(req, timeout=30))["usage"]
    return [{"id": "go_" + k, "kind": kind, "usedPercent": u[k]["percent"], "resetsAt": u[k]["resetsAt"]}
            for k, kind in (("rolling", "session"), ("weekly", "weekly"), ("monthly", "monthly"))]

out = {}
for nom, lire in (("claudeAgent", claude), ("opencode", opencode)):
    try:
        w = lire()
        if w:
            out[nom] = {"checkedAt": iso(now), "windows": w}
    except Exception as e:
        print(f"{nom} : lecture impossible ({type(e).__name__})", file=sys.stderr)
pathlib.Path(__file__).with_name("quotas.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out))
