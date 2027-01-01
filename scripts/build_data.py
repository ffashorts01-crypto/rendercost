#!/usr/bin/env python3
"""Build data/tools.json and data/costs.json from data/seed_tools.py.
Validates every record (source URL + evidence + positive numbers) and computes
normalized unit costs ONLY from vendor-stated figures. Fails loudly on bad data."""
import csv, json, sys, os, datetime, importlib.util, csv
import zoneinfo
from sanitize import clean_obj, clean_text
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("seed", os.path.join(ROOT, "data", "seed_tools.py"))
seed = importlib.util.module_from_spec(spec); spec.loader.exec_module(seed)

SITE_CHECKED = getattr(seed, "SITE_CHECKED", seed.CHECKED)

def _latest_recorded_check(tools, costs):
    """Site-wide 'data last checked' date = the newest per-tool / per-plan / per-rate / per-cost check date
    recorded in the data. Never the build time, never later than a recorded verification."""
    ds = [x.get("checked_at") for t in tools for k in ("sources", "plans", "rates") for x in (t.get(k) or [])]
    ds += [c.get("checked_at") for c in costs]
    ds = sorted(d for d in ds if isinstance(d, str) and len(d) == 10)
    return ds[-1] if ds else SITE_CHECKED
SECONDS = {"second": 1, "5s": 5, "4s": 4, "8s": 8, "10s": 10, "minute": 60}
errors = []

def err(msg): errors.append(msg)

def validate(t):
    for p in t["plans"]:
        if not p.get("source_url") or not p.get("evidence"): err(f"{t['id']}.{p['id']}: plan missing source/evidence")
        if p["price"] is not None and p["price"] < 0: err(f"{t['id']}.{p['id']}: negative price")
        if p["credits_per_month"] is not None and p["credits_per_month"] <= 0: err(f"{t['id']}.{p['id']}: credits <= 0")
    for r in t["rates"]:
        if not r.get("source_url") or not r.get("evidence"): err(f"{t['id']}.{r['id']}: rate missing source/evidence")
        v = r["credits"] if r["credits"] is not None else r["money"]
        if v is None or v <= 0: err(f"{t['id']}.{r['id']}: rate value missing or <= 0")
    for g in t["gotchas"]:
        if not g.get("source_url"): err(f"{t['id']}: gotcha without source")
    if t["status"] in ("verified", "partial") and not (t["plans"] or t["rates"]):
        err(f"{t['id']}: status {t['status']} but no data")

def compute(t, c):
    plans = {p["id"]: p for p in t["plans"]}; rates = {r["id"]: r for r in t["rates"]}
    p = plans.get(c["plan"]) if c["plan"] else None
    r = rates.get(c["rate"]) if c["rate"] else None
    m = c["method"]; out = dict(c); out["tool_id"] = t["id"]; cur = "USD"
    price = None
    if m == "api_credits": p = None
    if p is not None:
        price = p["price"]; cur = p["currency"]
        if price is None: return None, f"plan {p['id']} has no price"
    if m == "plan_credits":
        per_credit = price / p["credits_per_month"]
        unit_secs = SECONDS[r["per"]] if r["per"] in SECONDS else None
        if c["unit"] == "video_second":
            v = per_credit * r["credits"] / unit_secs
            formula = f"{price} {cur} / {p['credits_per_month']} credits x {r['credits']} credits / {unit_secs} s"
        elif c["unit"] == "video_minute":
            v = per_credit * r["credits"] * (60 / unit_secs)
            formula = f"{price} {cur} / {p['credits_per_month']} credits x {r['credits']} credits per {r['per']}"
        elif c["unit"] == "image":
            v = per_credit * r["credits"]; formula = f"{price} {cur} / {p['credits_per_month']} credits x {r['credits']} credits per image"
        elif c["unit"] in ("song", "model_3d"):
            noun = {"song": "song", "model_3d": "3D model"}[c["unit"]]
            v = per_credit * r["credits"]; formula = f"{price} {cur} / {p['credits_per_month']} credits x {r['credits']} credits per {noun}"
        else: return None, "bad unit"
        approx = r["approx"]
    elif m == "api_direct":
        cur = r["currency"]
        if c["unit"] == "video_second":
            v = r["money"] / SECONDS[r["per"]]; formula = f"{r['money']} {cur} per {r['per']}"
        else:
            v = r["money"]; formula = f"{r['money']} {cur} per {r['per']}"
        approx = r["approx"]
    elif m == "plan_stated_rate":
        cur = r["currency"]; v = r["money"] / SECONDS[r["per"]]
        formula = f"{r['money']} {cur} per {r['per']} (vendor-stated conversion on the {p['name']} plan, {p['billing']} billing)"; approx = r["approx"]
    elif m == "api_credits":
        v = r["credits"] * rates[c["plan"]]["money"] / SECONDS[r["per"]]
        formula = f"{r['credits']} credits/{r['per']} x {rates[c['plan']]['money']} USD/credit"; approx = False
    elif m == "api_direct_vendor_minute":
        v = r["money"]; formula = f"{r['money']} USD per 1K chars; vendor states 1K chars ~ 1 minute"; approx = True
    elif m == "api_direct_time":
        v = r["money"] / SECONDS[r["per"]] * 60; formula = f"{r['money']} USD per {r['per']} x 60 s"; approx = False
    elif m == "vendor_stated_minutes":
        v = price / c["minutes_included"]; formula = f"{price} {cur} / {c['minutes_included']} vendor-stated minutes"; approx = True
    elif m == "vendor_stated_seconds":
        v = price / c["seconds_per"]; formula = f"{price} {cur} / {c['seconds_per']} vendor-stated seconds"; approx = True
    elif m == "vendor_stated_count":
        v = price / c["images_included"]; formula = f"{price} {cur} / {c['images_included']} vendor-stated images"; approx = True
    elif m == "plan_divided":
        noun = {"song": "songs or tracks a month", "audio_hour": "hours of transcription a month", "model_3d": "3D models a month"}.get(c["unit"], "units a month")
        v = price / c["images_included"]; formula = f"{price} {cur} / {c['images_included']:,} vendor-stated {noun}"; approx = bool(c.get("approx"))
    elif m == "api_per_hour":
        cur = r["currency"]; mult = {"second": 3600, "minute": 60, "hour": 1}[r["per"]]
        v = r["money"] * mult; formula = (f"{format(r['money'], '.10f').rstrip('0').rstrip('.')} {cur} per second x 3,600 s" if r["per"] == "second"
                    else f"{r['money']} {cur} per {r['per']}" + (" x 60 min" if mult == 60 else "")); approx = r["approx"]
    elif m == "plan_price":
        v = price; formula = f"{price} {cur} list price per month ({p['billing']} billing)"; approx = False
    else:
        return None, f"unknown method {m}"
    if not v or v <= 0: return None, "non-positive result"
    out.update(value=v, currency=cur, formula=formula, approx=bool(approx),
               per_minute=(v * 60 if c["unit"] == "video_second" else None),
               per_second=(v / 60 if c["unit"] == "video_minute" else None),
               plan_name=(p["name"] if p else None), plan_billing=(p["billing"] if p else None),
               rate_label=(r["label"] if r else None),
               source_url=(r["source_url"] if r else p["source_url"]), checked_at=min(x["checked_at"] for x in (p, r) if x))
    return out, None

tools, costs = [], []
for t in seed.TOOLS:
    validate(t)
    for c in t["calcs"]:
        res, e = compute(t, c)
        if e: err(f"{t['id']}.{c['id']}: {e}")
        else: costs.append(res)
    tools.append({k: v for k, v in t.items() if k != "calcs"} | {"calc_ids": [c["id"] for c in t["calcs"]]})

# ---- ambiguous figures (data/seed_review.py): flag, never delete; consumers must skip flagged rows ----
rspec = importlib.util.spec_from_file_location("seed_review", os.path.join(ROOT, "data", "seed_review.py"))
rseed = importlib.util.module_from_spec(rspec); rspec.loader.exec_module(rseed)
for tid, rv in rseed.REVIEW.items():
    t = next((x for x in tools if x["id"] == tid), None)
    if not t: err(f"review: unknown tool {tid}"); continue
    for pid in rv.get("plans", []):
        pl = next((p for p in t["plans"] if p["id"] == pid), None)
        if not pl: err(f"review: {tid} has no plan {pid}"); continue
        pl["under_review"] = True; pl["review_reason"] = rv["reason"]
    for cid in rv.get("costs", []):
        cs = next((c for c in costs if c["tool_id"] == tid and c["id"] == cid), None)
        if not cs: err(f"review: {tid} has no cost {cid}"); continue
        cs["under_review"] = True; cs["review_reason"] = rv["reason"]; cs["headline"] = False
    t["review_flags"] = list(t.get("review_flags") or [])
    note = rv["reason"]
    if note not in t["review_flags"]: t["review_flags"].append(note)
    t["under_review"] = True; t["review_reason"] = rv["reason"]
for t in tools:
    t.setdefault("under_review", False)

if errors:
    print("DATA VALIDATION FAILED:"); [print("  -", e) for e in errors]; sys.exit(1)

espec = importlib.util.spec_from_file_location("seed_events", os.path.join(ROOT, "data", "seed_events.py"))
eseed = importlib.util.module_from_spec(espec); espec.loader.exec_module(eseed)
ALLOWED_TYPES = set(eseed.EVENT_TYPES)
events = []
for ev in eseed.EVENTS:
    if not ev.get("id") or not ev.get("types") or not ev.get("sources"):
        err(f"event {ev.get('id')}: missing id/types/sources")
        continue
    for typ in ev["types"]:
        if typ not in ALLOWED_TYPES: err(f"event {ev['id']}: unknown type {typ}")
    for d in ev.get("dates", []):
        if not d.get("source_url") or not d.get("evidence"): err(f"event {ev['id']}: date missing source/evidence")
    for para in ev.get("what_happened", []):
        if not para.get("source_url") or not para.get("text"): err(f"event {ev['id']}: what_happened missing source/text")
    exp = ev.get("export") or {}
    if exp.get("status") == "official" and (not exp.get("source_url") or not exp.get("evidence") or not exp.get("steps")):
        err(f"event {ev['id']}: official export missing source/evidence/steps")
    if exp.get("status") == "official" and exp.get("steps") and not exp.get("source_url"):
        err(f"event {ev['id']}: invented export steps")
    known = {t["id"] for t in tools} | {d["id"] for d in seed.DISCONTINUED}
    for rid in ev.get("replacement_tool_ids", []) + ev.get("replacement_extra_tool_ids", []):
        if rid not in {t["id"] for t in tools}:
            err(f"event {ev['id']}: replacement {rid} has no verified/partial tool record")
    ev = dict(ev)
    ev["type_labels"] = [eseed.EVENT_TYPES[t] for t in ev["types"]]
    ev["url"] = f"/shutdowns/{ev['slug']}/"
    events.append(ev)

if errors:
    print("DATA VALIDATION FAILED:"); [print("  -", e) for e in errors]; sys.exit(1)

SITE_LAST_CHECKED = _latest_recorded_check(tools, costs)
meta = dict(schema_version=1, generated_at=datetime.datetime.now().isoformat(timespec="seconds"), checked_at=SITE_LAST_CHECKED)
payload_tools = clean_obj(meta | {"tools": tools, "discontinued": seed.DISCONTINUED, "event_types": eseed.EVENT_TYPES})
payload_costs = clean_obj(meta | {"costs": costs})
payload_events = clean_obj(meta | {"events": events, "event_types": eseed.EVENT_TYPES})
json.dump(payload_tools, open(os.path.join(ROOT, "data", "tools.json"), "w"), indent=1, ensure_ascii=False)
json.dump(payload_costs, open(os.path.join(ROOT, "data", "costs.json"), "w"), indent=1, ensure_ascii=False)
json.dump(payload_events, open(os.path.join(ROOT, "data", "events.json"), "w"), indent=1, ensure_ascii=False)

# Open CSV of current prices (API-ready export)
csv_path = os.path.join(ROOT, "data", "prices.csv")
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["tool_id","tool_name","category","subtype","cost_id","label","unit","value","currency","approx","formula","assumptions","source_url","checked_at","method","plan_name","plan_billing","headline"])
    tmap = {t["id"]: t for t in tools}
    for c in costs:
        if c.get("under_review"): continue
        t = tmap[c["tool_id"]]
        w.writerow([t["id"], t["name"], t["category"], t["subtype"], c["id"], clean_text(c["label"]), c["unit"], f"{c['value']:.6f}", c["currency"], int(c["approx"]), clean_text(c["formula"]), clean_text(c.get("assumptions") or ""), c["source_url"], c["checked_at"], c["method"], c.get("plan_name") or "", c.get("plan_billing") or "", int(c["headline"])])


hist_path = os.path.join(ROOT, "data", "history.json")
if not os.path.exists(hist_path):
    entries = []
    for t in tools:
        for p in t["plans"]:
            if p["price"] is not None:
                entries.append(dict(date=seed.CHECKED, tool_id=t["id"], kind="plan", item=p["id"], field="price",
                                    old=None, new=p["price"], currency=p["currency"], source_url=p["source_url"], change="first_seen"))
        for r in t["rates"]:
            entries.append(dict(date=seed.CHECKED, tool_id=t["id"], kind="rate", item=r["id"], field=("credits" if r["credits"] is not None else "money"),
                                old=None, new=(r["credits"] if r["credits"] is not None else r["money"]), currency=r["currency"], source_url=r["source_url"], change="first_seen"))
    announced = [dict(date="2027-01-01", tool_id="google-tts", kind="rate", item="gem38tts", field="money", old=0.00225, new=0.0045, currency="USD",
                      source_url="https://ai.google.dev/gemini-api/docs/pricing", change="announced", note="Gemini 3.8 Flash TTS output price doubles"),
                 dict(date="2026-12-31", tool_id="flux-bfl", kind="promo", item="f31fast_1k", field="promo_money", old=0.01125, new=None, currency="USD",
                      source_url="https://bfl.ai/pricing", change="promo_ends", note="FLUX 3.1 Image 25% discount ends (was 50% until 2026-12-17, replaced by 25% until 2026-12-31)"),
                 dict(date="2026-12-29", tool_id="elevenlabs", kind="promo", item="starter_m", field="promo_price", old=1, new=None, currency="USD",
                      source_url="https://elevenlabs.io/pricing", change="promo_ends", note="'First month for $1' ends (extended from 2026-12-15 to 2026-12-29)"),
                 dict(date="2026-12-05", tool_id="google-flow", kind="model", item="veo31fast", field="status", old="available", new="retired", currency=None,
                      source_url="https://support.google.com/flow/answer/16526234", change="model_retired", note="Veo 3.1 Fast/Quality retired in Flow")]
    json.dump({"entries": entries + announced}, open(hist_path, "w"), indent=1, ensure_ascii=False)

hist_path = os.path.join(ROOT, "data", "history.json")
if os.path.exists(hist_path):
    hist = json.load(open(hist_path))
else:
    hist = {"entries": []}
existing = {(e.get("kind"), e.get("tool_id"), e.get("item"), e.get("date"), e.get("change")) for e in hist.get("entries", [])}
for ev in events:
    for d in ev.get("dates", []):
        key = ("event", ev["tool_id"], ev["id"], d.get("date") or ev["date_published"], ev["types"][0])
        if key in existing: continue
        hist.setdefault("entries", []).append(dict(
            date=d.get("date") or ev["date_published"], tool_id=ev["tool_id"], kind="event",
            item=ev["id"], field="event", old=None, new=ev["types"][0], currency=None,
            source_url=d["source_url"], change=ev["types"][0], note=d["label"],
            event_url=ev["url"], alert=ev.get("alert"), checked_at=d.get("checked_at")))
        existing.add(key)

# ---- history: new items and changed values become entries dated by the record's own check date ----
def _val(kind, o):
    if kind == "plan": return ("price", o["price"])
    return (("credits", o["credits"]) if o["credits"] is not None else ("money", o["money"]))
known = {}
for e in hist["entries"]:
    if e.get("kind") in ("plan", "rate") and e.get("change") in ("first_seen", "price_change"):
        known[(e["tool_id"], e["kind"], e["item"])] = e["new"]
for t in tools:
    for kind, items in (("plan", t["plans"]), ("rate", t["rates"])):
        for o in items:
            field, v = _val(kind, o)
            if v is None: continue
            k = (t["id"], kind, o["id"])
            if k not in known:
                hist["entries"].append(dict(date=o["checked_at"], tool_id=t["id"], kind=kind, item=o["id"], field=field, old=None, new=v, currency=o["currency"], source_url=o["source_url"], change="first_seen")); known[k] = v
            elif known[k] != v:
                hist["entries"].append(dict(date=o["checked_at"], tool_id=t["id"], kind=kind, item=o["id"], field=field, old=known[k], new=v, currency=o["currency"], source_url=o["source_url"], change="price_change", note=f"{o.get('name') or o.get('label')}: {field} changed")); known[k] = v
json.dump(clean_obj(hist), open(hist_path, "w"), indent=1, ensure_ascii=False)

# ---- RenderCost AI Price Index (median of each tool's lowest list rate; promo and under-review rows excluded; approximate rows are included and counted) ----
import statistics
# Tools kept out of the video index series: avatar-only APIs, not general text/image-to-video.
INDEX_VIDEO_EXCLUDE = {"hedra"}
INDEX_SERIES = {
    # Hedra only publishes avatar-API rates, so it is not part of the general video series (rule applies on every rebuild, from the 2026-12-15 point on)
    "video_second": ("AI video generators, USD per second of video", lambda t: t["subtype"] == "generator" and t["id"] not in INDEX_VIDEO_EXCLUDE),
    "audio_minute": ("Text to speech, USD per minute of speech", lambda t: True),
    "image": ("Image generators, USD per image", lambda t: True),
    "llm_1m": ("Text / LLM APIs, USD per 1M tokens (75% input / 25% output)", None),  # computed from data/llm.json below
}
def index_point():
    out = {}; detail = {}
    for unit, (label, tf) in INDEX_SERIES.items():
        if tf is None: continue
        per_tool = {}
        for c in costs:
            t = next(x for x in tools if x["id"] == c["tool_id"])
            if c["unit"] != unit or c.get("under_review") or c["currency"] != "USD" or c.get("promo") or not tf(t): continue
            api = c["method"].startswith("api")
            key = (t["id"], api)
            if key not in per_tool or c["value"] < per_tool[key]["value"]:
                per_tool[key] = dict(tool_id=t["id"], tool=t["name"], api=api, approx=bool(c.get("approx")), value=round(c["value"], 6), cost_id=c["id"], label=c["label"], source_url=c["source_url"])
        # one value per tool: its lowest rate across plan and API rows
        best = {}
        for (tid, api), r in per_tool.items():
            if tid not in best or r["value"] < best[tid]["value"]: best[tid] = r
        vals = sorted(r["value"] for r in best.values())
        api_vals = sorted(r["value"] for (tid, api), r in per_tool.items() if api)
        plan_vals = sorted(r["value"] for (tid, api), r in per_tool.items() if not api)
        med = lambda v: (round(statistics.median(v), 6) if v else None)
        out[unit] = dict(label=label, median=med(vals), n=len(vals), min=(vals[0] if vals else None), max=(vals[-1] if vals else None), n_approx=sum(1 for r in best.values() if r["approx"]), published=len(vals) >= 3,
                         api_median=med(api_vals), api_n=len(api_vals), plan_median=med(plan_vals), plan_n=len(plan_vals))
        detail[unit] = sorted(best.values(), key=lambda r: r["value"])
    # Text / LLM: one value per model = 0.75 x input + 0.25 x output (USD per 1M tokens); under-review models excluded
    llm_path = os.path.join(ROOT, "data", "llm.json")
    if os.path.exists(llm_path):
        L = json.load(open(llm_path))
        rows = [dict(tool_id="llm:" + m["id"], tool=m["provider_name"] + " " + m["name"], href=f"/llm/{m['id']}-api-pricing/", api=True, approx=False,
                     value=m["blended_1m"], cost_id=m["id"], label=f"{m['name']} API, 75% input / 25% output", source_url=m["source_url"])
                for m in L["models"] if not m["under_review"]]
        vals = sorted(r["value"] for r in rows); med = (round(statistics.median(vals), 6) if vals else None)
        out["llm_1m"] = dict(label=INDEX_SERIES["llm_1m"][0], median=med, n=len(vals), min=(vals[0] if vals else None), max=(vals[-1] if vals else None), n_approx=0, published=len(vals) >= 3,
                             api_median=med, api_n=len(vals), plan_median=None, plan_n=0)
        detail["llm_1m"] = sorted(rows, key=lambda r: r["value"])
    return out, detail
cur, cur_detail = index_point()
idx_path = os.path.join(ROOT, "data", "index_history.json")
idx = json.load(open(idx_path)) if os.path.exists(idx_path) else {"points": []}
point = dict(date=SITE_CHECKED, series={u: {**{k: v for k, v in d.items() if k != "label"},
    # the three cheapest tools on this date (kept so frozen monthly reports can name them later)
    "cheapest": [dict(tool=r["tool"], value=r["value"], label=r["label"], source_url=r["source_url"]) for r in cur_detail.get(u, [])[:3]]} for u, d in cur.items()})
# History is append-only for past dates. A point may only be rewritten while its date is still TODAY (a same-day rebuild);
# a past point is never replaced, even if SITE_CHECKED in data/seed_tools.py was not bumped (that bug once let the 2026-12-14 data overwrite the 2026-12-06 point).
# To get a new point, bump SITE_CHECKED to the day the data was verified. Set INDEX_HISTORY_REWRITE=<date> to deliberately rewrite one past point.
_today = datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Berlin")).date().isoformat()
_before = {x["date"]: x for x in idx["points"]}
_existing = _before.get(SITE_CHECKED)
if _existing is None:
    idx["points"].append(point)
elif _existing == point:
    pass
elif SITE_CHECKED == _today or os.environ.get("INDEX_HISTORY_REWRITE") == SITE_CHECKED:
    idx["points"] = [x for x in idx["points"] if x["date"] != SITE_CHECKED] + [point]
else:
    print(f"WARNING: index_history point {SITE_CHECKED} already exists and differs from the current data; it is in the past (today is {_today}), so it is kept unchanged. "
          f"Bump SITE_CHECKED in data/seed_tools.py to the date the data was verified to record a new point.")
idx["points"].sort(key=lambda x: x["date"])
_lost = set(_before) - {x["date"] for x in idx["points"]}
if _lost: raise SystemExit(f"index_history would lose points {sorted(_lost)}; refusing")
json.dump(idx, open(idx_path, "w"), indent=1)
json.dump(dict(date=SITE_LAST_CHECKED, series=cur, tools=cur_detail), open(os.path.join(ROOT, "data", "index_current.json"), "w"), indent=1, ensure_ascii=False)
with open(os.path.join(ROOT, "data", "price-index.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["date", "series", "unit", "median_usd", "n_tools", "min_usd", "max_usd", "api_median_usd", "api_n", "plan_median_usd", "plan_n"])
    for pt in idx["points"]:
        for u, d in pt["series"].items():
            w.writerow([pt["date"], INDEX_SERIES[u][0], u, d["median"], d["n"], d["min"], d["max"], d["api_median"], d["api_n"], d["plan_median"], d["plan_n"]])

st = {}
for t in tools: st[t["status"]] = st.get(t["status"], 0) + 1
print(f"OK: {len(tools)} tools ({st}), {len(costs)} computed costs, {len(events)} events, CSV {csv_path}")
