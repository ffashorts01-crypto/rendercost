#!/usr/bin/env python3
"""Turn the newest snapshots/reports/*.json into CI outputs for the collector workflow.
Writes pr_body.md / issue_body.md and sets GITHUB_OUTPUT: n_changed, n_signal, n_broken, n_new, issue_hash.
Never touches site data. Sources listed in data/collector_ci_ignore.json (blocked from CI IPs) are reported but do not open issues."""
import glob, hashlib, json, os, sys
from sanitize import clean_text

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
reps = sorted(glob.glob(os.path.join(ROOT, "snapshots", "reports", "*.json")))
if not reps: print("no report found"); sys.exit(1)
rep = json.load(open(reps[-1])); res = rep["results"]
ign_path = os.path.join(ROOT, "data", "collector_ci_ignore.json")
ignore = {(x["tool"], x["url"]) for x in json.load(open(ign_path))["sources"]} if os.path.exists(ign_path) else set()
changed = [r for r in res if r["status"] == "CHANGED"]
signal = [r for r in res if r["status"] == "SIGNAL" or r.get("signals")]
new = [r for r in res if r["status"] == "BASELINE"]
broken_all = [r for r in res if r["status"] == "BROKEN"]
broken = broken_all
muted = [r for r in res if r["status"] == "MUTED"]
skipped = [r for r in res if r["status"] == "SKIPPED"]
c = lambda s: clean_text(str(s)).replace("|", "/")

def table(rows, cols):
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in rows: out.append("| " + " | ".join(c(x) for x in r) + " |")
    return "\n".join(out)

pr = [f"## Price page changes detected ({rep['run_at']})", "",
      "**Review only. Nothing here changed the published data.** `data/seed_tools.py` is untouched; the site keeps showing the last verified numbers.", ""]
if changed:
    pr += ["### Changed price tokens", table([(r["tool"], r["url"], ", ".join(r.get("added", [])[:12]) or "-", ", ".join(r.get("removed", [])[:12]) or "-") for r in changed], ["tool", "source", "added", "removed"]), ""]
if signal:
    pr += ["### Shutdown / cutback signals (human review required)", table([(r["tool"], r["url"], ", ".join(r.get("signals", []))) for r in signal], ["tool", "source", "signals"]), ""]
if new:
    pr += ["### New baselines", table([(r["tool"], r["url"], r.get("n_tokens")) for r in new], ["tool", "source", "price tokens"]), ""]
pr += ["### What to do", "1. Open each source and compare with `snapshots/text/<tool>__<n>.txt` (current accepted) vs `.pending.txt` (new).",
       "2. If the change is real: edit `data/seed_tools.py` (keep `source_url` + `evidence`), run `python3 scripts/collect.py --accept <tool>` and `./run.sh data`, push to this branch.",
       "3. If it is noise: close the PR (the baseline stays).", "4. Merging deploys the site (`deploy.yml`); price data only changes if `seed_tools.py` was edited.", ""]
open(os.path.join(ROOT, "pr_body.md"), "w").write("\n".join(pr))

iss = [f"Collector run {rep['run_at']} could not read these sources. **Published data is unchanged** (last good values stay live).", ""]
iss += [table([(r["tool"], r["url"], r.get("http"), r.get("reason", "")) for r in broken], ["tool", "source", "HTTP", "note"]), ""]
if muted: iss += [f"{len(muted)} source(s) are muted as unstable (`data/collector_ci_ignore.json`): " + ", ".join(sorted({r['tool'] for r in muted})), ""]
iss += ["Fix: re-check the source manually / in a browser, update `data/seed_tools.py` or the source entry, rerun `collect.yml`. This issue is updated by each run and closes automatically when all sources read fine.", ""]
open(os.path.join(ROOT, "issue_body.md"), "w").write("\n".join(iss))

h = hashlib.sha1(",".join(sorted(f"{r['tool']}|{r['url']}" for r in broken)).encode()).hexdigest()[:12]
out = dict(n_changed=len(changed), n_signal=len(signal), n_broken=len(broken), n_new=len(new), n_muted=len(muted), n_skipped=len(skipped), issue_hash=h, report=os.path.relpath(reps[-1], ROOT))
print(json.dumps(out))
if os.environ.get("GITHUB_OUTPUT"):
    with open(os.environ["GITHUB_OUTPUT"], "a") as f:
        for k, v in out.items(): f.write(f"{k}={v}\n")
