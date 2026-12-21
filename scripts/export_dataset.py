#!/usr/bin/env python3
"""Export the RenderCost open dataset (CC BY 4.0) as CSV files.

Reads only the site's data files (data/tools.json, data/costs.json, data/history.json,
data/llm.json) and writes:
  rendercost_plans_prices.csv        one row per subscription plan, per pay-as-you-go/API unit
                                     rate, and per LLM provider subscription plan
  rendercost_unit_costs.csv          one row per computed cost per unit of output (as on the site)
  rendercost_price_change_history.csv the price-change log (history.json), one row per entry

Only factual fields are exported (prices, units, dates, source URLs). Vendor marketing text,
page quotes ("evidence"), free-text notes and affiliate data are not copied.
Nothing is estimated here: every number comes from the data files as stored.

Usage: python3 scripts/export_dataset.py [--out DIR]
Default output: /workspace/rendercost-dataset
"""
import argparse, csv, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")
SITE = "https://rendercost.com"
CAT_PATH = {"video": "ai-video", "voice": "ai-voice", "image": "ai-image", "music": "ai-music",
            "stt": "speech-to-text", "coding": "ai-coding", "3d": "ai-3d"}

PLAN_COLS = ["record_type", "tool_id", "tool", "category", "categories", "subtype", "item_id", "plan",
             "billing_period", "price_usd", "price_basis", "currency", "list_price_usd",
             "promotional_price_usd", "promo_ends", "included_units", "included_unit_type",
             "unit_price_usd", "unit_price_per", "cost_id", "cost_label", "cost_per_unit_usd",
             "cost_unit", "cost_per_minute_usd", "included_output_units", "included_output_unit_type",
             "cost_method", "cost_is_approximate", "cost_is_promotional", "under_review",
             "source_url", "checked_date", "rendercost_url"]
COST_COLS = ["tool_id", "tool", "category", "cost_id", "label", "unit", "cost_per_unit_usd",
             "cost_per_minute_usd", "currency", "method", "plan_id", "plan_name", "plan_billing",
             "rate_id", "included_output_units", "included_output_unit_type", "is_approximate",
             "is_promotional", "is_headline", "under_review", "formula", "source_url",
             "checked_date", "rendercost_url"]
HIST_COLS = ["date", "tool_id", "tool", "category", "change_type", "item_kind", "item_id", "item_name",
             "field", "old_value", "new_value", "currency", "description", "status", "source_url",
             "checked_date", "rendercost_url"]

CHANGE_LABEL = {"first_seen": "First recorded", "price_change": "Price changed",
                "promo_ends": "Promotion ends", "announced": "Announced price change",
                "model_retired": "Model retired", "service_shutdown": "Service shutdown",
                "acquisition_merger": "Acquisition or merger", "feature_removed": "Feature removed"}
# Price-change pages built by the site from history entries (site/src/lib/news.ts).
CHANGE_PAGES = {("elevenlabs", "starter_m", "promo_ends"): "/changes/elevenlabs-1-dollar-first-month-offer-ends-dec-15/",
                ("flux-bfl", "f31fast_1k", "promo_ends"): "/changes/flux-3-1-fast-50-percent-discount-ends-dec-17/",
                ("google-tts", "gem38tts", "announced"): "/changes/gemini-3-8-flash-tts-price-doubles-jan-1-2027/"}


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def num(v):
    """Format numbers without float noise; blank for None."""
    if v is None or v == "":
        return ""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        s = f"{v:.6f}".rstrip("0").rstrip(".")
        return "0" if s in ("-0", "") else s
    return str(v)


def yn(v):
    return "true" if v else "false"


def tool_url(t):
    return f"{SITE}/{CAT_PATH[t['category']]}/{t['id']}/pricing/"


def included_output(c):
    if c.get("minutes_included") is not None:
        u = "minutes" if c["unit"] in ("video_minute", "audio_minute", "music_minute") else c["unit"]
        return c["minutes_included"], u
    if c.get("images_included") is not None:
        return c["images_included"], {"song": "songs", "model_3d": "models", "image": "images", "audio_hour": "hours"}.get(c["unit"], c["unit"])
    if c.get("seconds_per") is not None:
        return c["seconds_per"], "seconds"
    return None, None


def pick_cost(costs):
    """Representative unit cost for a plan row: the only linked cost, or the headline one."""
    if len(costs) == 1:
        return costs[0]
    heads = [c for c in costs if c.get("headline")]
    return heads[0] if len(heads) == 1 else None


def build_plans(tools, costs, llm):
    by_plan, by_rate = {}, {}
    for c in costs:
        if c.get("plan"):
            by_plan.setdefault((c["tool_id"], c["plan"]), []).append(c)
        elif c.get("rate"):
            by_rate.setdefault((c["tool_id"], c["rate"]), []).append(c)
    rows = []
    for t in tools["tools"]:
        promos = {p["rate"]: p for p in t.get("promos", [])}
        base = {"tool_id": t["id"], "tool": t["name"], "category": t["category"],
                "categories": ";".join(t.get("categories") or [t["category"]]), "subtype": t.get("subtype", ""),
                "rendercost_url": tool_url(t)}
        for p in t["plans"]:
            basis = {"monthly": "per_month", "annual": "per_month_billed_annually", "trial": "trial",
                     "unclear": "billing_period_unclear"}.get(p["billing"], p["billing"])
            r = dict(base, record_type="plan", item_id=p["id"], plan=p["name"], billing_period=p["billing"],
                     price_usd=num(p["price"]), price_basis=basis, currency=p["currency"],
                     list_price_usd=num(p.get("list_price")), promotional_price_usd=num(p.get("promo_price")),
                     promo_ends=p.get("promo_ends") or "", included_units=num(p.get("credits_per_month")),
                     included_unit_type=(p.get("credit_unit") or "") if p.get("credits_per_month") is not None else "",
                     under_review=yn(p.get("under_review") or t.get("under_review")),
                     source_url=p["source_url"], checked_date=p["checked_at"])
            c = pick_cost(by_plan.get((t["id"], p["id"]), []))
            if c:
                io, iou = included_output(c)
                r.update(cost_id=c["id"], cost_label=c["label"], cost_per_unit_usd=num(c["value"]), cost_unit=c["unit"],
                         cost_per_minute_usd=num(c.get("per_minute")), included_output_units=num(io),
                         included_output_unit_type=iou or "", cost_method=c["method"],
                         cost_is_approximate=yn(c["approx"]), cost_is_promotional=yn(c["promo"]))
            rows.append(r)
        for rt in t["rates"]:
            if rt.get("money") is None:
                continue  # credit-only consumption rates are not prices
            pr = promos.get(rt["id"])
            r = dict(base, record_type="unit_rate", item_id=rt["id"], plan=rt["label"], billing_period="pay_as_you_go",
                     price_basis="per_unit", currency=rt["currency"], unit_price_usd=num(rt["money"]),
                     unit_price_per=rt["per"], promotional_price_usd=num(pr["promo_money"]) if pr else "",
                     promo_ends=(pr.get("ends") or "") if pr else "",
                     under_review=yn(t.get("under_review")), source_url=rt["source_url"], checked_date=rt["checked_at"])
            c = pick_cost(by_rate.get((t["id"], rt["id"]), []))
            if c:
                r.update(cost_id=c["id"], cost_label=c["label"], cost_per_unit_usd=num(c["value"]), cost_unit=c["unit"],
                         cost_per_minute_usd=num(c.get("per_minute")), cost_method=c["method"],
                         cost_is_approximate=yn(c["approx"] or rt.get("approx")), cost_is_promotional=yn(c["promo"]))
            elif rt.get("approx"):
                r["cost_is_approximate"] = "true"
            rows.append(r)
    for prov in llm["providers"]:
        for p in prov.get("plans", []):
            basis = {"monthly": "per_month", "annual": "per_month_billed_annually"}.get(p["billing"], p["billing"])
            if p.get("per"):
                basis = f"per_{p['per']}_per_month" + ("_billed_annually" if p["billing"] == "annual" else "")
            rows.append({"record_type": "llm_subscription_plan", "tool_id": prov["id"], "tool": prov.get("consumer") or prov["name"],
                         "category": "llm", "categories": "llm", "subtype": "chat_subscription", "item_id": p["id"],
                         "plan": p["name"], "billing_period": p["billing"], "price_usd": num(p["price"]),
                         "price_basis": basis, "currency": p["currency"],
                         "promotional_price_usd": num(p.get("promo")), "promo_ends": p.get("promo_ends") or "",
                         "under_review": yn(p.get("under_review")), "source_url": p["source_url"],
                         "checked_date": p["checked_at"], "rendercost_url": f"{SITE}/llm/{prov['id']}/pricing/"})
    return rows


def build_costs(tools, costs):
    tb = {t["id"]: t for t in tools["tools"]}
    rows = []
    for c in costs:
        t = tb[c["tool_id"]]
        io, iou = included_output(c)
        rows.append({"tool_id": t["id"], "tool": t["name"], "category": t["category"], "cost_id": c["id"],
                     "label": c["label"], "unit": c["unit"], "cost_per_unit_usd": num(c["value"]),
                     "cost_per_minute_usd": num(c.get("per_minute")), "currency": c["currency"], "method": c["method"],
                     "plan_id": c.get("plan") or "", "plan_name": c.get("plan_name") or "",
                     "plan_billing": c.get("plan_billing") or "", "rate_id": c.get("rate") or "",
                     "included_output_units": num(io), "included_output_unit_type": iou or "",
                     "is_approximate": yn(c["approx"]), "is_promotional": yn(c["promo"]), "is_headline": yn(c["headline"]),
                     "under_review": yn(c.get("under_review")), "formula": c.get("formula") or "",
                     "source_url": c["source_url"], "checked_date": c["checked_at"], "rendercost_url": tool_url(t)})
    return rows


def build_history(tools, hist, llm):
    tb = {t["id"]: t for t in tools["tools"]}
    for d in tools.get("discontinued", []):
        tb.setdefault(d["id"], {"id": d["id"], "name": d["name"], "category": "", "plans": [], "rates": []})
    prov = {p["id"]: p for p in llm["providers"]}
    rows = []
    for h in hist["entries"]:
        t = tb.get(h["tool_id"])
        name, cat, item_name, item_checked = h["tool_id"], "", "", ""
        if t:
            name, cat = t["name"], t.get("category", "")
            for coll in ("plans", "rates"):
                for x in t.get(coll, []):
                    if x["id"] == h["item"]:
                        item_name, item_checked = x.get("name") or x.get("label") or "", x.get("checked_at", "")
        if h["tool_id"] in prov and not t:
            name, cat = prov[h["tool_id"]]["name"], "llm"
        label = CHANGE_LABEL.get(h["change"], h["change"])
        desc = h.get("note") or f"{label}: {item_name or h['item']} ({h['field']})"
        page = h.get("event_url") or CHANGE_PAGES.get((h["tool_id"], h["item"], h["change"]))
        if page:
            rc = SITE + page
        elif t and t.get("category") in CAT_PATH:
            rc = tool_url(t)
        elif h["tool_id"] in prov:
            rc = f"{SITE}/llm/{h['tool_id']}/pricing/"
        else:
            rc = SITE + "/changes/"
        rows.append({"date": h["date"], "tool_id": h["tool_id"], "tool": name, "category": cat,
                     "change_type": h["change"], "item_kind": h["kind"], "item_id": h["item"], "item_name": item_name,
                     "field": h["field"], "old_value": num(h.get("old")), "new_value": num(h.get("new")),
                     "currency": h.get("currency") or "", "description": desc,
                     "status": "scheduled" if h["date"] > tools["checked_at"] else "recorded",
                     "source_url": h.get("source_url") or "", "checked_date": h.get("checked_at") or item_checked,
                     "rendercost_url": rc})
    rows.sort(key=lambda r: (r["date"], r["tool_id"], r["item_id"]))
    return rows


def write(path, cols, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="raise")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in cols})
    return len(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/workspace/rendercost-dataset")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    tools, costs, hist, llm = load("tools.json"), load("costs.json"), load("history.json"), load("llm.json")
    n1 = write(os.path.join(a.out, "rendercost_plans_prices.csv"), PLAN_COLS, build_plans(tools, costs["costs"], llm))
    n2 = write(os.path.join(a.out, "rendercost_unit_costs.csv"), COST_COLS, build_costs(tools, costs["costs"]))
    # The price-change history is not published for now (owner decision, 2026-12-15):
    # it is written to a separate _unpublished/ subfolder, never next to the published CSVs.
    unpub = os.path.join(a.out, "_unpublished")
    os.makedirs(unpub, exist_ok=True)
    n3 = write(os.path.join(unpub, "rendercost_price_change_history.csv"), HIST_COLS, build_history(tools, hist, llm))
    print(f"plans/prices rows: {n1}\nunit cost rows: {n2}\nhistory rows (unpublished, _unpublished/): {n3}\ndata checked_at: {tools['checked_at']}")


if __name__ == "__main__":
    main()
