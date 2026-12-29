"""Free-plan facts for the /free/ hub pages and per-tool free-plan pages.
Rules: every entry has a source_url, a short quote copied from that official page (or from our own dated record of it) and a checked_at date.
Fields we did not find on the official page are 'n/s' (not stated). Never fill a gap from third-party sites or memory.
status: verified      = the official page lists a free plan (fields below say what it states)
        trial         = only a time-limited trial, not a free plan
        none_listed   = the official plan list we read has no free plan
        not_verified  = we could not read the free-plan terms; nothing is claimed
Field values v: 'yes' | 'no' | 'paid' (only on paid plans) | 'n/s'. For card: 'yes' = card/billing required, 'no' = no card required."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = "2026-12-11"   # re-read on the official pages today
D6 = "2026-12-06"  # our earlier dated record of the official page (page could not be re-read today)
NS = {"v": "n/s", "t": ""}

def F(id, cat, sub, name, status, src, checked=D, plan=None, price=None, allow=None, wm=NS, com=NS, card=NS, other=None, quote=None, extra=None, reason=None, tool_id=None, cats=None, page=False, numeric=False):
    return {"id": id, "tool_id": tool_id or id, "category": cat, "categories": cats or [cat], "subgroup": sub, "name": name, "status": status, "plan_name": plan, "price_text": price,
            "allowance": allow, "has_numbers": numeric, "watermark": wm, "commercial": com, "card": card, "other": other or [], "quote": quote, "source_url": src,
            "extra_sources": extra or [], "checked_at": checked, "reason": reason, "page": page}
def W(v, t=""): return {"v": v, "t": t}

E = []
# ---------------- VIDEO: generators ----------------
E += [
 F("runway","video","generator","Runway","verified","https://runwayml.com/pricing",plan="Free",price="$0 / month",allow="125 credits (one time), a selection of generative models, 5GB asset storage",numeric=True,page=True,
   quote="Free forever. For people looking to explore Runway's AI Tools. $0 /month. Includes 125 credits (one time)",
   other=["The pricing page does not say whether Free exports carry a watermark (its “No watermarks” line is listed under the paid Standard plan)."]),
 F("pika","video","generator","Pika","verified","https://pika.art/pricing",plan="Free",price="$0",allow="All models; 2 video and 2 image generations in parallel. The pricing page does not show a monthly credit amount for Free.",numeric=False,page=True,
   wm=W("no","Listed as “Included: No watermark”"),com=W("no","Listed as “Not included: Commercial license”"),
   quote="Free — Included: All models; Included: 2 video · 2 image + audio in parallel; Included: No watermark; Not included: Commercial license"),
 F("higgsfield","video","generator","Higgsfield","verified","https://higgsfield.ai/pricing.md",plan="Free",price="$0",allow="Limited access to selected models, no monthly credits, one generation at a time",numeric=False,page=True,
   quote="Higgsfield offers a Free plan with limited access to selected AI models, no monthly credits, and one generation at a time."),
 F("google-flow","video","generator","Google Flow","verified","https://gemini.google/subscriptions/",plan="Free (Gemini plan, with a Google Account)",price="$0 / month",allow="Google Flow credits: 100 per month + 50 per day",numeric=True,page=True,
   quote="Free $0/mo — Google Flow Credits: 100/mo + 50/day; $0 per month with Google Account"),
 F("dreamina","video","generator","Dreamina (CapCut)","verified","https://dreamina.capcut.com/pricing/dreamina-price",plan="Free",price="$0",allow="The page says free allowances and model access vary by region and gives no number",numeric=False,page=False,
   quote="Dreamina has a free option for trying eligible AI creation tools with the credits available in your account. Free allowances and model access can vary by region."),
 F("krea","video","generator","Krea","verified","https://www.krea.ai/pricing",plan="Free",price="$0 / month",allow="100 compute units per day",numeric=True,page=True,cats=["video","image"],
   com=W("no","Listed under “Not included: Commercial license”"),card=W("no","“No credit card required”"),
   quote="Free — 100 units / day — $0/month — No credit card required. Not included: Commercial license"),
 F("hailuo","video","generator","Hailuo AI","verified","https://hailuoai.video/subscribe",checked=D6,plan="Free",price="$0",allow="No monthly credits; one-time trial credits; Hailuo models only",numeric=False,page=False,
   quote="Free $0, 0 credits monthly, one-time trial credits, Hailuo models only. (our dated record of the official page; the page could not be re-read on "+D+")"),
 F("vidu","video","generator","Vidu","verified","https://www.vidu.com/pricing",checked=D6,plan="Free",price="$0 / month",allow="Q4 540P at 2 credits/sec; 10 references per month",numeric=True,page=True,
   wm=W("paid","No-watermark download is listed on Standard, Premium and Ultimate"),com=W("paid","Commercial use is listed on Standard, Premium and Ultimate"),
   quote="Free $0/month. Q4 540P 2 credits/sec. 10 references/month. (our dated record of the official page)"),
 F("wan","video","generator","Wan (create.wan.video)","verified","https://create.wan.video/pricing",checked=D6,plan="Free",price="$0",allow="Daily check-in credits; 1 concurrent generation",numeric=False,page=False,
   quote="Free $0: daily check-in credits, 1 concurrent. (our dated record of the official page)"),
 F("ltx-studio","video","generator","LTX Studio","verified","https://ltx.io/studio/pricing",plan="Free",price="$0",allow="800 credits (one time)",numeric=True,page=True,
   com=W("no","“Personal use license … Cannot be used for business, marketing, or paid work.”"),
   quote="Free — 800 credits (one time) — Personal use license"),
 F("kling","video","generator","Kling","not_verified","https://kling.ai/app/membership/membership-plans",reason="The membership page lists paid tiers (Standard, Pro, Premier) and mentions daily free credits for subscribers and some free-use promotions. It does not describe a free plan or its allowance, so we claim nothing."),
 F("pixverse","video","generator","PixVerse","not_verified","https://app.pixverse.ai/subscribe",reason="The plan table's first column (“Basic”) shows 60 initial credits and 30 daily credits, but the page text we could read does not label it as a $0 or free plan, so we do not list it as one."),
 F("luma","video","generator","Luma Dream Machine","none_listed","https://lumalabs.ai/pricing",reason="The pricing page lists Plus, Pro and Ultra plans and no free plan."),
 F("hedra","video","generator","Hedra","not_verified","https://www.hedra.com/pricing",reason="Hedra does not show consumer prices in a form we could read, so we claim nothing about a free plan."),
]
# ---------------- VIDEO: avatar + editors ----------------
E += [
 F("heygen","video","avatar","HeyGen","verified","https://www.heygen.com/pricing",plan="Free",price="$0 / month",allow="3 videos a month, up to 1 minute each; Avatar 6 and Video Agent; one Custom Video Avatar plus 500+ ready-made presenters; 30+ languages",numeric=True,page=True,
   wm=W("yes","“3 videos a month, watermarked”"),quote="Free $0/mo. For trying it out. 3 videos a month, watermarked. Videos up to 1 minute each"),
 F("synthesia","video","avatar","Synthesia","verified","https://www.synthesia.io/pricing",plan="Basic (free)",price="$0 / month",allow="10 minutes of Studio video creation or dubbing per month, plus 1 Syren video (limited promo, capped at 3 minutes)",numeric=True,page=True,
   wm=W("yes","“Videos carry a Synthesia watermark”"),quote="$0 /month. Free allowance: 1 Syren video - limited promo; 10 minutes of Studio video creation or dubbing. Videos carry a Synthesia watermark"),
 F("colossyan","video","avatar","Colossyan","verified","https://www.colossyan.com/pricing/",plan="Starter (free)",price="$0 (shown as a $27/mo value)",allow="20 min/mo with NEO; access to all Colossyan AI avatars",numeric=True,page=True,
   wm=W("paid","Watermark removal is listed as a Professional-plan feature"),card=W("no","“No credit card required”"),quote="Free $27/mo. No credit card required. Access to all Colossyan AI avatars. Video Minutes 20 min/mo with NEO"),
 F("d-id","video","avatar","D-ID","trial","https://www.d-id.com/pricing/studio/",checked=D6,plan="Trial",price="$0, 14 days",allow="3 minutes of Videos/Agents/Video Translate and API for 14 days",wm=W("yes","Full-screen watermark on the Trial"),com=W("no","Personal license"),quote="Trial $0, 14-day. 3 minutes of Videos/Agents/Video Translate & API. Full-screen watermark. Personal license. (our dated record of the official page)"),
 F("captions","video","avatar","Captions","verified","https://captions.ai/pricing",plan="Free",price="$0",allow="Up to 200 free credits to start (one-time, not renewed); export needs a subscription",numeric=True,page=True,checked="2026-12-17",
   card=W("no","“Sign up without a credit card”"),
   quote="Free $0. Try the agent on your first video. Up to 200 free credits to start. Export needs a subscription. Is Captions free to try? Yes. Sign up without a credit card and get up to 200 free credits. These credits don’t renew."),
 F("fliki","video","editor","Fliki","verified","https://fliki.ai/pricing",plan="Free",price="$0",allow="3 credits per month; 720p HD videos; 300 voices across 80+ languages",numeric=True,page=True,cats=["video","voice"],
   wm=W("yes","“Includes Fliki watermark”"),card=W("no","“No credit card required”"),quote="Free forever. Free — No credit card required — 3 credits per month — 300 voices across 80+ languages — HD - 720p videos — Includes Fliki watermark"),
 F("opusclip","video","editor","OpusClip","verified","https://www.opus.pro/pricing",plan="Free",price="$0 / month",allow="60 credits per month; up to 1080p rendered clips; clips stop being exportable after 3 days; no editing",numeric=True,page=True,
   wm=W("yes","“Has watermark”"),quote="Free forever. $0 USD/mo. 60 credits per month. Up to 1080p rendered clips. Has watermark. No editing. After 3 days, the clips will no longer be exportable"),
 F("capcut","video","editor","CapCut","verified","https://www.capcut.com/pricing",plan="Free",price="USD 0",allow="Free templates and basic editing tools (no credit amount)",numeric=False,page=False,
   quote="Free — USD 0 — Start for free with the basics you need to create. Free templates to start fast; Basic editing tools",other=["A separate 7-day free trial of CapCut Pro is offered; the page says no credit card is required to begin the trial."]),
 F("pictory","video","editor","Pictory","trial","https://pictory.ai/pricing",plan="Free trial",price="$0, 14 days",allow="300 generative AI credits (up to 10 minutes); videos up to 5 minutes",quote="Free trial 14 days free — Generative AI credits: 300 credits, up to 10 mins — maximum video length: 5 mins"),
 F("invideo","video","editor","invideo AI","not_verified","https://invideo.io/pricing/",reason="The pricing text we could read does not describe a free plan or its limits, so we claim nothing."),
 F("veed","video","editor","VEED","not_verified","https://www.veed.io/pricing",reason="The page says “Start for free” but the text we could read does not list a free plan's allowance, watermark or license, so we claim nothing."),
]
# ---------------- VOICE ----------------
E += [
 F("elevenlabs","voice","tts","ElevenLabs","verified","https://elevenlabs.io/pricing",plan="Free",price="$0 / month",
   allow="10,000 credits per month. Text to Speech uses 1 credit per character on the website (so 10,000 characters per month); via the API the Turbo, Flash and v3 Conversational models use 0.5 credit per character. Free also includes 3 Projects in Studio and images only, up to 3 per day. Free credits do not roll over.",numeric=True,page=True,
   wm=W("n/s","The pricing page does not mention a watermark on Free"),
   com=W("no","“The free plan does not include a commercial license and cannot be used for any commercial purpose.”"),card=NS,
   other=["Attribution: if you publish content made on the free plan you must credit ElevenLabs by including “elevenlabs.io” or “11.ai” in the title (Eleven Music on Free: reference “Eleven Music”).","Paid plans include a commercial license, except for Beta Services."],
   quote="On ElevenCreative, Free is $0 with 10,000 credits. … Text to Speech uses 1 credit per character. … Rollover … does not apply to Free.",
   extra=[{"url":"https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform","label":"ElevenLabs help: Can I publish the content I generate?","checked_at":D}]),
 F("murf","voice","tts","Murf","verified","https://murf.ai/pricing",checked=D6,plan="Free",price="$0",allow="10 minutes of voice generation",numeric=True,page=True,
   com=W("no","“No commercial rights”"),quote="Free $0. 10 minutes voice. No commercial rights. (our dated record of the official page)"),
 F("speechify","voice","tts","Speechify","verified","https://speechify.com/pricing/",plan="Free",price="$0",allow="Listen to any text, doc or webpage with 10 standard voices at up to 1.5x speed; upload up to 5 files; voice typing",numeric=True,page=True,
   card=W("no","“no credit card needed”"),quote="Free lets you listen to any text, doc or webpage with 10 standard voices at up to 1.5x speed. You can upload up to 5 files and use voice typing … with no credit card needed."),
 F("cartesia","voice","tts","Cartesia","verified","https://www.cartesia.ai/pricing",plan="Free",price="$0 / month",allow="20,000 credits per month for text to speech and speech to text, plus $1 for voice agents",numeric=True,page=True,
   com=W("no","“Commercial use needs a paid plan, from $5 a month.”"),quote="Yes. The Free plan includes 20,000 credits a month for text to speech and speech to text, plus $1 for voice agents. Commercial use needs a paid plan, from $5 a month."),
 F("google-tts","voice","tts","Google Cloud Text-to-Speech","verified","https://cloud.google.com/text-to-speech/pricing",plan="Monthly free usage (API)",price="$0 up to the free limit",
   allow="Free characters per month: Standard 0 to 4 million; WaveNet 0 to 4 million; Neural2 0 to 1 million; Polyglot (Preview) 0 to 1 million; Studio 0 to 1 million; Chirp 3: HD 0 to 1 million. Gemini-TTS 3.8 Flash (Preview): no free usage on this page.",numeric=True,page=True,
   card=W("yes","“You must enable billing … and will be automatically charged if your usage exceeds the number of free characters allowed per month.”"),
   quote="Free usage limit — Standard voices: 0 to 4 million characters; Neural2: 0 to 1 million characters; Chirp 3: HD voices: 0 to 1 million characters"),
 F("amazon-polly","voice","tts","Amazon Polly","verified","https://aws.amazon.com/polly/pricing/",plan="AWS Free Tier (API)",price="$0 up to the free limit",
   allow="Per month: Standard voices 5 million characters; Neural 1 million (first 12 months); Long-Form 500 thousand (first 12 months); Generative 100 thousand (first 12 months)",numeric=True,page=True,
   other=["New AWS customers also receive up to $200 in AWS Free Tier credits (the page describes a free plan lasting 6 months after account creation)."],
   quote="For Amazon Polly's Standard voices, the free tier includes 5 million characters per month … For Neural voices, 1 million characters per month, for the first 12 months."),
 F("gemini-api-tts","voice","tts","Gemini API text to speech (Google AI Studio)","verified","https://ai.google.dev/gemini-api/docs/pricing",plan="Free tier (API)",price="Free of charge",allow="Gemini 3.8 Flash TTS, 3.8 Flash-Lite TTS and 3.1 Flash TTS Preview list “Free of charge” input and output on the Free tier. The pricing page does not state rate limits.",numeric=False,page=False,tool_id="google-tts",
   other=["The Gemini API page says free-tier content may be used to improve Google's products."],
   quote="Gemini 3.8 Flash TTS — Input price: Free of charge (Free Tier); Output price: Free of charge (Free Tier)"),
 F("wellsaid","voice","tts","WellSaid","none_listed","https://www.wellsaid.io/ai-voice-pricing",reason="WellSaid's pricing page says: “WellSaid doesn't offer a free plan.”"),
 F("openai-tts","voice","tts","OpenAI text to speech API","not_verified","https://platform.openai.com/docs/pricing",reason="We did not read any free-tier terms for the OpenAI API, so we claim nothing."),
]
# ---------------- IMAGE ----------------
E += [
 F("leonardo","image","image","Leonardo AI","verified","https://leonardo.ai/pricing/",plan="Free",price="$0 / month",allow="150 fast tokens per day",numeric=True,page=True,
   com=W("yes","Free-only generations are owned by Leonardo, but you get “a perpetual, worldwide, royalty-free licence to use, reproduce, modify and distribute it, including for commercial purposes.”"),
   quote="FREE $0 /month. Fast Tokens 150 / daily. Free Generations: If you make something using only free daily tokens, without an active paid subscription, … Leonardo.Ai owns it."),
 F("recraft","image","image","Recraft","verified","https://www.recraft.ai/pricing",plan="Free",price="$0",allow="Limited credits (no amount published); 3 generations per style per day",numeric=True,page=True,
   com=W("no","“not licensed for commercial use”"),wm=NS,other=["Free-plan images are owned by Recraft and publicly visible in the community gallery."],
   quote="Images generated on the Free plan are owned by Recraft. They are publicly visible in the community gallery and are not licensed for commercial use.",
   extra=[{"url":"https://www.recraft.ai/pricing","label":"allowance wording: our dated record of the official page, 2026-12-06 (“limited credits, 3 generations per style per day”)","checked_at":D6}]),
 F("adobe-firefly","image","image","Adobe Firefly","verified","https://www.adobe.com/products/firefly/plans.html",plan="Firefly Free",price="$0",allow="Limited free daily generations for images and video; generative credits: “Limited” (no number)",numeric=False,page=False,
   quote="Firefly Free — Get free daily generations to quickly create images, video, and audio. Limited free daily generations for images and video"),
 F("ideogram","image","image","Ideogram","verified","https://ideogram.ai/pricing",plan="Free",price="$0",allow="The pricing page gives no allowance; its FAQ confirms a free plan exists",numeric=False,page=False,
   other=["On the free plan, images you generate are public."],quote="On the free plan, images you generate are public. With credit packs and on Plus, Pro, Max, Team and Enterprise, new images stay private until you publish them."),
 F("midjourney","image","image","Midjourney","none_listed","https://docs.midjourney.com/hc/en-us/articles/27870484040333-Comparing-Midjourney-Plans",reason="Midjourney's plan comparison says it offers four subscription tiers: Basic, Standard, Pro and Mega. No free plan is listed."),
 F("gemini-image","image","image","Gemini API image models","none_listed","https://ai.google.dev/gemini-api/docs/pricing",reason="On the Gemini API pricing page the image models Nano Banana 3, Nano Banana 2.1, Gemini 3.1 Flash Image and Gemini 3.1 Flash Lite Image show Free Tier: “Not available”."),
 F("flux-bfl","image","image","FLUX (Black Forest Labs)","not_verified","https://bfl.ai/pricing",reason="The pricing page is pay-as-you-go; we did not find a free-tier statement on it, so we claim nothing."),
 F("gpt-image","image","image","OpenAI GPT Image","not_verified","https://platform.openai.com/docs/pricing",reason="We did not read any free-tier terms for the OpenAI API, so we claim nothing."),
]
# ---------------- LLM: consumer chat plans ----------------
E += [
 F("chatgpt","llm","consumer","ChatGPT","verified","https://chatgpt.com/pricing",plan="Free",price="$0 / month",allow="Message and usage limits are not stated on the pricing page",numeric=False,page=False,tool_id="openai",
   quote="Free — Intelligence for everyday tasks (chatgpt.com/pricing)"),
 F("claude","llm","consumer","Claude","verified","https://claude.com/pricing",plan="Free",price="$0",allow="Limited usage every 5 hours and every week; chat on web, desktop and mobile; web search, file creation and code execution; memory across conversations; connect apps and tools; Artifacts",numeric=False,page=False,tool_id="anthropic",
   quote="Free — Try Claude — $0 — Free for everyone — Limited usage every 5 hours and every week"),
 F("gemini-app","llm","consumer","Gemini","verified","https://gemini.google/subscriptions/",plan="Free",price="$0 per month with a Google Account",allow="Access to Gemini with “Limited” usage limits; 15 GB of cloud storage; Google Flow credits 100/mo + 50/day",numeric=True,page=False,tool_id="google",
   quote="Free — Try Gemini for everyday questions, writing, and ideas. $0 per month with a Google Account. Includes: Access to Gemini; 15 GB of cloud storage"),
 F("mistral-chat","llm","consumer","Mistral Vibe","verified","https://mistral.ai/pricing",plan="Free",price="$0",allow="Limited messages and web searches; limited coding sessions; basic image generation and editing; 100+ connectors",numeric=False,page=False,tool_id="mistral",
   quote="Free — Limited messages and web searches. Limited coding sessions. Basic image generation and editing."),
 F("grok-chat","llm","consumer","Grok","verified","https://x.ai/grok",checked=D6,plan="Free",price="$0 / month",allow="Limits not stated in our record of the page",numeric=False,page=False,tool_id="xai",
   quote="Free $ 0 /month (our dated record of the official page; the page could not be re-read on "+D+")"),
 F("perplexity-app","llm","consumer","Perplexity","not_verified","https://www.perplexity.ai/pro",tool_id="perplexity",reason="We could not load Perplexity's plan page on "+D+" and our data lists only Pro and Max, so we claim nothing about a free plan."),
]
# ---------------- LLM: API free tiers ----------------
E += [
 F("gemini-api","llm","api","Gemini API (Google AI Studio)","verified","https://ai.google.dev/gemini-api/docs/pricing",plan="Free tier",price="Free of charge (limited access to certain models)",
   allow="Free input and output tokens on Gemini 4 Hydrogen, Gemini 3.8 Flash and Gemini 3.5 Flash-Lite. Not available on the Free tier: Gemini 4 Carbon, Gemini 4 Neon. The pricing page does not state rate limits.",numeric=False,page=False,tool_id="google",
   other=["Content on the Free tier is used to improve Google's products (the Paid tier is not)."],
   quote="Free — For developers and small projects getting started with the Gemini API. Limited access to certain models. Free input & output tokens. Google AI Studio access. Content used to improve our products."),
 F("cohere-api","llm","api","Cohere (Trial API key)","verified","https://cohere.com/pricing",plan="Trial API key",price="Free calls, rate limited",allow="Free API calls with a Trial key; rate limited (limits not shown on the page text we read)",numeric=False,page=False,tool_id="cohere",
   com=W("no","“not permitted to be used for production or commercial purposes”"),
   quote="API calls made from a Trial API key are free. However, trial keys are rate limited and are not permitted to be used for production or commercial purposes."),
]
for pid,nm in [("openai-api","OpenAI API"),("anthropic-api","Anthropic API"),("xai-api","xAI API"),("mistral-api","Mistral API"),("deepseek-api","DeepSeek API"),("meta-api","Meta Llama API"),("qwen-api","Alibaba Qwen API")]:
    E.append(F(pid,"llm","api",nm,"not_verified","https://rendercost.com/llm/",reason="We have not read this provider's free-tier terms, so we claim nothing."))

BRIEF = {
 "runway": "125 credits, one time", "google-flow": "100 credits a month plus 50 a day", "krea": "100 compute units a day, no card needed", "vidu": "540P at 2 credits/sec, 10 references a month, no commercial use",
 "ltx-studio": "800 credits, one time, personal use only", "heygen": "3 watermarked videos a month, up to 1 minute each", "synthesia": "10 minutes of Studio video a month, watermarked",
 "colossyan": "20 minutes a month with NEO, no card needed", "fliki": "3 credits a month, watermarked, no card needed", "opusclip": "60 credits a month, watermarked",
 "elevenlabs": "10,000 credits a month, no commercial license", "murf": "10 minutes of voice, no commercial rights", "speechify": "10 standard voices, up to 5 files, no card needed",
 "cartesia": "20,000 credits a month, no commercial use", "google-tts": "1 to 4 million free characters a month depending on voice type, billing must be enabled",
 "amazon-polly": "5 million Standard-voice characters a month", "gemini-api-tts": "free of charge on the Gemini API Free tier, limits not stated", "leonardo": "150 fast tokens a day",
 "recraft": "limited credits, 3 generations per style per day, no commercial use", "pika": "no watermark, no commercial license", "higgsfield": "selected models, no monthly credits",
 "hailuo": "one-time trial credits", "wan": "daily check-in credits", "dreamina": "allowance varies by region", "captions": "up to 200 one-time free credits", "capcut": "basic editing tools",
 "adobe-firefly": "limited free daily generations", "ideogram": "images are public", "chatgpt": "limits not stated on the pricing page", "claude": "limited usage every 5 hours and every week",
 "gemini-app": "limited usage, Flow credits 100 a month plus 50 a day", "mistral-chat": "limited messages and web searches", "grok-chat": "limits not stated",
 "gemini-api": "free tokens on Gemini 4 Hydrogen, Gemini 3.8 Flash and Gemini 3.5 Flash-Lite", "cohere-api": "Trial key: free but rate limited, no production or commercial use",
}
for _e in E: _e["brief"] = BRIEF.get(_e["id"], "")

def validate():
    seen=set()
    for e in E:
        assert e["id"] not in seen, e["id"]; seen.add(e["id"])
        assert e["status"] in ("verified","trial","none_listed","not_verified"), e["id"]
        assert e["source_url"].startswith("http"), e["id"]
        if e["status"] in ("verified","trial"): assert e["quote"] and e["allowance"], e["id"]
        if e["status"] in ("none_listed","not_verified"): assert e["reason"], e["id"]
        assert e["checked_at"] in (D, D6, "2026-12-17"), e["id"]
        for k in ("watermark","commercial","card"): assert e[k]["v"] in ("yes","no","paid","n/s"), (e["id"],k)
        if e["page"]: assert e["status"]=="verified" and e["category"] in ("video","voice","image"), e["id"]
validate()
if __name__ == "__main__":
    out = {"schema_version": 1, "checked_at": D, "entries": E}
    json.dump(out, open(os.path.join(ROOT, "data", "free_plans.json"), "w"), indent=1, ensure_ascii=False)
    n = lambda s: sum(1 for e in E if e["status"] == s)
    print(f"OK: {len(E)} free-plan entries ({n('verified')} verified, {n('trial')} trial, {n('none_listed')} none listed, {n('not_verified')} not verified), {sum(1 for e in E if e['page'])} per-tool pages")
