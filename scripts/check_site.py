#!/usr/bin/env python3
"""Static checks on a built site (site/dist): meta, canonical, JSON-LD, internal links, sitemap, noindex flag.
Usage: python3 scripts/check_site.py [dist_dir]   (env: SITE_URL, PUBLIC_INDEXABLE). Exit 1 on any error."""
import json, os, re, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote

ROOT = Path(__file__).resolve().parent.parent
DIST = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "site" / "dist"
SITE = os.environ.get("SITE_URL", "https://rendercost.com").rstrip("/")
INDEXABLE = os.environ.get("PUBLIC_INDEXABLE", "false").lower() == "true"
errors, warnings = [], []

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""; self.in_title = False; self.meta = {}; self.canonical = None
        self.h1 = 0; self.ld = []; self.in_ld = False; self.links = []; self.alts = []; self.imgs = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title": self.in_title = True
        elif tag == "meta":
            k = a.get("name") or a.get("property")
            if k: self.meta[k] = a.get("content", "")
        elif tag == "link":
            if a.get("rel") == "canonical": self.canonical = a.get("href")
            if a.get("rel") == "alternate" and a.get("hreflang"): self.alts.append((a["hreflang"], a.get("href")))
        elif tag == "h1": self.h1 += 1
        elif tag == "script" and a.get("type") == "application/ld+json": self.in_ld = True; self.ld.append("")
        elif tag == "a" and a.get("href") is not None: self.links.append(a)
        elif tag == "img": self.imgs.append(a)
    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
        if tag == "script": self.in_ld = False
    def handle_data(self, d):
        if self.in_title: self.title += d
        if self.in_ld and self.ld: self.ld[-1] += d

# --- Structured-data policy (Google Search Console regressions) ---------------------------------
# We are a price-comparison publisher, not a seller: no Product (merchant listings / product snippets),
# no SoftwareApplication (Google requires ratings we do not have), never ratings or reviews,
# never merchant-only Offer fields. Offers need price + priceCurrency + an https url.
LD_FORBIDDEN_TYPES = {"Product", "ProductGroup", "IndividualProduct", "ProductModel", "SoftwareApplication", "WebApplication",
                      "MobileApplication", "VideoGame", "AggregateRating", "Review", "AggregateOffer"}
LD_FORBIDDEN_FIELDS = {"shippingDetails", "hasMerchantReturnPolicy", "availability", "aggregateRating", "review", "gtin", "gtin13", "sku", "mpn"}
LD_NEED_IMG_DESC = {"Service", "Article", "NewsArticle", "Dataset"}
def ld_problems(o, top=True, trail="$"):
    out = []
    if isinstance(o, list):
        for i, x in enumerate(o): out += ld_problems(x, False, f"{trail}[{i}]")
        return out
    if not isinstance(o, dict): return out
    ts = o.get("@type"); ts = ts if isinstance(ts, list) else [ts] if ts else []
    for t in ts:
        if t in LD_FORBIDDEN_TYPES: out.append(f"JSON-LD forbidden @type {t} at {trail}")
    for k in o:
        if k in LD_FORBIDDEN_FIELDS: out.append(f"JSON-LD forbidden field {k} at {trail}")
    if "Offer" in ts:
        if o.get("price") is None or not o.get("priceCurrency"): out.append(f"JSON-LD Offer without price/priceCurrency at {trail}")
        if not str(o.get("url", "")).startswith("https://"): out.append(f"JSON-LD Offer without https url at {trail}")
    if "brand" in o and not (isinstance(o["brand"], dict) and o["brand"].get("@type") == "Brand"): out.append(f"JSON-LD brand must be a Brand object at {trail}")
    if top and any(t in LD_NEED_IMG_DESC for t in ts):
        if not o.get("image"): out.append(f"JSON-LD {ts[0]} without image")
        if not (o.get("description") or o.get("headline")): out.append(f"JSON-LD {ts[0]} without description")
    if "Service" in ts and not (isinstance(o.get("provider"), dict) and o["provider"].get("@type") == "Organization"): out.append("JSON-LD Service without Organization provider")
    for k, v in o.items():
        if isinstance(v, (dict, list)): out += ld_problems(v, False, f"{trail}.{k}")
    return out

def page_path(f):
    rel = f.relative_to(DIST).as_posix()
    if rel == "index.html": return "/"
    if rel.endswith("/index.html"): return "/" + rel[: -len("index.html")]
    return "/" + rel

def resolve(path):
    path = unquote(path)
    for c in (DIST / path.lstrip("/"), DIST / path.lstrip("/") / "index.html"):
        if c.is_file(): return True
    return False

pages = {}
embed_frames = []
robots_by_path = {}  # every built HTML page, embed widget frames included: path -> robots meta contents
for f in sorted(DIST.rglob("*.html")):
    p = P(); p.feed(f.read_text(encoding="utf-8", errors="replace"))
    if page_path(f).startswith("/embed/w/"):
        # widget frames: minimal documents by design; they must be noindex and are never in the sitemap
        if "noindex" not in p.meta.get("robots", ""): errors.append(f"{page_path(f)}: embed frame must be noindex")
        if "RenderCost" not in f.read_text(encoding="utf-8", errors="replace"): errors.append(f"{page_path(f)}: embed frame lacks the backlink text")
        embed_frames.append(page_path(f))
        robots_by_path[page_path(f)] = [p.meta.get("robots", ""), p.meta.get("googlebot", "")]
        continue
    robots_by_path[page_path(f)] = [p.meta.get("robots", ""), p.meta.get("googlebot", "")]
    pages[page_path(f)] = (f, p)
if len(pages) < 50: errors.append(f"only {len(pages)} html pages found in {DIST} (expected 100+)")

titles, descs = {}, {}
for path, (f, p) in pages.items():
    is404 = f.name == "404.html"
    t = " ".join(p.title.split()); d = p.meta.get("description", "").strip()
    if not t: errors.append(f"{path}: empty <title>")
    elif len(t) > 110: warnings.append(f"{path}: title long ({len(t)})")
    if not is404:
        if not d: errors.append(f"{path}: missing meta description")
        elif len(d) > 320: warnings.append(f"{path}: meta description long ({len(d)})")
        titles.setdefault(t, []).append(path); descs.setdefault(d, []).append(path)
        if p.h1 != 1: errors.append(f"{path}: {p.h1} <h1> (expected 1)")
        want = SITE + path
        if p.canonical != want: errors.append(f"{path}: canonical {p.canonical!r} != {want!r}")
        if not any(h == "x-default" for h, _ in p.alts) or not any(h == "en" for h, _ in p.alts): errors.append(f"{path}: hreflang en/x-default missing")
        for k in ("og:title", "og:description", "og:image", "og:url", "twitter:card"):
            if not p.meta.get(k): errors.append(f"{path}: missing {k}")
        img = p.meta.get("og:image", "")
        if img.startswith(SITE + "/") and not resolve(img[len(SITE):]): errors.append(f"{path}: og:image file not found {img}")
    robots = p.meta.get("robots", "")
    if not INDEXABLE and "noindex" not in robots: errors.append(f"{path}: PUBLIC_INDEXABLE=false but page is not noindex")
    for raw in p.ld:
        try:
            obj = json.loads(raw)
            for o in (obj if isinstance(obj, list) else [obj]):
                if "@context" not in o or "@type" not in o: errors.append(f"{path}: JSON-LD without @context/@type")
                errors.extend(f"{path}: {m}" for m in ld_problems(o))
        except Exception as e:
            errors.append(f"{path}: invalid JSON-LD ({e})")
    if not is404 and not p.ld: errors.append(f"{path}: no JSON-LD")
    for a in p.links:
        href = a["href"].strip()
        if not href or href.startswith(("mailto:", "tel:", "javascript:")): 
            if href.startswith("javascript:"): errors.append(f"{path}: javascript: link")
            continue
        if href.startswith("//"): errors.append(f"{path}: protocol-relative or empty link {href!r}"); continue
        u = urlparse(href)
        if u.scheme in ("http", "https"):
            if u.netloc == urlparse(SITE).netloc:
                if not resolve(u.path or "/"): errors.append(f"{path}: broken absolute internal link {href}")
            else:
                rel = a.get("rel", "")
                if a.get("target") == "_blank" and "noopener" not in rel: errors.append(f"{path}: target=_blank without noopener -> {href}")
            continue
        if u.path == "" and u.fragment: continue
        tgt = u.path if u.path.startswith("/") else os.path.normpath(os.path.join(path, u.path)).replace("\\", "/")
        if not resolve(tgt): errors.append(f"{path}: broken internal link {href}")
        if "sponsored" in a.get("rel", "") and not {"nofollow", "noopener"} <= set(a["rel"].split()): errors.append(f"{path}: sponsored link must be nofollow noopener")
    for im in p.imgs:
        if "alt" not in im: errors.append(f"{path}: <img> without alt")
        if "width" not in im or "height" not in im: warnings.append(f"{path}: <img> without width/height (CLS)")

for t, ps in titles.items():
    if len(ps) > 1: errors.append(f"duplicate title {t!r}: {ps[:4]}")
for d, ps in descs.items():
    if len(ps) > 1: errors.append(f"duplicate meta description on {ps[:4]}")

# sitemap
sm = DIST / "sitemap.xml"
if not sm.is_file(): errors.append("sitemap.xml missing")
else:
    index_locs = re.findall(r"<loc>([^<]+)</loc>", sm.read_text())
    n = 0
    for loc in index_locs:
        if not loc.startswith(SITE + "/"): errors.append(f"sitemap index url outside SITE_URL: {loc}"); continue
        sub = DIST / loc[len(SITE) + 1:]
        if not sub.is_file(): errors.append(f"sitemap file missing: {loc}"); continue
        for u in re.findall(r"<loc>([^<]+)</loc>", sub.read_text()):
            n += 1
            if not u.startswith(SITE + "/"): errors.append(f"sitemap url outside SITE_URL: {u}"); continue
            pp = urlparse(u).path
            if pp not in pages: errors.append(f"sitemap url without page: {u}")
            elif INDEXABLE and "noindex" in pages[pp][1].meta.get("robots", ""): errors.append(f"sitemap lists a noindex page: {u}")
        if "<lastmod>" not in sub.read_text(): errors.append(f"{loc}: no lastmod")
    print(f"sitemap: {len(index_locs)} files, {n} urls")

# every indexable page must be in the sitemap and every sitemap-less page must be noindex (thin/missing pages)
if INDEXABLE and sm.is_file():
    in_sitemap = set()
    for loc in re.findall(r"<loc>([^<]+)</loc>", sm.read_text()):
        sub = DIST / loc[len(SITE) + 1:]
        if sub.is_file(): in_sitemap |= {urlparse(u).path for u in re.findall(r"<loc>([^<]+)</loc>", sub.read_text())}
    for path, (f, p) in pages.items():
        if f.name == "404.html": continue
        noidx = "noindex" in p.meta.get("robots", "")
        if path in in_sitemap and noidx: errors.append(f"{path}: in sitemap but noindex")
        if path not in in_sitemap and not noidx: errors.append(f"{path}: indexable but missing from sitemap (thin page should be noindex)")
    print(f"indexable pages: {len([1 for pth,(f,p) in pages.items() if 'noindex' not in p.meta.get('robots','') and f.name!='404.html'])}, noindex pages: {len([1 for pth,(f,p) in pages.items() if 'noindex' in p.meta.get('robots','')])}")

# Regression guard: no URL in any built sitemap may point to a page that renders noindex (robots or googlebot meta),
# including embed widget frames (/embed/w/*), which the per-page loop above skips. Only runs when the build is
# indexable; with PUBLIC_INDEXABLE=false every page is noindex by design.
if INDEXABLE:
    sm_files = [DIST / "sitemap.xml"] + sorted((DIST / "sitemaps").glob("*.xml"))
    checked = 0
    for smf in sm_files:
        if not smf.is_file(): continue
        txt = smf.read_text()
        if "<sitemapindex" in txt: continue
        for u in re.findall(r"<loc>([^<]+)</loc>", txt):
            checked += 1
            path = unquote(urlparse(u).path)
            if path.endswith("/index.html"): path = path[: -len("index.html")]
            cands = [path] if path in robots_by_path else [path + "index.html", path.rstrip("/") + "/index.html", path.rstrip("/")]
            hit = next((c for c in cands if c in robots_by_path), None)
            if hit is None:
                errors.append(f"sitemap {smf.name} lists {u}, which is not a built HTML page")
            elif any("noindex" in r.lower() for r in robots_by_path[hit]):
                errors.append(f"sitemap {smf.name} lists a noindex page: {u}")
            if urlparse(u).query:
                errors.append(f"sitemap {smf.name} lists a URL with a query string: {u}")
    print(f"sitemap noindex guard: {checked} sitemap urls checked against {len(robots_by_path)} built pages ({len(embed_frames)} embed frames)")

rb = DIST / "robots.txt"
if not rb.is_file(): errors.append("robots.txt missing")
else:
    r = rb.read_text()
    if not INDEXABLE and not re.search(r"(?m)^Disallow:\s*/\s*$", r): errors.append("PUBLIC_INDEXABLE=false but robots.txt lacks 'Disallow: /'")
    if INDEXABLE and re.search(r"(?m)^Disallow:\s*/\s*$", r): errors.append("PUBLIC_INDEXABLE=true but robots.txt blocks everything")
    if f"Sitemap: {SITE}/sitemap.xml" not in r: errors.append("robots.txt sitemap line wrong")
for need in ("_headers", "llms.txt", "404.html", "data/prices.csv", "favicon.ico"):
    if not (DIST / need).is_file(): errors.append(f"missing {need}")
for f in DIST.rglob("*"):
    if f.is_file() and f.suffix in (".html", ".txt", ".xml", ".csv") and re.search("(?<!RenderCost )(?<!the )AI Price Index|example-ai-pricing", f.read_text(errors="ignore")):
        errors.append(f"old brand string in {f.relative_to(DIST)}")


# ambiguous figures must stay out of the open CSV and be labeled on the tool page
try:
    allc = json.load(open(ROOT / "data" / "costs.json"))["costs"]; csvt = (DIST / "data" / "prices.csv").read_text()
    for c in allc:
        if c.get("under_review"):
            if f"{c['tool_id']},{c['tool_id'].title()}" in csvt and f",{c['id']}," in csvt: errors.append(f"under_review cost {c['id']} leaked into prices.csv")
    tj = json.load(open(ROOT / "data" / "tools.json"))["tools"]
    for t in tj:
        if t.get("under_review"):
            fp = DIST / ("ai-" + t["category"]) / t["id"] / "pricing" / "index.html"
            if fp.is_file() and "under review" not in fp.read_text().lower(): errors.append(f"{t['id']}: under_review tool page lacks 'under review' label")
except Exception as e:
    errors.append(f"under_review check failed: {e}")



# ---- SEO recovery guards: redirects (_redirects), noindex/redirected URLs out of the sitemap, internal links not pointing at redirected URLs ----
try:
    red = {}
    rf = DIST / "_redirects"
    if not rf.is_file(): errors.append("_redirects missing from build")
    else:
        for ln in rf.read_text().splitlines():
            ln = ln.strip()
            if not ln or ln.startswith("#"): continue
            parts = ln.split()
            if len(parts) >= 2: red[parts[0]] = (parts[1], parts[2] if len(parts) > 2 else "301")
    for src, (dst, code) in red.items():
        if code != "301": errors.append(f"_redirects: {src} uses {code}, expected 301")
        tgt = dst.split("#")[0]
        if tgt in red: errors.append(f"_redirects: {src} -> {dst} is a redirect chain")
        tf = DIST / tgt.strip("/") / "index.html" if tgt != "/" else DIST / "index.html"
        if not tf.is_file(): errors.append(f"_redirects: target {dst} of {src} is not a built page")
        elif "noindex" in tf.read_text(errors="ignore").split("</head>")[0]: errors.append(f"_redirects: target {dst} of {src} is noindex")
        sf = DIST / src.strip("/") / "index.html"
        if sf.is_file() and INDEXABLE and "noindex" not in sf.read_text(errors="ignore").split("</head>")[0]:
            errors.append(f"{src}: redirected URL is still indexable (should be noindex)")
    sm_paths = set()
    for smf in sorted((DIST / "sitemaps").glob("*.xml")):
        sm_paths |= {urlparse(u).path for u in re.findall(r"<loc>([^<]+)</loc>", smf.read_text())}
    for src in red:
        if src in sm_paths: errors.append(f"sitemap lists redirected URL {src}")
    keep = json.load(open(ROOT / "data" / "seo_keep.json"))
    exp = dict(keep.get("redirects", {}))
    _tj = {t["id"]: t for t in json.load(open(ROOT / "data" / "tools.json"))["tools"]}
    _cs = {"video": "ai-video", "voice": "ai-voice", "image": "ai-image", "music": "ai-music", "stt": "speech-to-text", "coding": "ai-coding", "3d": "ai-3d"}
    for e in json.load(open(ROOT / "data" / "free_plans.json"))["entries"]:
        if e.get("page") and e["id"] in _tj:
            c = _cs[_tj[e["id"]]["category"]]
            exp[f"/{c}/{e['id']}/free-plan/"] = f"/{c}/{e['id']}/pricing/#free-plan"
    _merged = {"higgsfield-raises-ultra-9000-annual-price-december-2026", "higgsfield-cuts-ultra-9000-annual-price-december-2026", "higgsfield-ultra-9000-annual-back-to-119-december-2026", "higgsfield-ultra-9000-annual-back-to-115-december-2026", "higgsfield-ultra-9000-annual-up-to-119-again-late-december-2026"}
    for s_ in sorted(_merged):
        exp[f"/news/{s_}/"] = "/news/higgsfield-ultra-9000-annual-price-history-december-2026/"
    exp["/contact/"] = "/about/#contact"
    for src, dst in exp.items():
        if src not in red: errors.append(f"_redirects: expected redirect {src} -> {dst} missing")
        elif red[src][0] != dst: errors.append(f"_redirects: {src} -> {red[src][0]}, expected {dst}")
    if INDEXABLE:
        vs_pages = [pth for pth in pages if "-vs-" in pth and not pth.startswith("/llm/") and pth != "/calculators/plan-vs-api/"]
        alt_pages = [pth for pth in pages if pth.endswith("-alternatives/")]
        for kind, lst, key in (("vs", vs_pages, "keep_vs"), ("alternatives", alt_pages, "keep_alternatives")):
            kept = set(keep.get(key, []))
            slug = (lambda pth: pth.strip("/").split("/")[-1]) if kind == "vs" else (lambda pth: pth.strip("/").split("/")[-1][: -len("-alternatives")])
            missing = kept - {slug(p_) for p_ in lst}
            if missing: errors.append(f"seo_keep.json {key}: unknown entries {sorted(missing)}")
            nk = 0
            for pth in lst:
                noidx = "noindex" in pages[pth][1].meta.get("robots", "")
                if slug(pth) in kept:
                    nk += 1
                    if noidx: errors.append(f"{pth}: kept {kind} page is noindex")
                    if pth not in sm_paths: errors.append(f"{pth}: kept {kind} page missing from sitemap")
                else:
                    if not noidx: errors.append(f"{pth}: {kind} page not in keep list but indexable")
                    if pth in sm_paths: errors.append(f"{pth}: {kind} page not in keep list but in sitemap")
            print(f"seo keep list: {kind}: {nk} kept indexable, {len(lst) - nk} noindex")
    bad_links = 0
    for pth, (f_, p_) in pages.items():
        if pth in red: continue
        for a in p_.links:
            h = (a.get("href") or "").strip()
            if h.startswith("/"):
                hp = urlparse(h).path
                if hp in red:
                    bad_links += 1
                    if bad_links <= 10: errors.append(f"{pth}: internal link to redirected URL {h} (link to {red[hp][0]} instead)")
    if bad_links > 10: errors.append(f"{bad_links} internal links to redirected URLs in total")
    print(f"redirect guard: {len(red)} redirects checked")
except Exception as e:
    errors.append(f"redirect guard failed: {type(e).__name__}: {e}")

# ---- News section (data/news.json -> /news/, /news/{slug}/, /news/feed.xml) ----------------------------------------------
import datetime as _dt
try:
    news = json.load(open(ROOT / "data" / "news.json"))["posts"]
    NEWS_CATS = {"price_increase", "price_decrease", "new_model", "new_plan", "promo", "plan_removed", "upcoming_change", "shutdown"}
    tj_ = json.load(open(ROOT / "data" / "tools.json"))["tools"]; llm_ = json.load(open(ROOT / "data" / "llm.json"))
    known_ids = {t["id"] for t in tj_} | {p["id"] for p in llm_["providers"]} | {m["id"] for m in llm_["models"]}
    CAT_SLUG = {"video": "ai-video", "voice": "ai-voice", "image": "ai-image", "music": "ai-music", "stt": "speech-to-text", "coding": "ai-coding", "3d": "ai-3d"}
    today = _dt.date.today().isoformat(); slugs = set()
    if not news: errors.append("news: data/news.json has no posts")
    for n in news:
        s = n.get("slug", "?"); w = f"news/{s}"
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", s): errors.append(f"{w}: bad slug")
        if s in slugs: errors.append(f"{w}: duplicate slug")
        slugs.add(s)
        for k in ("date", "checked_at"):
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(n.get(k, ""))): errors.append(f"{w}: {k} must be YYYY-MM-DD")
        if n.get("date") and n.get("checked_at") and (n["checked_at"] < n["date"] or n["checked_at"] > today): errors.append(f"{w}: checked_at {n['checked_at']} must be between date {n['date']} and today")
        if n.get("category") not in NEWS_CATS: errors.append(f"{w}: unknown category {n.get('category')!r}")
        if not n.get("headline") or len(n["headline"]) > 110: errors.append(f"{w}: headline missing or over 110 chars")
        if not n.get("summary") or len(n["summary"]) > 320: errors.append(f"{w}: summary missing or over 320 chars")
        words = len(re.findall(r"\S+", " ".join([n.get("summary", ""), *n.get("body", []), n.get("impact", "")])))
        if not 150 <= words <= 400: errors.append(f"{w}: {words} words in summary+body+impact (need 150-400)")
        if not n.get("tools"): errors.append(f"{w}: tools is empty")
        for t in n.get("tools", []):
            if t not in known_ids: errors.append(f"{w}: unknown tool/provider/model id {t!r}")
        if not n.get("changes") or any(not c.get("item") or not c.get("old") or not c.get("new") for c in n["changes"]): errors.append(f"{w}: changes need item, old and new")
        if not n.get("sources"): errors.append(f"{w}: no source")
        for so in n.get("sources", []):
            if not so.get("url", "").startswith("https://") or not so.get("label"): errors.append(f"{w}: source needs https url and label")
            if re.search(r"[?&](ref|aff|utm_|via)", so.get("url", "")): errors.append(f"{w}: source url must not carry affiliate or tracking params")
        for r in n.get("related", []):
            if not r.get("href", "").startswith("/") or not r.get("name"): errors.append(f"{w}: related link needs a site path and a name")
        blob = json.dumps(n).lower()
        if re.search(r"heygen[^\"]{0,80}(affiliate|referral|partner link)", blob): errors.append(f"{w}: no HeyGen affiliate wording")
        if not n.get("alt"): warnings.append(f"{w}: no cheapest-alternatives block")
        pth = f"/news/{s}/"
        if pth not in pages: errors.append(f"{pth}: page missing from build"); continue
        f_, p_ = pages[pth]; html_ = f_.read_text(encoding="utf-8", errors="replace")
        types = set()
        for raw in p_.ld:
            o = json.loads(raw)
            for x in (o if isinstance(o, list) else [o]): types.add(x.get("@type"))
        for need in ("NewsArticle", "BreadcrumbList"):
            if need not in types: errors.append(f"{pth}: JSON-LD {need} missing")
        if "Checked " + n["checked_at"] not in " ".join(html_.split()): errors.append(f"{pth}: check date not shown")
        for so in n["sources"]:
            if so["url"] not in html_: errors.append(f"{pth}: source link {so['url']} not rendered")
        if "Latest news" in html_: errors.append(f"{pth}: unexpected Latest news block")
    if "/news/" not in pages: errors.append("/news/ hub missing")
    else:
        hub_html = pages["/news/"][0].read_text(encoding="utf-8", errors="replace")
        _nin = set(json.load(open(ROOT / "data" / "seo_keep.json")).get("noindex_news", []))
        sm_paths_all = set()
        for smf in sorted((DIST / "sitemaps").glob("*.xml")):
            sm_paths_all |= {urlparse(u).path for u in re.findall(r"<loc>([^<]+)</loc>", smf.read_text())}
        for s in slugs:
            if s in _nin:
                if f"/news/{s}/" in hub_html: errors.append(f"/news/: noindexed minor post {s} is listed on the news index")
                continue
            if f"/news/{s}/" not in hub_html and not (s in _merged and "/news/higgsfield-ultra-9000-annual-price-history-december-2026/" in hub_html): errors.append(f"/news/: post {s} not linked")
        # noindexed minor posts: page is noindex and not in any sitemap; kept posts stay indexable
        for s in slugs:
            pth_ = f"/news/{s}/"
            if pth_ not in pages or s in _merged: continue
            ni_ = "noindex" in pages[pth_][1].meta.get("robots", "")
            if s in _nin and INDEXABLE and not ni_: errors.append(f"{pth_}: listed in seo_keep.json noindex_news but indexable")
            if s in _nin and pth_ in sm_paths_all: errors.append(f"{pth_}: noindexed news post is in the sitemap")
            if s not in _nin and INDEXABLE and ni_: errors.append(f"{pth_}: news post is noindex but not in seo_keep.json noindex_news")
        unknown_ = _nin - set(slugs)
        if unknown_: errors.append(f"seo_keep.json noindex_news: unknown slugs {sorted(unknown_)}")
        print(f"news noindex list: {len(_nin)} minor posts noindex")
    feed = DIST / "news" / "feed.xml"
    if not feed.is_file(): errors.append("news/feed.xml missing")
    else:
        ft = feed.read_text()
        if not ft.startswith("<?xml") or "<feed" not in ft: errors.append("news/feed.xml is not an Atom feed")
        newest_40 = [p["slug"] for p in sorted(sorted(news, key=lambda x: x["slug"]), key=lambda x: x["date"], reverse=True)[:40]]
        for s in newest_40:
            if s in _nin:
                if f"/news/{s}/" in ft: errors.append(f"news/feed.xml: noindexed minor post {s} is in the feed")
                continue
            if f"/news/{s}/" not in ft and s not in _merged: errors.append(f"news/feed.xml: post {s} missing")
    if news:
        newest = sorted(news, key=lambda n: (n["date"], n["slug"]), reverse=True)[0]
        if f"/news/{newest['slug']}/" not in pages["/"][0].read_text(encoding="utf-8", errors="replace"): errors.append("homepage does not link the newest news post")
        if not any(a.get("href") == "/news/" for a in pages["/"][1].links): errors.append("homepage lacks a /news/ link (nav)")
        # every affected tool / provider / model pricing page links its newest post under "Latest news"
        for tid in {t for n in news for t in n["tools"]}:
            posts_ = sorted([n for n in news if tid in n["tools"] and n["slug"] not in _nin], key=lambda n: (n["date"], n["slug"]), reverse=True)
            if not posts_: continue
            tool = next((t for t in tj_ if t["id"] == tid), None)
            if tool: pp = f"/{CAT_SLUG[tool['category']]}/{tid}/pricing/"
            elif any(p["id"] == tid for p in llm_["providers"]): pp = f"/llm/{tid}/pricing/"
            else: pp = f"/llm/{tid}-api-pricing/"
            if pp not in pages: errors.append(f"news: pricing page {pp} for {tid} not found"); continue
            if f"/news/{posts_[0]['slug']}/" not in pages[pp][0].read_text(encoding="utf-8", errors="replace"): errors.append(f"{pp}: no Latest news link to /news/{posts_[0]['slug']}/")
    print(f"news: {len(news)} posts checked")
except Exception as e:
    errors.append(f"news check failed: {type(e).__name__}: {e}")

print(f"pages: {len(pages)}  errors: {len(errors)}  warnings: {len(warnings)}")
for w in warnings[:15]: print("WARN", w)
for e in errors[:60]: print("ERROR", e)
sys.exit(1 if errors else 0)
