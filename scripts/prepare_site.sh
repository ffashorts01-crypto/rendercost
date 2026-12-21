#!/usr/bin/env bash
# Validate data (fails loudly on bad data), regenerate derived files. Used by CI and ./run.sh.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/fetch_fx.py
python3 scripts/build_llm.py
python3 scripts/build_data.py
python3 data/seed_free.py
python3 data/seed_deals.py
python3 scripts/gen_favicon.py
python3 scripts/gen_og.py
mkdir -p site/public/data
cp -f data/prices.csv site/public/data/prices.csv
cp -f data/price-index.csv site/public/data/price-index.csv
cp -f data/llm-prices.csv site/public/data/llm-prices.csv
