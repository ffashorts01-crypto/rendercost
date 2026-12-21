# RenderCost — local prototype (NOT published)

Global English site comparing the *real* cost of AI video / voice / image tools.
Every number comes from the vendor's own pricing page or official docs, stored with
source URL, the exact quoted wording and the check date.

Chosen domain: `rendercost.com` (set as `SITE_URL`). The domain has not been purchased in this repo, and the site is not deployed. Keep `PUBLIC_INDEXABLE=false` until launch.

## Layout
```
data/seed_tools.py     hand-curated source of truth (plans, unit rates, calc recipes, gotchas, sources) - 41 tools
data/tools.json        generated: tools + plans + rates + sources + gotchas + affiliate flags  (API-ready shape)
data/costs.json        generated: normalized unit costs with formula, assumptions, source, checked_at
data/history.json      price history: first_seen baseline + announced/promo-end events; collector appends
scripts/build_data.py  validates seed (source+evidence required, no zero/negative) and computes costs
scripts/collect.py     refetches curl-able sources, diffs price tokens vs snapshots, BROKEN/CHANGED alerts
scripts/html2text.py   HTML -> text helper
snapshots/raw/         raw pages fetched 2026-12-05 (+ *_webfetch.md for JS pages read via rendered fetch)
snapshots/text/        last accepted text snapshot per source (collector baseline)
snapshots/reports/     one JSON report per collector run
notes/                 owner spec copy (spec_full.txt), alerts.log, status
site/                  Astro static site (reads ../data/*.json at build time)
.github/workflows/     example daily collector job (inactive)
```

## Run
```
./run.sh data                 # rebuild JSON from seed + validate
./run.sh collect              # check all sources; exit 2 if anything changed/broke
./run.sh collect --only pika  # one tool
./run.sh collect --accept pika  # after manual review: accept new snapshot (then edit seed_tools.py)
./run.sh build && ./run.sh serve   # http://127.0.0.1:4321/
```
(first time: `cd site && npm install`)

## Data rules
* No number without `source_url` + `evidence` (quoted vendor text). build_data.py refuses otherwise.
* Unit cost only from vendor-stated conversions. Methods: plan_credits, api_direct, api_credits,
  vendor_stated_minutes/seconds/count, api_direct_vendor_minute, api_direct_time. Formula string stored per row.
* list price, offer price (+end date) and billing period are separate fields.
* Collector never edits data: changes -> pending snapshot + alert -> human edits seed -> rebuild.
  Fetch error / prices vanished -> BROKEN, last good data kept (site never shows zeros).
* Future public API: serve tools.json / costs.json / history.json as-is (stable ids, schema_version).
