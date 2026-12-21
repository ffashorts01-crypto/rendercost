#!/usr/bin/env python3
"""Validate data/seed_llm.py and write data/llm.json + data/llm-prices.csv. Fails loudly on bad data.
All derived numbers are arithmetic on official per-1M-token prices; formulas are stored next to the values."""
import csv, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "data"))
import seed_llm as S

errors = []
def err(m): errors.append(m)

TASKS = {
    "words_1k": dict(label="Write 1,000 words from a 200-word brief", input_words=200, output_words=1000,
                     formula="(200 words ÷ words-per-token × input price + 1,000 words ÷ words-per-token × output price) ÷ 1,000,000"),
    "mix_1m": dict(label="1M tokens, 75% input / 25% output", input_tokens=750_000, output_tokens=250_000,
                   formula="0.75 × input price + 0.25 × output price (prices per 1M tokens)"),
    "chatbot_10k": dict(label="Chatbot: 10,000 messages a month, 1,500 input + 300 output tokens each", messages=10_000, input_tokens=1500, output_tokens=300,
                        formula="10,000 × (1,500 × input price + 300 × output price) ÷ 1,000,000"),
}

prov = {p["id"]: p for p in S.PROVIDERS}
ids = set()
for p in S.PROVIDERS:
    for s in p["sources"]:
        if not s["url"].startswith("https://"): err(f"{p['id']}: bad source url")
    for pl in p["plans"]:
        if pl["price"] is not None and not (pl["source_url"] and pl["evidence"]): err(f"{p['id']}/{pl['id']}: plan price without source/evidence")
        if pl["under_review"] and not pl["review_reason"]: err(f"{p['id']}/{pl['id']}: under review without reason")
        if pl["price"] is not None and pl["price"] < 0: err(f"{p['id']}/{pl['id']}: negative price")
for m in S.MODELS:
    if m["id"] in ids: err(f"duplicate model id {m['id']}")
    ids.add(m["id"])
    if m["provider"] not in prov: err(f"{m['id']}: unknown provider")
    if not (m["source_url"] and m["evidence"] and m["checked_at"]): err(f"{m['id']}: missing source/evidence/date")
    for k in ("input", "output"):
        if m[k] is None or not (0 < m[k] < 1000): err(f"{m['id']}: implausible {k} price {m[k]}")
    if m["under_review"] and not m["review_reason"]: err(f"{m['id']}: under review without reason")
    for k in ("cached_input", "batch_input", "batch_output"):
        if m[k] is not None and m[k] > m["input" if k != "batch_output" else "output"]: err(f"{m['id']}: {k} above list price")
    if m["context"] is not None and not m["context_evidence"]: err(f"{m['id']}: context without evidence")
if errors:
    print("LLM DATA ERRORS:\n  " + "\n  ".join(errors)); sys.exit(1)

def wpt(m):
    w = prov[m["provider"]].get("words_per_token") or S.WORDS_PER_TOKEN_DEFAULT
    return w
models = []
for m in S.MODELS:
    w = wpt(m)["value"]
    d = dict(m)
    d["words_per_token"] = w
    d["words_per_token_source"] = wpt(m)["source_url"]
    d["blended_1m"] = round(0.75 * m["input"] + 0.25 * m["output"], 6)
    d["cost_1k_words"] = round((200 / w * m["input"] + 1000 / w * m["output"]) / 1e6, 6)
    d["cost_chatbot_10k"] = round(10_000 * (1500 * m["input"] + 300 * m["output"]) / 1e6, 4)
    d["provider_name"] = prov[m["provider"]]["name"]
    models.append(d)
providers = []
for p in S.PROVIDERS:
    q = {k: v for k, v in p.items()}
    q["model_ids"] = [m["id"] for m in models if m["provider"] == p["id"]]
    providers.append(q)
checked = max([m["checked_at"] for m in models] + [pl["checked_at"] for p in S.PROVIDERS for pl in p["plans"]])
out = dict(meta=dict(checked_at=checked, tasks=TASKS, words_per_token_default=S.WORDS_PER_TOKEN_DEFAULT,
                     blended_mix="75% input / 25% output"), providers=providers, models=models)
json.dump(out, open(os.path.join(ROOT, "data", "llm.json"), "w"), indent=1, ensure_ascii=False)
with open(os.path.join(ROOT, "data", "llm-prices.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["provider", "model", "api_id", "input_usd_per_1m", "output_usd_per_1m", "cached_input_usd_per_1m", "batch_input_usd_per_1m", "batch_output_usd_per_1m",
                "batch_discount_pct", "context_tokens", "price_tier", "blended_usd_per_1m_75in_25out", "usd_per_1000_words_written", "words_per_token_used", "source_url", "checked_at"])
    for m in models:
        if m["under_review"]: continue  # under-review figures are never exported
        w.writerow([m["provider_name"], m["name"], m["api_id"] or "", m["input"], m["output"], m["cached_input"] if m["cached_input"] is not None else "", m["batch_input"] if m["batch_input"] is not None else "",
                    m["batch_output"] if m["batch_output"] is not None else "", m["batch_discount_pct"] or "", m["context"] or "", m["tier"] or "", m["blended_1m"], m["cost_1k_words"], m["words_per_token"], m["source_url"], m["checked_at"]])
n_rev = sum(1 for m in models if m["under_review"]) + sum(1 for p in providers for pl in p["plans"] if pl["under_review"])
print(f"LLM OK: {len(providers)} providers, {len(models)} models, {sum(len(p['plans']) for p in providers)} consumer plans, {n_rev} under review")
