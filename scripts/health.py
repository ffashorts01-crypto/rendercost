#!/usr/bin/env python3
"""Live health check: key pages, TLS, security headers, robots/noindex flag, www->apex redirect.
Usage: python3 scripts/health.py [https://rendercost.com]   env: PUBLIC_INDEXABLE (expected), REQUIRE_HTTP_REDIRECT=1 to make http->https a hard failure.
Writes a markdown report to health_report.md; exit 1 on hard failures."""
import os, re, sys, http.client, ssl, time
from urllib.parse import urlparse

BASE = (sys.argv[1] if len(sys.argv) > 1 else os.environ.get("SITE_URL", "https://rendercost.com")).rstrip("/")
HOST = urlparse(BASE).netloc
INDEXABLE = os.environ.get("PUBLIC_INDEXABLE", "false").lower() == "true"
REQ_HTTP = os.environ.get("REQUIRE_HTTP_REDIRECT", "0") == "1"
PAGES = ["/", "/ai-video/", "/ai-voice/", "/ai-image/", "/ai-video/runway/pricing/", "/ai-video/cost-per-second/",
         "/shutdowns/", "/shutdowns/sora-shutdown/", "/calculators/video-cost/", "/methodology/", "/changes/",
         "/sitemap.xml", "/robots.txt", "/llms.txt", "/data/prices.csv"]
fails, warns, rows = [], [], []

def get(host, path, scheme="https", timeout=25):
    cls = http.client.HTTPSConnection if scheme == "https" else http.client.HTTPConnection
    last = None
    for attempt in range(3):
        try:
            c = cls(host, timeout=timeout, **({"context": ssl.create_default_context()} if scheme == "https" else {}))
            c.request("GET", path, headers={"User-Agent": "RenderCost-health/1.0 (+https://rendercost.com)"})
            r = c.getresponse(); body = r.read().decode("utf-8", "replace"); h = {k.lower(): v for k, v in r.getheaders()}
            return r.status, h, body
        except Exception as e:
            last = e; time.sleep(2)
    return 0, {}, f"ERR {type(last).__name__}: {last}"

for path in PAGES:
    st, h, body = get(HOST, path)
    ok = st == 200
    rows.append(f"| {path} | {st} |")
    if not ok: fails.append(f"{path}: HTTP {st} {body[:120] if st == 0 else ''}"); continue
    if path == "/":
        csp = h.get("content-security-policy", "")
        for name, cond in [("CSP present", bool(csp)), ("CSP frame-ancestors 'none'", "frame-ancestors 'none'" in csp),
                           ("HSTS", "max-age=" in h.get("strict-transport-security", "")),
                           ("X-Content-Type-Options nosniff", h.get("x-content-type-options", "").lower() == "nosniff"),
                           ("Referrer-Policy", bool(h.get("referrer-policy"))), ("Permissions-Policy", bool(h.get("permissions-policy")))]:
            if not cond: fails.append(f"header check failed: {name}")
        robots_meta = re.search(r'name="robots" content="([^"]+)"', body)
        rm = robots_meta.group(1) if robots_meta else ""
        if not INDEXABLE and "noindex" not in rm: fails.append(f"expected noindex on / but robots meta is {rm!r}")
        if INDEXABLE and "noindex" in rm: fails.append("site should be indexable but / has noindex")
        if "<title>RenderCost" not in body: fails.append("home title does not start with RenderCost")
    if path == "/robots.txt":
        blocked = bool(re.search(r"(?m)^Disallow:\s*/\s*$", body))
        if not INDEXABLE and not blocked: fails.append("robots.txt should Disallow: / (not launched)")
        if INDEXABLE and blocked: fails.append("robots.txt blocks everything but site should be public")
    if path == "/data/prices.csv" and body.count("\n") < 20: fails.append("prices.csv suspiciously short")

st, h, _ = get("www." + HOST, "/ai-video/")
loc = h.get("location", "")
if st != 301 or loc != f"{BASE}/ai-video/": fails.append(f"www redirect: got {st} {loc!r}")
st, h, _ = get(HOST, "/", scheme="http")
if st in (301, 302, 307, 308) and h.get("location", "").startswith("https://"): rows.append("| http→https | redirect ok |")
else:
    msg = f"http://{HOST}/ does not redirect to https (got {st}). Enable Cloudflare 'Always Use HTTPS'."
    (fails if REQ_HTTP else warns).append(msg)

out = ["# RenderCost health check", "", f"Base: {BASE}  ·  expected indexable: {INDEXABLE}", "", "| URL | status |", "|---|---|", *rows, ""]
out += [f"**FAIL** {f}" for f in fails] + [f"**WARN** {w}" for w in warns]
open("health_report.md", "w").write("\n".join(out) + "\n")
print("\n".join(out))
sys.exit(1 if fails else 0)
