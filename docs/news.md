# RenderCost News: how to add a post

News lives at `/news/` (hub, category filter, Atom feed at `/news/feed.xml`) and `/news/{slug}/` (one page per post).
The source of truth is **one file: `data/news.json`**. There is no other place to edit: the hub, post pages, feed, sitemap
(group `news`), homepage block, "Latest news" blocks on tool / LLM provider / LLM model pricing pages, `llms.txt` and the
Open Graph image (`scripts/gen_og.py`, run by `scripts/prepare_site.sh`) are all generated from it.
The older `/changes/` log (events.json, history.json) is a separate page and stays as it is.

## When to add a post (quality bar)
Add a post only for a **significant, verified** change: a price increase or decrease, a new model or plan *with a price*,
a promo or deal of note, a shutdown, a removed plan, or a future dated price change. Never for copy, layout or wording edits.
Several small related changes from one vendor on one day go into **one** post. First verify the change on the vendor's own page
and put it into the site data (seed files, `./run.sh build`) the normal way; the post then quotes those numbers.

**Never invent a number.** Every number in a post must be in the site data (data/*.json, history, events) or on the vendor page
listed in `sources`, read on `checked_at`. Derived numbers (per minute, per image, per 1M tokens) are plain arithmetic on those figures.
No ratings or reviews, no affiliate wording, and never add HeyGen affiliate links.

## Entry format (append to the `posts` array in data/news.json; order does not matter, the site sorts by date)
```json
{
  "slug": "invideo-raises-annual-prices-december-2026",
  "date": "2026-12-15",
  "checked_at": "2026-12-15",
  "tools": ["invideo"],
  "category": "price_increase",
  "headline": "InVideo AI raises annual prices: Plus $24 to $30, Max $60 to $75 per seat",
  "summary": "1-2 sentences with the key numbers (used in the hub, feed and meta description; max 320 chars).",
  "body": ["Paragraph 1: what changed, with old and new numbers and the dates.", "Paragraph 2: related details (unchanged plans, end dates, caveats)."],
  "impact": "What it means in practice: cost per minute of video / per image / per 1M tokens / per hour, with the formula inputs.",
  "changes": [{ "item": "Plus, annual, per seat per month", "old": "$24", "new": "$30" }],
  "alt": [{ "type": "unit", "unit": "video_second", "subtype": "generator", "api": false, "exclude": ["invideo"], "label": "Cheapest AI video generators per minute of video" }],
  "sources": [{ "url": "https://invideo.io/pricing/", "label": "InVideo AI pricing page" }],
  "related": [{ "href": "/deals/", "name": "AI tool deals and promo deadlines" }]
}
```

Fields
- `slug`: lowercase letters, digits, hyphens; shape `vendor-what-happened-month-year`; unique; becomes `/news/{slug}/`.
- `date`: the real day we detected the change (YYYY-MM-DD). `checked_at`: the day the vendor page was read for this post (>= date, not in the future).
- `tools`: ids that must exist in data/tools.json (e.g. `pika`), data/llm.json providers (e.g. `google`, `openai`) or models (e.g. `gpt-6-3-astra`).
  The post is linked as "Latest news" from each of those pricing pages (tool page, LLM provider page, LLM model page) and the first three become chips + "pricing page" links on the post.
- `category`: `price_increase`, `price_decrease`, `new_model`, `new_plan`, `promo`, `plan_removed`, `upcoming_change` (future dated), `shutdown`.
- `headline` (max 110 chars), `summary`, `body` (array of paragraphs), `impact`: **summary + body + impact must total 150-400 words** (enforced by check_site.py).
- `changes`: at least one row, `old` and `new` as display strings ("not listed" for new items).
- `alt`: optional blocks of "cheapest alternatives" computed from current site data at build time. Types:
  - `{"type":"unit","unit":"video_second"|"video_minute"|"image"|"audio_minute"|"audio_hour"|"seat_month"|..., "subtype":"generator"|"editor"|"avatar"|"tts"|"stt"|..., "api":true|false, "exclude":[tool ids], "label":"..."}` (top 3 tools, promo and under-review rows excluded; video_second is shown per minute)
  - `{"type":"llm","kind":"flagship"|"mid"|"small", "exclude":[model ids], "label":"..."}` (ranked by 1M input + 1M output tokens)
  - `{"type":"chat_plan","segment":"consumer"|"business","exclude":[provider ids],"label":"..."}` (cheapest monthly chat plans)
- `sources`: official vendor URLs (https, no tracking or affiliate parameters), at least one. `related`: internal paths that exist after the build (check_site.py fails on broken links).

## Build and check
```
./run.sh build                                 # regenerates data, OG images (news-{slug}.png), pages
PUBLIC_INDEXABLE=true python3 scripts/check_site.py
git checkout -- data/costs.json data/events.json data/index_history.json data/price-index.csv data/tools.json site/public/data/price-index.csv   # revert build-time timestamp churn if only timestamps changed
git add data/news.json site/public/og && git commit -m "News: <headline>" && git pull --rebase && git push
```
check_site.py validates news.json (slug, dates, category, word count, tools exist, sources), the rendered page (NewsArticle + BreadcrumbList JSON-LD,
check date and source links shown), the hub, the Atom feed, the homepage link, and the "Latest news" link on every affected pricing page.
Pushing to main runs deploy.yml, whose IndexNow step submits the new URLs (they are in the `news` sitemap).
