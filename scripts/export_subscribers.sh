#!/usr/bin/env bash
# Export price-alert subscribers from Cloudflare D1 to a CSV (no public admin endpoint exists).
# Usage: CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... scripts/export_subscribers.sh [out.csv]
# The token needs "D1: Edit/Read" on the account. Output has personal data: keep it private, do not commit it.
set -euo pipefail
cd "$(dirname "$0")/../site"
OUT="${1:-subscribers-$(date +%Y%m%d-%H%M).csv}"
npx --yes wrangler@4 d1 execute rendercost-subscribers --remote --json \
  --command "SELECT id, email, tools, topics, source_page, consent, consent_version, status, created_at, updated_at, unsub_token FROM subscribers ORDER BY id" \
| python3 -c "
import sys, json, csv
data = json.load(sys.stdin)
rows = data[0]['results']
w = csv.writer(sys.stdout)
cols = ['id','email','tools','topics','source_page','consent','consent_version','status','created_at','updated_at','unsub_token']
w.writerow(cols)
for r in rows: w.writerow([r.get(c, '') for c in cols])
" > "$OUT"
echo "Wrote $OUT ($(($(wc -l < "$OUT") - 1)) subscribers)"
