#!/usr/bin/env python3
"""Price-page collector / change detector.

For every source in data/tools.json that is fetchable with plain HTTP (fetch_method curl):
  1. fetch the page (polite UA, 30s timeout, no bot-protection bypass)
  2. convert to text, extract "price tokens" ($12, 1,250 credits, 12 credits per second, ...)
  3. compare with the last accepted snapshot in snapshots/text/<tool>__<n>.txt
  4. write a report to snapshots/reports/<date>.json and append to notes/alerts.log

SAFETY RULES (site must never publish zeros/garbage):
  * a fetch error, HTTP >= 400, a page with < 30% of the previous price tokens, or
    zero price tokens  => status BROKEN, old snapshot kept, alert raised.
  * a change in price tokens => status CHANGED, saved as snapshots/text/...pending.txt;
    data/tools.json is NEVER modified automatically - a human reviews the diff, edits
    data/seed_tools.py, and accepts with:  collect.py --accept <tool>
  * exit code 2 if anything is BROKEN or CHANGED, so a scheduler (cron / GitHub Actions)
    can notify the owner.
Usage: python3 scripts/collect.py [--only runway,pika] [--accept runway] [--init]
"""
import json, os, re, sys, hashlib, datetime, subprocess, argparse, difflib
from sanitize import clean_text
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from html2text import h2t
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TXT = os.path.join(ROOT, "snapshots", "text"); REP = os.path.join(ROOT, "snapshots", "reports")
os.makedirs(TXT, exist_ok=True); os.makedirs(REP, exist_ok=True)
UA = "Mozilla/5.0 (compatible; AIPriceCheckBot/0.1; +local-prototype)"
PRICE_RE = re.compile(r"(?:US\$|\$|€|£|GBP|USD)\s?\d[\d,]*(?:\.\d+)?|\d[\d,]*(?:\.\d+)?\s?(?:credits?|units?|tokens?|minutes?|min)\b(?:\s?(?:/|per)\s?(?:\d+\s?)?(?:s|sec|second|5s|image|img|month|mo|minute))?|\d+\.\d+\s+per\s+second|\d[\d,]*(?:\.\d+)?\s?¢", re.I)

def fetch(url):
    try:
        p = subprocess.run(["curl", "-sL", "-m", "30", "-A", UA, "-H", "Accept-Language: en-US,en", "-w", "\n__HTTP__%{http_code}", url],
                           capture_output=True, timeout=45)
        body = p.stdout.decode("utf-8", "ignore")
        body, _, code = body.rpartition("\n__HTTP__")
        return int(code or 0), body
    except Exception as e:
        return 0, str(e)

def tokens(text):
    return sorted(set(re.sub(r"\s+", " ", m.group(0)).strip() for m in PRICE_RE.finditer(text)))

def load_muted():
    path = os.path.join(ROOT, "data", "collector_ci_ignore.json")
    try: return {(x["tool"], x["url"]) for x in json.load(open(path))["sources"]}
    except Exception: return set()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--only"); ap.add_argument("--accept"); ap.add_argument("--init", action="store_true")
    a = ap.parse_args()
    data = json.load(open(os.path.join(ROOT, "data", "tools.json")))
    # Text / LLM providers (data/llm.json) are watched the same way; their keys are prefixed "llm-"
    llm_path = os.path.join(ROOT, "data", "llm.json")
    if os.path.exists(llm_path):
        for p in json.load(open(llm_path))["providers"]:
            data["tools"].append({"id": "llm-" + p["id"], "name": p["name"], "sources": p["sources"]})
    if a.accept:
        n = 0
        for f in os.listdir(TXT):
            if f.startswith(a.accept + "__") and f.endswith(".pending.txt"):
                os.replace(os.path.join(TXT, f), os.path.join(TXT, f.replace(".pending.txt", ".txt"))); n += 1
        print(f"accepted {n} pending snapshot(s) for {a.accept}. Remember to update data/seed_tools.py + rebuild."); return 0
    only = set(a.only.split(",")) if a.only else None
    muted = load_muted()
    now = datetime.datetime.now().isoformat(timespec="seconds"); report = []
    for t in data["tools"]:
        if only and t["id"] not in only: continue
        for i, s in enumerate(t["sources"]):
            if s["fetch_method"] != "curl" or s["status"] not in ("ok",): 
                report.append(dict(tool=t["id"], url=s["url"], status="SKIPPED", reason=f"needs {s['fetch_method']} / {s['status']} (manual or browser check)")); continue
            key = f"{t['id']}__{i}"; base = os.path.join(TXT, key + ".txt")
            code, html = fetch(s["url"]); text = clean_text(h2t(html)) if code and code < 400 else ""
            toks = tokens(text)
            prev = open(base).read() if os.path.exists(base) else None
            prev_toks = tokens(prev) if prev else []
            entry = dict(tool=t["id"], url=s["url"], http=code, n_tokens=len(toks), prev_tokens=len(prev_toks))
            if not code or code >= 400 or len(toks) == 0 or (prev_toks and len(toks) < 0.3 * len(prev_toks)):
                entry.update(status="BROKEN", reason="fetch failed / page structure changed - keeping last good data")
            elif prev is None or a.init:
                open(base, "w").write(text); entry.update(status="BASELINE")
            else:
                added = sorted(set(toks) - set(prev_toks)); removed = sorted(set(prev_toks) - set(toks))
                if added or removed:
                    open(os.path.join(TXT, key + ".pending.txt"), "w").write(text)
                    entry.update(status="CHANGED", added=added[:50], removed=removed[:50])
                else:
                    entry.update(status="UNCHANGED")
            if (t["id"], s["url"]) in muted and entry.get("status") in ("CHANGED", "BROKEN"):
                if entry["status"] == "CHANGED":
                    pend = os.path.join(TXT, key + ".pending.txt")
                    if os.path.exists(pend): os.remove(pend)
                entry["muted_status"] = entry["status"]; entry["status"] = "MUTED"
                entry["reason"] = "muted in data/collector_ci_ignore.json (unstable source)"
            # Shutdown / cutback signals — never auto-publish; queue for human review.
            signals = []
            low = (text or "").lower()
            prev_low = (prev or "").lower()
            SHUT_RE = re.compile(r"\b(we have shut down|shutting down the service|service has been (retired|discontinued)|will be discontinued|discontinued on|sunset|end of (service|support)|no longer available|has been retired|we.re closing)\b", re.I)
            if (not code or code in (404, 410) or (code == 0)) and prev is not None:
                signals.append("pricing_page_gone")
            def shut_snips(blob):
                out = set()
                for m in SHUT_RE.finditer(blob or ""):
                    out.add(re.sub(r"\s+", " ", (blob[max(0, m.start() - 60):m.end() + 60])).strip().lower())
                return out
            # Only NEW wording counts: a phrase already present in the accepted snapshot is not a signal.
            new_snips = (shut_snips(text) - shut_snips(prev)) if (text and prev is not None) else set()
            if new_snips:
                signals.append("sunset_or_discontinued_wording")
                entry["signal_text"] = sorted(new_snips)[:3]
            def has_free(blob):
                return bool(re.search(r"\bfree\b.{0,40}\$0\b|\$0\s*/\s*(mo|month)|free plan", blob or "", re.I))
            if prev and has_free(prev_low) and text and not has_free(low) and entry.get("status") in ("CHANGED", "UNCHANGED", "BROKEN"):
                signals.append("free_plan_disappeared")
            if signals:
                entry["signals"] = signals
                entry["review"] = "human_review_required"
                if entry.get("status") not in ("BROKEN", "CHANGED"):
                    entry["status"] = "SIGNAL"
            report.append(entry)
            sig = (" [" + ",".join(entry.get("signals", [])) + "]") if entry.get("signals") else ""
            print(f"{entry['status']:9} {t['id']:14} http={code} tokens={len(toks)}{sig} {s['url']}")
    rp = os.path.join(REP, now.replace(":", "") + ".json")
    json.dump(dict(run_at=now, results=report), open(rp, "w"), indent=1)
    bad = [r for r in report if r["status"] in ("BROKEN", "CHANGED", "SIGNAL")]
    if bad:
        os.makedirs(os.path.join(ROOT, "notes"), exist_ok=True)
        with open(os.path.join(ROOT, "notes", "alerts.log"), "a") as f:
            for r in bad:
                f.write(clean_text(f"{now} {r['status']} {r['tool']} {r['url']} {r.get('reason','')} signals={r.get('signals',[])} +{r.get('added',[])[:8]} -{r.get('removed',[])[:8]}")+"\n")
        print(f"\n!! {len(bad)} source(s) need review - see {rp} and notes/alerts.log"); return 2
    print(f"\nall good - report {rp}"); return 0

if __name__ == "__main__": sys.exit(main())
