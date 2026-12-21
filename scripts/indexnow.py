#!/usr/bin/env python3
"""IndexNow ping for changed URLs after a deploy. Never fails the deploy (always exits 0).

 - reads site/dist sitemaps (indexable URLs only) and hashes each page's built HTML
 - compares with .indexnow/manifest.json (restored by actions/cache between runs)
 - submits new/changed URLs (and removed ones are not submitted) to the shared IndexNow endpoint plus Bing and Yandex
 - skipped unless PUBLIC_INDEXABLE=true and the host is a real domain
Usage: python3 scripts/indexnow.py [--dry-run] [--all]
"""
import hashlib, json, os, re, sys, urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "site" / "dist"
MANIFEST = ROOT / ".indexnow" / "manifest.json"
UA = "RenderCost-IndexNow/1.0 (+https://rendercost.com/)"
ENDPOINTS = ["https://api.indexnow.org/indexnow", "https://www.bing.com/indexnow", "https://yandex.com/indexnow"]

def urls_from_sitemaps(site):
    out = []
    for sm in sorted((DIST / "sitemaps").glob("*.xml")):
        out += re.findall(r"<loc>([^<]+)</loc>", sm.read_text())
    return sorted(set(out))

def html_for(url, site):
    path = url[len(site):] if url.startswith(site) else "/"
    p = DIST / path.strip("/") / "index.html" if path.strip("/") else DIST / "index.html"
    return p.read_bytes() if p.exists() else b""

def post(endpoint, payload):
    req = urllib.request.Request(endpoint, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": UA}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:  # network trouble must not break a deploy
        return f"error: {e}"

def main():
    dry = "--dry-run" in sys.argv
    site = os.environ.get("SITE_URL", "").rstrip("/")
    key = os.environ.get("INDEXNOW_KEY", "")
    if os.environ.get("PUBLIC_INDEXABLE") != "true" or not site or "localhost" in site or not key:
        print("IndexNow: skipped (site not public or no key)"); return 0
    host = re.sub(r"^https?://", "", site)
    urls = urls_from_sitemaps(site + "/")
    if not urls:
        print("IndexNow: no sitemap URLs found"); return 0
    new = {u: hashlib.sha256(html_for(u, site)).hexdigest() for u in urls}
    old = {}
    if MANIFEST.exists() and "--all" not in sys.argv:
        try: old = json.loads(MANIFEST.read_text())
        except Exception: old = {}
    changed = [u for u in urls if old.get(u) != new[u]]
    print(f"IndexNow: {len(urls)} URLs, {len(changed)} new or changed")
    if changed and not dry:
        payload = {"host": host, "key": key, "keyLocation": f"{site}/{key}.txt", "urlList": changed[:10000]}
        # the key file must be live before pinging (it is, because this step runs after the deploy)
        try:
            kb = urllib.request.urlopen(urllib.request.Request(f"{site}/{key}.txt", headers={"User-Agent": UA}), timeout=15).read().decode().strip()
            if kb != key: print("IndexNow: key file does not match, not pinging"); return 0
        except Exception as e:
            print(f"IndexNow: key file not reachable ({e}), not pinging"); return 0
        results = {ep: post(ep, payload) for ep in ENDPOINTS}
        for ep, st in results.items(): print(f"  {ep} -> {st}")
        if any(s in (200, 202) for s in results.values()):
            MANIFEST.parent.mkdir(exist_ok=True); MANIFEST.write_text(json.dumps(new, indent=0))
        else:
            print("IndexNow: no endpoint accepted the ping; manifest not updated so the next deploy retries")
    elif dry:
        for u in changed[:20]: print("  would ping", u)
    return 0

if __name__ == "__main__":
    sys.exit(main())
