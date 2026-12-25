"""Deals and deadlines calendar: promos that end and announced price changes that take effect.
Base rows are GENERATED from data/history.json (change = promo_ends | announced) and data/llm.json (plan promo_ends).
Extra rows come from vendor pages re-read on the check date; each has a quote, a source link and its own check date.
Never invent a date or an amount: every date below appears on the cited page or in our dated history."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = "2026-12-11"; D6 = "2026-12-06"; D14 = "2026-12-14"; D15 = "2026-12-15"; D16 = "2026-12-16"; D17 = "2026-12-17"; D18 = "2026-12-18"; D23 = "2026-12-23"; D25 = "2026-12-25"
hist = json.load(open(os.path.join(ROOT, "data", "history.json")))["entries"]
llm = json.load(open(os.path.join(ROOT, "data", "llm.json")))
tools = {t["id"]: t for t in json.load(open(os.path.join(ROOT, "data", "tools.json")))["tools"]}
items = []
def add(**k):
    k.setdefault("note", None); k.setdefault("conflict", None); k.setdefault("links", [])
    items.append(k)

# 1) from history.json: promos that end, announced price changes
for h in hist:
    if h["change"] not in ("promo_ends", "announced"): continue
    t = tools.get(h["tool_id"]); name = t["name"] if t else h["tool_id"]; cat = t["category"] if t else "voice"
    if h["tool_id"] == "elevenlabs" and h["item"] == "starter_m":
        add(id="elevenlabs-starter-first-month", tool_id="elevenlabs", tool_name=name, category=cat, type="promo_ends", date=h["date"],
            title="ElevenLabs Starter: $1 first-month offer ends", detail="The pricing page banner reads “First month for $1 … Ends December 29”, and Starter is shown as “$1 first month, then $6 per month” (read 2026-12-17). On 2026-12-05 the same banner said “Ends December 15”.",
            source_url=h["source_url"], evidence="First month for $1 Get your first month for only $1 Ends December 29; Starter — $1 first month — Then $6 per month", checked_at=D17)
    elif h["tool_id"] == "flux-bfl" and h["item"] == "f31fast_1k":
        add(id="flux-31-image-50-off", tool_id="flux-bfl", tool_name=name, category=cat, type="promo_ends", date=h["date"],
            title="FLUX 3.1 Image Fast and Quality: 25% discount ends", detail="Black Forest Labs lists both FLUX 3.1 Image models at 25% off until this date: Fast 1K $0.01125 (list $0.015) and Quality 1K $0.0225 (list $0.03) per image. The 50% discount that ran until 17 December was replaced by this smaller discount on 17 December.",
            source_url=h["source_url"], evidence="FLUX 3.1 Image Fast 25% off until 31 Dec; 1K $0.015 $0.01125 /img; FLUX 3.1 Image Quality 25% off until 31 Dec; 1K $0.03 $0.0225 /img", checked_at=D17)
    elif h["tool_id"] == "google-tts" and h["item"] == "gem38tts":
        add(id="gemini-38-flash-tts-doubles", tool_id="google-tts", tool_name="Gemini 3.8 Flash TTS", category="voice", type="price_change", date=h["date"],
            title="Gemini 3.8 Flash TTS and Flash-Lite TTS: paid prices double",
            detail="Paid-tier text-to-speech prices double on this date: Gemini 3.8 Flash TTS goes from $0.50 to $1.00 per 1M text input tokens and from $9.00 to $18.00 per 1M audio output tokens; Flash-Lite TTS output goes from $6.00 to $12.00 per 1M audio tokens. Our history record: price per 10 seconds of audio $0.00225 to $0.0045.",
            source_url=h["source_url"], evidence="Output price: $9.00 (audio) through December 31, 2026. $18.00 (audio) starting January 1, 2027.", checked_at=D)
    else:
        raise SystemExit(f"history entry without a deals row: {h}")

# 2) from llm.json: plan promos with a promo_ends date
seen = set()
for p in llm["providers"]:
    for pl in p["plans"]:
        if pl.get("promo_ends") and pl.get("promo"):
            key = (p["id"], pl["promo"], pl["promo_ends"])
            if key in seen: continue
            seen.add(key)
            names = sorted({x["name"] for x in p["plans"] if x.get("promo") == pl["promo"] and x.get("promo_ends") == pl["promo_ends"]})
            add(id=f"{p['id']}-business-promo", tool_id=p["id"], tool_name="ChatGPT Business" if p["id"] == "openai" else p["name"], category="llm", type="promo_ends", date=pl["promo_ends"],
                title="ChatGPT Business: 2x usage and fast mode promo ends" if p["id"] == "openai" else f"{p['name']}: promo ends",
                detail=f"Plans covered: {', '.join(names)}. The sign-up window for this offer closed on December 7, so it only applies to workspaces that joined by then.",
                source_url=pl["source_url"], evidence=pl["promo"], checked_at=pl["checked_at"])

# 3) extra rows, read on the official pages on D
add(id="flux-31-video-25-off", tool_id="flux-video", tool_name="FLUX 3.1 Video (Black Forest Labs)", category="video", type="promo_ends", date="2027-01-06",
    title="FLUX 3.1 Video Fast and Quality: 25% discount ends", detail="Black Forest Labs replaced the 50% launch discount (which ended Dec 23, 2026) with a 25% discount on both FLUX 3.1 Video models through Jan 6, 2027.",
    source_url="https://bfl.ai/pricing", evidence="FLUX 3.1 Video Quality 25% off until 6 Jan; FLUX 3.1 Video Fast 25% off until 6 Jan", checked_at=D23)
add(id="gemini-38-flash-doubles", tool_id="google", tool_name="Gemini 3.8 Flash (API)", category="llm", type="price_change", date="2027-01-01",
    title="Gemini 3.8 Flash API: paid prices double",
    detail="Paid-tier input goes from $0.75 to $1.50 per 1M tokens and output from $3.75 to $7.50 per 1M tokens. Context caching goes from $0.075 to $0.15. The Free tier is listed as free of charge.",
    source_url="https://ai.google.dev/gemini-api/docs/pricing", evidence="Input price: $0.75 through December 31, 2026. $1.50 starting January 1, 2027. Output price: $3.75 through December 31, 2026. $7.50 starting January 1, 2027.", checked_at=D)
add(id="pika-happywan-free", tool_id="pika", tool_name="Pika", category="video", type="promo_ends", date="2026-12-20",
    title="Pika: HappyWan offer ends", detail="The pricing page lists a HappyWan offer (up to 720p, no queue, “1 free”) until this date. The page does not explain the offer further.",
    source_url="https://pika.art/pricing", evidence="HappyWan Up to 720p. No queue. 1 free until Dec 20", checked_at=D)
add(id="pika-fish-audio-free", tool_id="pika", tool_name="Pika", category="video", type="promo_ends", date="2026-12-31",
    title="Pika: Fish Audio free promo ends", detail="The same page gives two end dates for this offer (“until Jan 1” in the model list, “until Dec 31” in the limited-time banner). We show the earlier date.",
    source_url="https://pika.art/pricing", evidence="Fish Audio S3 Pro until Jan 1 / Limited time: Fish Audio is free until Dec 31.", checked_at=D, conflict="The page shows both Dec 31 and Jan 1.")

add(id="synthesia-holiday-offer", tool_id="synthesia", tool_name="Synthesia", category="video", type="promo_ends", date="2026-12-21",
    title="Synthesia: Holiday Season offer ends",
    detail="Synthesia's pricing page shows a Holiday Season offer for new customers and free-plan users who upgrade. The discount applies to the first billing period only, then the plan renews at the standard rate. The page banner reads “Get Pro from $19, or Team from $29”. The offer ends at 10:00 GMT on 21 December 2026.",
    source_url="https://www.synthesia.io/pricing", evidence="Offer valid from 11:00 GMT on 9 December 2026 to 10:00 GMT on 21 December 2026 and must be paid for before it ends.", checked_at=D14)
add(id="muse-ember-11-free-ends", tool_id="meta", tool_name="Meta Muse Ember 1.1 (API)", category="llm", type="promo_ends", date="2026-12-15",
    title="Meta Muse Ember 1.1: free API access ends",
    detail="Muse Ember 1.1 is free on Meta Model API until 11:59pm Pacific Time on December 15, 2026 (rate limited to 150 requests and 3,000,000 tokens per minute while free). After that it costs $0.07 input, $0.002 cached input and $0.35 output per 1M tokens.",
    source_url="https://dev.meta.ai/docs/pricing-rate-limits", evidence="Muse Ember 1.1 (muse-ember-1.1) is free on Model API from December 8 until 11:59pm Pacific Time on December 15, 2026. After that, the rates below apply.", checked_at=D14)
add(id="gemini-4-cache-writes", tool_id="google", tool_name="Gemini 4 (API)", category="llm", type="price_change", date="2027-01-12",
    title="Gemini 4 API: cache writes start to be billed",
    detail="From this date cache writes on all Gemini 4 models cost 1.25x the service tier's base input rate. In exchange, prompt caching gets a default minimum 5-minute TTL for the 95% read discount. Google says you can opt out of cache writes ahead of time. We have not recalculated our Gemini 4 cached-input figures for this change.",
    source_url="https://ai.google.dev/gemini-api/docs/pricing", evidence="Starting January 12, 2027, cache writes on all Gemini 4 models cost 1.25x your service tier's base input rate.", checked_at=D14)

add(id="openai-ultrafast-promo-ends", tool_id="openai", tool_name="OpenAI Ultrafast mode (API)", category="llm", type="promo_ends", date="2027-02-28",
    title="OpenAI API: promotional Ultrafast pricing for GPT-6.2 Astra and GPT-6.2 Sol ends",
    detail="Ultrafast mode currently costs 3x the Standard rate: GPT-6.2 Astra $24.00 input / $120.00 output and GPT-6.2 Sol $6.00 input / $30.00 output per 1M tokens. The promo ends on this date (Pacific time). Starting March 1, 2027, Ultrafast costs 6x the Standard rate for these models: $48.00 / $240.00 for GPT-6.2 Astra and $12.00 / $60.00 for GPT-6.2 Sol (6 x the Standard $8.00 / $40.00 and $2.00 / $10.00).",
    source_url="https://platform.openai.com/docs/pricing", evidence="Ultrafast: gpt-6.2-astra $24.00 ... $120.00; gpt-6.2-sol $6.00 ... $30.00. Promotional Ultrafast pricing for GPT-6.2 Astra and Sol ends February 28, 2027 (Pacific time). Starting March 1, Ultrafast costs 6x the Standard rate for these models.", checked_at=D14)

add(id="invideo-christmas-sale", tool_id="invideo", tool_name="InVideo AI", category="video", type="promo_ends", date="2026-12-17",
    title="InVideo AI: Christmas sale (75% off the first year of Max annual) ends",
    detail="InVideo's pricing page shows a “Christmas sale, Up to 75% off” banner with an “Offer ends in” countdown. Since 16 December the annual Max plan with 5,000 credits is tagged “75% off, Limited offer”: $37 per seat/month, $450 today for 1 year, then $1,800/year (on 15 December it was 50% off: $75 per seat/month, $900 a year). The Max 8,000 and 10,000 credit options are part of the same offer; the page text does not show their prices. Annual Plus stays at $30 per seat/month ($360 billed annually, 50% off $60). The visible page shows only the countdown, not a written date. The date comes from the 75% offer data in the page source, which gives the end as 2026-12-17 12:24 UTC.",
    source_url="https://invideo.io/pricing/", evidence="Christmas sale / Up to 75% off / Offer ends in (countdown). Max 75% off, Limited offer: Was $150. $37 per seat/mo, billed annually. $450 today for 1 year. Then $1,800/year. Plus 50% off: Was $60. $30 per seat/mo, billed annually.",
    checked_at=D16, conflict="End date taken from the page's countdown data (offer “Christmas 26 - Max & Ultra annual, 75% off the first year”, expires 2026-12-17T12:24:00Z); it is not written out in the page text.")

add(id="pika-kling-image-4-free", tool_id="pika", tool_name="Pika", category="video", type="promo_ends", date="2026-12-20",
    title="Pika: free Kling Image 4.0 access on paid plans ends",
    detail="Pika lists Kling Image 4.0 as free on Starter, Creator and Fancy plans until December 20, 2026 (FAQ notes: “Kling Image 4.0 is free until Dec 20. It ends Dec 21.”). Paid plans start at $10/month billed monthly or $8/month billed annually.",
    source_url="https://pika.art/pricing", evidence="Kling Image 4.0 until Dec 20 / What is the Kling Image 4.0 offer? Kling Image 4.0 is free until Dec 20. It ends Dec 21.",
    checked_at=D18, conflict="The plan cards say 'until Dec 20' and the FAQ says 'free until Dec 20. It ends Dec 21.'")

add(id="rodin-christmas-annual-50-off", tool_id="rodin", tool_name="Hyper3D Rodin", category="3d", type="promo_ends", date="2027-01-07",
    title="Hyper3D Rodin: Christmas offer (50% off annual plans, gift included) ends",
    detail="Hyper3D's pricing page shows a “Merry Christmas: 50% off, gift included” banner dated “Dec 15, 2026 - Jan 7, 2027 - UTC+0”. The 50% applies to annual billing only: Creator annual is $12/month ($144 a year) instead of $24/month ($288 a year, 360 credits a year), and Business annual is $48/month ($576 a year) instead of $96/month ($1,152 a year, 2,496 credits a year). Monthly billing stays $30 for Creator and $120 for Business. The gift is described on the page as “Subscribe and get bonus time or credits”. The discounted annual prices were confirmed in a browser on 2026-12-18; the plain page HTML lists the regular prices.",
    source_url="https://hyper3d.ai/pricing", evidence="Merry Christmas: 50% off, gift included. Dec 15, 2026 - Jan 7, 2027 - UTC+0. Popular 50% OFF. Subscribe and get bonus time or credits.",
    checked_at=D18)
add(id="meta-code-execution-free-pilot-ends", tool_id="meta", tool_name="Meta Model API code execution", category="llm", type="promo_ends", date="2027-01-15",
    title="Meta Model API: free code execution pilot ends",
    detail="Meta's pricing page says there is no charge for running code until 11:59pm UTC on January 15, 2027, during a pilot. A request that uses the code_interpreter tool bills its tokens at the model's rates. The page does not say what code execution will cost after the pilot.",
    source_url="https://dev.meta.ai/docs/pricing-rate-limits", evidence="Code execution : no charge for running code until 11:59pm UTC on January 15, 2027, during a pilot. A request that uses the code_interpreter tool bills its tokens at the model's rates.",
    checked_at=D18)

add(id="invideo-minimax-h3-image-unlimited", tool_id="invideo", tool_name="InVideo AI", category="video", type="promo_ends", date="2026-12-31",
    title="InVideo AI: unlimited MiniMax H3 Image and Highspeed on paid plans ends",
    detail="InVideo AI's pricing page lists MiniMax H3 Image and MiniMax H3 Image Highspeed as unlimited until 31 December 2026 on Starter, Plus and Max plans (single generation at a time, shared across all members in the workspace). Paid plans start at $20/month billed monthly or $10/month billed annually.",
    source_url="https://invideo.io/pricing/",
    evidence="Unlimited models — Included: MiniMax H3 Image Unlimited until 31st Dec. Single generation at a time, shared across all members in the workspace. Included: MiniMax H3 Image Highspeed Unlimited until 31st Dec.",
    checked_at=D25)

items.sort(key=lambda x: (x["date"], x["id"]))
ids = [i["id"] for i in items]; assert len(ids) == len(set(ids))
for i in items:
    assert i["source_url"].startswith("http") and i["evidence"] and i["checked_at"] and i["date"][:2] == "20", i["id"]
if __name__ == "__main__":
    json.dump({"schema_version": 1, "checked_at": D, "items": items}, open(os.path.join(ROOT, "data", "deals.json"), "w"), indent=1, ensure_ascii=False)
    print(f"OK: {len(items)} deal/deadline rows")
