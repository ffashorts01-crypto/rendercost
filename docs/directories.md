# Where to list rendercost.com (research only, nothing submitted)

Researched 2026-12-15. **No account was created and nothing was submitted.** Every listing below needs the owner's approval first (it is a public action in the site's name).

How to read this:
- **Verified** = I opened the vendor's own page on 2026-12-15 and read it. **Per db.fyi** = taken from the third-party guide "Free dofollow AI directories, verified (November 2026)" (https://db.fyi/resources/guides/free-dofollow-ai-directories-2026, checked by its author 2026-11-11); I did not re-check it. **Unverified** = I could not confirm (several sites return 403 to automated fetches).
- "Followed link" is only stated when I or a named source saw it. Where a link type is not stated, treat it as unknown. Links from GitHub and Hugging Face pages are `rel="nofollow"` (I checked a live page of each). Their value is discovery and citations, not link equity.
- Authority/relevance is my rough judgement (High / Med / Low), not a Domain Rating. Google treats purchased links meant to pass ranking credit as link spam, so paid placements are listed separately and are not recommended for SEO.
- Rules that apply to every listing: official prices only, no ratings or reviews we do not have, keep the affiliate disclosure, and disclose any affiliation where a list asks for it.

## A. Open-data hosts and dataset search (best fit for the Price Index and the CSVs)

| # | Name | URL | Free? | Link | Requirements / notes | Authority / relevance |
|---|------|-----|-------|------|----------------------|-----------------------|
| 1 | Google Dataset Search | https://datasetsearch.research.google.com/ | Yes, no submission | n/a (discovery) | Verified (Google Search Central docs): Dataset pages are picked up from schema.org `Dataset` JSON-LD plus a sitemap. The monthly pages now carry it. Needs the page to be indexable and the CSV links reachable. | High / High |
| 2 | Hugging Face Datasets | https://huggingface.co/new-dataset | Yes (docs: "Free dataset hosting") | nofollow (checked a live dataset page) | Needs an account, a dataset card (README) and a licence. Upload `price-index.csv`, `prices.csv`, `llm-prices.csv` under CC BY 4.0 with a link to rendercost.com in the card. Can auto-sync from GitHub. Publishing data under a licence = owner decision. | High / High (AI audience) |
| 3 | Kaggle Datasets | https://www.kaggle.com/docs/datasets | Yes | Unverified | Needs an account, title, description, licence choice and files (CSV is fully supported). A dataset with a version history works well for a monthly index. | High / Med-High |
| 4 | Zenodo | https://zenodo.org/ (guide: https://help.zenodo.org/docs/get-started/quickstart/) | Yes (CERN-run research repository) | Unverified (site blocked my fetch) | Upload, describe, publish; Zenodo assigns a DOI automatically (verified in the quick start). Published files cannot be changed, so each monthly CSV becomes its own citable version. Good for "How to cite". | High / Med |

## B. GitHub "awesome" lists

GitHub links are nofollow, and db.fyi found few PRs get merged. Treat these as developer discovery only.

| # | Name | URL | Free? | Requirements / notes | Authority / relevance |
|---|------|-----|-------|----------------------|-----------------------|
| 5 | Awesome-AITools (ikaijua) | https://github.com/ikaijua/Awesome-AITools | Yes (PR) | 6.4k stars, pushed 2026-12-14. Verified CONTRIBUTING: PRs open; add the entry to both the EN and CN READMEs; the tool must be "unique and practical", with "key capabilities and pricing verifiable"; **affiliation disclosure is required**; they favour a clear statement of what is different. | Med / Med |
| 6 | AI Collection | https://github.com/ai-collection/ai-collection (entries come from https://www.thataicollection.com/submit) | Cost not shown on the page I read | 9.3k stars, pushed 2026-12-11. Verified: contributions go only through the self-service form, then are synced to the repo. Rejects adult, face-swap, voice-cloning, scraping and similar tools; a price-data site is not in those categories. | Med / Med |
| 7 | awesome-generative-ai (steven2358) | https://github.com/steven2358/awesome-generative-ai | Yes (PR), **but currently closed** | 12.9k stars. Verified CONTRIBUTING (update 2026-11-20): outside automated PRs are restricted to collaborators; main list wants 1,000+ followers or maintainer interest; otherwise a "Discoveries" list. The README already links LLM Stats as a pricing comparison, so the topic fits. Revisit later. | High / Med (blocked now) |
| 8 | awesome-ai-tools (mahseema) | https://github.com/mahseema/awesome-ai-tools | Yes (PR) | 6.7k stars but last push 2025-12-31 (about 11 months old). No CONTRIBUTING file. Low priority. | Med / Low |

## C. AI tool directories with a free route

| # | Name | URL | Free route | Link | Requirements / notes | Authority / relevance |
|---|------|-----|------------|------|----------------------|-----------------------|
| 9 | FutureTools | https://www.futuretools.io/submit-a-tool | Yes (verified: form, "Matt will review it") | Followed (per db.fyi) | Name, URL, short pitch. Selective; db.fyi says write a clear one-line pitch. Our angle: "price per minute / per image with check dates", not "another tool". | High / High |
| 10 | Best of AI | https://bestofai.com | Yes (per db.fyi, about 3 days, hand-reviewed) | Followed (per db.fyi) | I could not find the submit URL on the homepage; db.fyi lists it as free. Look for "submit" in its menu. | Med / High |
| 11 | Insidr.ai | https://www.insidr.ai/submit-tools/ | Yes (verified: form, "we review every submission") | Unverified | Two or three sentences on what it does and who it is for. They will also email "sponsor options" (paid, ignore). | Med / Med |
| 12 | AlternativeTo | https://alternativeto.net/ ("Suggest new application") | Yes (verified FAQ) | Unverified (403 to my fetch) | Sign-in plus email verification, then fields for platforms, licence, description and tags. Manually approved. Best framed as an alternative to price-comparison tools. | High / Med |
| 13 | SaaSHub | https://www.saashub.com/services/submit/ | Yes, with manual approval (verified page; no fee shown) | Dofollow only after verification, nofollow before (third-party: saascity.io, backlinkprice.com; not verified by me) | Verified rules: live English product on its own domain, not on a free subdomain; list categories and competitors or the submission is queued last; verifying with an email on our domain gives higher priority. The page asks AI agents to leave submitting to a human. | Med-High / Med |
| 14 | Dang.ai | https://dang.ai/submit | Yes, free tier (verified) | Not stated | Free listing needs a crawlable backlink to dang.ai, one category, up to 4 weeks. Paid $49 skips the backlink. We should not add a backlink to a directory just to be listed; prefer skipping unless the owner agrees. | Med / Med |
| 15 | Uneed | https://uneed.best/submit-a-tool | Yes, free waiting line (verified) | Do-follow only if the launch gets an upvote score of 20; 10 to 19 gives nofollow (verified on its launch guide) | Free line means a launch date at least 50 days out. Product Hunt-style launch with community upvotes. | Med / Med |
| 16 | Fazier | https://fazier.com/submit | Yes, with their badge/backlink on our site (verified) | Badge link needed; high-authority backlink only on paid tiers | Free: reviewed within 30 days, backlink to Fazier required on our homepage or footer. Same trade-off as Dang.ai. | Low-Med / Low-Med |
| 17 | PeerPush | https://peerpush.net | Yes, but a long queue (verified FAQ) | Unverified | Product is not visible until its queue slot; paid plans go live at once. | Low-Med / Low-Med |
| 18 | EveryDev | https://www.everydev.ai | Free, account needed (per db.fyi) | Unverified | Developer-oriented AI directory. Not re-checked by me. | Low-Med / Med |
| 19 | Altern | https://altern.ai | Price not public (per db.fyi: dofollow on live listings) | Dofollow (per db.fyi) | Needs an account to see terms. Not re-checked by me. | Low-Med / Med |

## D. Launch platforms and communities (one-off events, not permanent directories)

| # | Name | URL | Free? | Link | Requirements / notes | Authority / relevance |
|---|------|-----|-------|------|----------------------|-----------------------|
| 20 | Product Hunt | https://www.producthunt.com | Yes (verified FAQ: submitting a launch is free; never pay for upvotes) | Not checked | One launch per product, a relaunch only after about two months and a major update. Best done after the newsletter exists, so launch-day traffic can be captured (matches the earlier plan). | High / Med |
| 21 | Hacker News: Show HN | https://news.ycombinator.com/showhn.html | Yes | Not checked | Verified rules: must be something people can try; lists, newsletters and sign-up pages are off topic. The embeddable widget or a calculator qualifies; the plain site probably does not. The author has to be present to answer. | High / Med |
| 22 | Indie Hackers (Products) | https://www.indiehackers.com/products | Yes, free account | nofollow (third-party sampled listing, zeroraised.com, checked 2026-10-18) | Needs an account and a product entry. Value is the founder audience, not the link. | Med-High / Low-Med |
| 23 | Peerlist Launchpad | https://peerlist.io/launchpad | Not confirmed | Unverified | Weekly launch board. I could not confirm the fee or link type. | Low-Med / Low |

## E. Smaller free or badge-swap directories (optional, low value)

Per db.fyi (not re-checked): Uno Directory (free needs their badge, $29 skips it), Launch Vault ($9.99; dofollow only if paid or badge shown), OpenHunts (free queue about 60 weeks without a badge), AskAIForIt (free review up to 21 days). These are mostly link exchanges. I would skip them unless the owner wants volume.

## Paid-only or paid-to-be-useful (not recommended; listed so nobody pays by accident)

| Name | URL | What the page shows |
|------|-----|---------------------|
| There's An AI For That | https://theresanaiforthat.com/launch/ | $49 one-time review fee (verified); higher tier $437 |
| Toolify | https://toolify.ai/submit | Paid submission, $99 total, dofollow advertised (verified) |
| TopAI.tools | https://topai.tools/submit | $47 one-time (fast track), $229 featured; refund if rejected (verified) |
| AIxploria | https://www.aixploria.com/en/submit-ai/ | $79 one-time fee, higher tiers $279 and $399 (verified) |
| BetaList | https://betalist.com/help | All submissions paid, refund if not selected (verified); advertises a do-follow link |
| Startup Stash | https://startupstash.com/add-listing/ | Growth $299 one-time (verified); Premium $599 |
| OpenTools | https://opentools.ai | Subscription (per db.fyi) |
| YAATD | n/a | Free = 90-day queue and nofollow; $49 for dofollow (per db.fyi) |

## Excluded, and why

- **data.world Open Data Community**: free community and public dataset uploads were retired on 2026-07-13; only the paid enterprise catalog remains.
- **awesome-public-datasets (apd-core)**: 81k stars, but its CONTRIBUTING says contributions are temporarily closed (hopefully until early 2027) and that datasets that exist mainly to send traffic to a website are rejected as promotion. Revisit only with a standalone dataset repo on GitHub or Hugging Face, never the site.
- **Futurepedia**: the old submit page returns 404 and db.fyi reports no public submit form.
- **Data Is Plural**: the site shows no edition after 2025-08-27, so it looks inactive.
- **Dead or redirecting directories still found on other "where to submit" lists** (per db.fyi): aidir.wiki, aixyz.co, claudepro.directory, theresanai.com, toolfinder.wiki, aidirectory.wiki, choosetheai.com.
- Link farms, blog-comment and "submit to 100 directories" bundles (PeerPush also sells one). Not worth the risk.

## Suggested order (if the owner approves)

1. **No action needed:** Google Dataset Search (already covered by the Dataset JSON-LD on the monthly pages and the Price Index page).
2. **Hugging Face + Kaggle + Zenodo** with the three CSVs and CC BY 4.0: highest authority, free, and good for citations. Needs a decision on the account name and licence statement.
3. **FutureTools, Insidr, AlternativeTo, SaaSHub, Best of AI**: free and reasonable. Prepare one honest description: "Official AI prices as cost per minute/image, with check date and source, updated daily".
4. **Awesome-AITools PR** (with the affiliation disclosure).
5. **Product Hunt and Show HN** after the newsletter and the widget are live.

Not worth paying for: TAAFT, Toolify, TopAI.tools, AIxploria, BetaList, Startup Stash.

### Notes for whoever submits
- Use the same name, URL and one-line description everywhere (consistency helps entity recognition).
- Never claim ratings, reviews or user counts. Keep the affiliate disclosure visible. Never add HeyGen affiliate links.
- Vendor pages carry messages addressed to AI agents (Uneed has a step-by-step agent launch guide; SaaSHub asks agents not to submit). I did not act on any of them.
