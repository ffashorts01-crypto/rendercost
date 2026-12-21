#!/usr/bin/env python3
"""Fetch ECB euro reference rates and store USD->EUR / USD->GBP conversion rates in data/fx.json.

Source: https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml (1 EUR = x USD, 1 EUR = y GBP).
USD is the source of truth for every price on the site; these rates only feed the optional
"approximate conversion" display (EUR / GBP). GBP is a cross rate via EUR.
If the fetch or parse fails, the last stored file (and its rate date) is kept and the build continues.
"""
import json, sys, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path

URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml"
OUT = Path(__file__).resolve().parent.parent / "data" / "fx.json"
NS = {"e": "http://www.ecb.int/vocabulary/2002-08-01/eurofxref"}


def fetch():
    req = urllib.request.Request(URL, headers={"User-Agent": "rendercost.com build (price conversion display)"})
    with urllib.request.urlopen(req, timeout=20) as r:
        root = ET.fromstring(r.read())
    day = root.find(".//e:Cube[@time]", NS)
    date = day.get("time")
    rates = {c.get("currency"): float(c.get("rate")) for c in day.findall("e:Cube", NS)}
    usd, gbp = rates["USD"], rates["GBP"]
    if not (0.5 < usd < 3 and 0.3 < gbp < 2):
        raise ValueError(f"implausible ECB rates: USD={usd} GBP={gbp}")
    return {
        "source": "European Central Bank euro foreign exchange reference rates",
        "source_url": URL,
        "rate_date": date,
        "eur_usd": usd,
        "eur_gbp": gbp,
        "usd_eur": round(1 / usd, 6),
        "usd_gbp": round(gbp / usd, 6),
    }


def main():
    old = json.loads(OUT.read_text()) if OUT.exists() else None
    try:
        new = fetch()
    except Exception as e:  # keep the last stored rates and their date
        if old:
            print(f"fetch_fx: ECB fetch failed ({e}); keeping stored rates dated {old['rate_date']}")
            return 0
        print(f"fetch_fx: ECB fetch failed ({e}) and no stored rates exist", file=sys.stderr)
        return 1
    if old and old.get("rate_date", "") > new["rate_date"]:
        print(f"fetch_fx: stored rates ({old['rate_date']}) are newer than fetched ({new['rate_date']}); keeping stored")
        return 0
    if new != old:
        OUT.write_text(json.dumps(new, indent=2) + "\n")
    print(f"fetch_fx: ECB rates dated {new['rate_date']}: 1 USD = {new['usd_eur']} EUR = {new['usd_gbp']} GBP")
    return 0


if __name__ == "__main__":
    sys.exit(main())
