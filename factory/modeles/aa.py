"""Scores et coût par tâche (Intelligence Index) d'Artificial Analysis, et plafonds OpenCode Go. Mis en cache 24 h."""
import json, os, time, pathlib, urllib.request
ICI = pathlib.Path(__file__).parent
CLE = os.environ.get("ARTIFICIAL_ANALYSIS_KEY_FILE", "")  # chemin du fichier contenant la clé API

def get(url, headers={}):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "model-picker", **headers}), timeout=60))

def donnees():
    cache = ICI / "aa-cache.json"
    if cache.exists() and time.time() - cache.stat().st_mtime < 86400:
        return json.loads(cache.read_text())
    if not CLE:
        raise SystemExit("ARTIFICIAL_ANALYSIS_KEY_FILE doit pointer vers le fichier de clé API.")
    cle, page, scores = pathlib.Path(CLE).read_text().strip(), 1, {}
    while True:
        r = get(f"https://artificialanalysis.ai/api/v2/language/models/free?page={page}", {"x-api-key": cle})
        for m in r["data"]:
            s = m["evaluations"]["artificial_analysis_intelligence_index"]
            c = ((m["artificial_analysis_intelligence_index_cost"] or {}).get("cost_per_task") or {}).get("total_cost")
            if s and c:
                scores[m["slug"]] = [s, c]
        if page >= r["pagination"]["total_pages"]:
            break
        page += 1
    go = get("https://opencode.ai/inference/go/v1/models")
    plafonds = {"opencode-go/" + m["id"]: m["go"]["monthly_usage"]["go"] for m in go.get("data", go) if (m.get("go") or {}).get("monthly_usage")}
    d = {"version": r["intelligence_index_version"], "scores": scores, "go": plafonds}
    cache.write_text(json.dumps(d))
    return d
