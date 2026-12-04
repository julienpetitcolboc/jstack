import json, pathlib
from datetime import datetime, timezone
from choisir import choisir, candidats, cout_par_fournisseur, options, ROLES
import budget

c = json.loads(pathlib.Path(__file__).with_name("modeles.json").read_text())
aa = {"scores": {"deepseek-v4-1-flash-1017": [32, 0.6], "deepseek-v4-1-flash-1017-high": [29, 0.46],
                 "claude-haiku-5-5": [37, 0.0161], "claude-haiku-5-5-xhigh": [35, 0.0098],
                 "claude-haiku-5-5-high": [30, 0.0063], "claude-haiku-5-5-medium": [25, 0.0036],
                 "claude-haiku-5-5-low": [19, 0.0017], "claude-sonnet-5-5-high": [41, 1.64],
                 "claude-opus-5-5-medium": [48, 2.45], "claude-opus-5-5-high": [52, 3.46],
                 "claude-opus-5-5-xhigh": [58, 6.05], "claude-opus-5-5": [59, 12.6]},
      "go": {"opencode-go/deepseek-v4.1-flash": 100}}
now = datetime(2026, 12, 4, 12, tzinfo=timezone.utc)
W = lambda used, fin="2026-12-09T12:00:00Z", t="2026-12-04T12:00:00Z": {"checkedAt": t, "windows": [{"id": "w", "kind": "weekly", "usedPercent": used, "resetsAt": fin}]}
OC = lambda used: W(used, "2026-12-07T00:00:00Z")
CR = c["reference_passee"]
def run(qs):
    cm = budget.cmax(c, qs, now, 95)
    return choisir(c, aa, qs, now, cm), cm

(et, ch, ok), cm = run({"claudeAgent": W(0), "opencode": OC(0)})
assert ok and all(ch[r] for r in ROLES if r != "orchestrateur")
qs = {"claudeAgent": W(90), "opencode": OC(10)}
(et, ch, ok), cm = run(qs)
for f in ("claudeAgent", "opencode"):
    p = budget.projection(f, qs[f], now, cout_par_fournisseur(c, ch).get(f, 0.0), CR.get(f, 0.0), 0.3)
    assert p is None or p <= 95 + 1e-3 or not ok, (f, p)
assert cm["claudeAgent"] < budget.cmax(c, {"claudeAgent": W(0), "opencode": OC(10)}, now, 95)["claudeAgent"]  # plafond décroît avec l'usage
(et, ch, ok), cm = run({"claudeAgent": W(100), "opencode": OC(10)})
assert ch["orchestrateur"] is None and cout_par_fournisseur(c, ch).get("claudeAgent", 0) == 0
qs = {"claudeAgent": W(60), "opencode": OC(30)}
cm = budget.cmax(c, qs, now, 95)
assert abs(budget.projection("claudeAgent", qs["claudeAgent"], now, cm["claudeAgent"], CR["claudeAgent"], 0.3) - 95) < 0.5
(et, ch, ok), cm = run({"claudeAgent": W(100), "opencode": OC(100)})
assert ok is False
assert all(o["score"] > 0 for o in candidats(c, list(options(c, aa, {"claudeAgent": ("", 1), "opencode": ("", 1), "cursor": ("", 1)})), "code"))
# projection : vitesse normalisée par le coût de référence
qw = lambda used, t="2026-12-04T12:00:00Z": W(used, "2026-12-09T12:00:00Z", t)
assert abs(budget.projection("x", qw(20), now, 1.0, 1.0, 0.3) - 70) < 0.01       # même coût que la référence
assert budget.projection("x", qw(20), now, 2.0, 1.0, 0.3) > budget.projection("x", qw(20), now, 1.0, 1.0, 0.3)
assert abs(budget.projection("x", qw(20), now, 0.0, 0.0, 0.3) - 70) < 0.01       # sans référence : vitesse brute
print("tests OK")
