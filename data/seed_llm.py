"""
Text / LLM category (phase 1, 2026-12-06). EVERY number below was read from the provider's own
pricing page or official docs on the check date (raw copies: snapshots/raw/llm_*.txt).
Never add a number without a source URL and the quoted evidence. Ambiguous figures: price None or
under_review=True with a reason (never ranked, never in CSV or schema Offers).
Built by scripts/build_llm.py into data/llm.json + data/llm-prices.csv.
"""
D = "2026-12-06"

def M(id, name, provider, api_id, inp, out, src, ev, cached=None, batch_in=None, batch_out=None, batch_pct=None,
      context=None, context_ev=None, context_src=None, tier=None, kind="mid", under_review=False, review_reason=None, notes=None, checked=D):
    return dict(id=id, name=name, provider=provider, api_id=api_id, input=inp, output=out, cached_input=cached,
                batch_input=batch_in, batch_output=batch_out, batch_discount_pct=batch_pct, context=context,
                context_evidence=context_ev, context_source=context_src, tier=tier, kind=kind, currency="USD",
                source_url=src, evidence=ev, checked_at=checked, under_review=under_review, review_reason=review_reason,
                notes=notes or [])

def PL(id, name, price, billing="monthly", currency="USD", src=None, ev=None, note=None, under_review=False, review_reason=None, region=None, checked=D,
       price_from=False, per=None, segment="personal", promo=None, promo_ends=None, price_label=None, method="curl"):
    """price_from: page says "From $X". per: "user"/"seat" for per-seat team plans. promo: limited-time extra, never the base price.
    price_label: text shown when the page gives no number (e.g. "Custom pricing"). method: how the price was read ("curl" or "browser")."""
    return dict(id=id, name=name, price=price, billing=billing, currency=currency, source_url=src, evidence=ev,
                note=note, under_review=under_review, review_reason=review_reason, region=region, checked_at=checked,
                price_from=price_from, per=per, segment=segment, promo=promo, promo_ends=promo_ends, price_label=price_label, verified_by=method)

def SRC(url, kind, method="curl", status="ok", note=None, checked=D):
    return dict(url=url, kind=kind, fetch_method=method, status=status, note=note, checked_at=checked)

OA_TOK = "https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them"
WORDS_PER_TOKEN_DEFAULT = dict(value=0.75, source_url=OA_TOK, evidence="1 token is approximately three-quarters of a word. 100 tokens are approximately 75 words.")

PROVIDERS = []
MODELS = []
def PR(**kw):
    kw.setdefault("plans", []); kw.setdefault("notes", []); kw.setdefault("words_per_token", None); kw.setdefault("browser_needed", [])
    PROVIDERS.append(kw)

# ================================ OpenAI ================================
U = "https://platform.openai.com/docs/pricing"; UM = "https://platform.openai.com/docs/models/gpt-6.2-sol"
UC = "https://chatgpt.com/pricing"
PR(id="openai", name="OpenAI", website="https://openai.com", consumer="ChatGPT",
   sources=[SRC(U + ".md", "api"), SRC(UC, "plans", "browser", "browser_verified",
            "ChatGPT plan prices are rendered client-side; read in a real browser (no login) on 2026-12-06. Same figures on https://openai.com/chatgpt/pricing/")],
   plans=[PL("free", "Free", 0, src=UC, ev="Free $0 / month", method="browser"),
          PL("go", "Go", 8, src=UC, ev="Go $8 / month", note="The page says this plan may include ads.", method="browser"),
          PL("plus", "Plus", 20, src=UC, ev="Plus $20 / month. Best for advanced work and productivity", note="Per individual.", method="browser"),
          PL("pro", "Pro", 100, src=UC, ev="Pro From $100 / month. Your choice of 3 usage tiers", price_from=True,
             note="Starting price; the page offers 3 usage tiers and we list only the \"From $100\" figure it shows.", method="browser"),
          PL("biz_std_a", "Business Standard", 20, billing="annual", src=UC, ev="Business: Standard $20 per seat / month billed annually", per="seat", segment="business",
             note="Teams of 2–200 seats.", promo="Sign up for ChatGPT Business by Dec 7 and get 2x included usage and fast mode through Dec 31.", promo_ends="2026-12-31", method="browser"),
          PL("biz_std_m", "Business Standard", 25, src=UC, ev="Business: Standard $25 per seat / month billed monthly", per="seat", segment="business",
             note="Teams of 2–200 seats.", promo="Sign up for ChatGPT Business by Dec 7 and get 2x included usage and fast mode through Dec 31.", promo_ends="2026-12-31", method="browser"),
          PL("biz_prem_a", "Business Premium", 100, billing="annual", src=UC, ev="Business: Premium $100 per seat / month billed annually", per="seat", segment="business",
             note="Teams of 2–200 seats.", promo="Sign up for ChatGPT Business by Dec 7 and get 2x included usage and fast mode through Dec 31.", promo_ends="2026-12-31", method="browser"),
          PL("biz_prem_m", "Business Premium", 125, src=UC, ev="Business: Premium $125 per seat / month billed monthly", per="seat", segment="business",
             note="Teams of 2–200 seats.", promo="Sign up for ChatGPT Business by Dec 7 and get 2x included usage and fast mode through Dec 31.", promo_ends="2026-12-31", method="browser"),
          PL("enterprise", "Enterprise", None, src=UC, ev="Enterprise: Custom pricing", segment="business", price_label="Custom pricing", method="browser")],
   notes=["Short context means up to 272K input tokens (including cached input); longer prompts are billed at the long-context rates on the same page.",
          "GPT-Live 1.2 (gpt-live-1.2, checked 2026-12-19) is billed per second at $0.05/min active audio, $0.07/min active audio and video ($0.05 audio + $0.02 while caller shares video), and $0.02/min standby; backend model and tool charges are billed separately.",
          "Regional processing (data residency) endpoints are charged a 10% uplift for models released on or after March 5, 2026."],
   notes_src=U)
OA_CTX = "1,050,000 context window"
for (mid, name, api, i, o, c, bi, bo, kind) in [
    ("gpt-6-3-astra", "GPT-6.3 Astra", "gpt-6.3-astra", 8.00, 40.00, 0.40, 4.00, 20.00, "flagship"),
    ("gpt-6-2-astra", "GPT-6.2 Astra", "gpt-6.2-astra", 8.00, 40.00, 0.40, 4.00, 20.00, "flagship"),
    ("gpt-6-2-sol", "GPT-6.2 Sol", "gpt-6.2-sol", 2.00, 10.00, 0.10, 1.00, 5.00, "mid"),
    ("gpt-6-1-terra", "GPT-6.1 Terra", "gpt-6.1-terra", 1.00, 5.00, 0.05, 0.50, 2.50, "mid"),
    ("gpt-6-luna", "GPT-6 Luna", "gpt-6-luna", 0.10, 0.50, 0.01, 0.05, 0.25, "small")]:
    MODELS.append(M(mid, name, "openai", api, i, o, U, f"{api} | ${i:.2f} | ${o:.2f} | ${c} (short context input / output / cached input, per 1M tokens); Batch: ${bi:.2f} | ${bo:.2f}",
                    cached=c, batch_in=bi, batch_out=bo, batch_pct=50, context=1050000, context_ev=OA_CTX,
                    context_src=f"https://platform.openai.com/docs/models/{api}", tier="short context (up to 272K input tokens)", kind=kind, checked="2026-12-14",
                    notes=({"gpt-6-3-astra": ["Long context (>272,000 input tokens, including cached input): Standard $16.00 input, $0.80 cached input, $60.00 output per 1M tokens (2x input, 1.5x output); Batch $8.00 / $0.40 / $30.00; Priority $32.00 / $1.60 / $120.00. Source: https://platform.openai.com/docs/pricing, checked 2026-12-18."],
                             "gpt-6-2-astra": ["Ultrafast mode (promo): $24.00 input, $1.20 cached input, $120.00 output per 1M tokens (Short <=272K), 3x the Standard rate; Long (>272K) Ultrafast is $48.00 / $2.40 / $180.00. Promotional Ultrafast pricing ends February 28, 2027 (Pacific time); starting March 1, 2027, Ultrafast costs 6x the Standard rate for this model. Source: https://platform.openai.com/docs/pricing, checked 2026-12-18."],
                             "gpt-6-2-sol": ["Long context (>272,000 input tokens, including cached input): Standard $4.00 input, $0.20 cached input, $15.00 output per 1M tokens (2x input, 1.5x output); Batch $2.00 / $0.10 / $7.50; Priority $8.00 / $0.40 / $30.00. Source: https://platform.openai.com/docs/pricing, checked 2026-12-18.",
                                             "Ultrafast mode (promo): $6.00 input, $0.30 cached input, $30.00 output per 1M tokens (Short <=272K), 3x the Standard rate; Long (>272K) Ultrafast is $12.00 / $0.60 / $45.00. Promotional Ultrafast pricing ends February 28, 2027 (Pacific time); starting March 1, 2027, Ultrafast costs 6x the Standard rate for this model. Source: https://platform.openai.com/docs/pricing, checked 2026-12-18."],
                             "gpt-6-1-terra": ["Long context (>272,000 input tokens, including cached input): Standard $2.00 input, $0.10 cached input, $7.50 output per 1M tokens (2x input, 1.5x output); Batch $1.00 / $0.05 / $3.75; Priority $4.00 / $0.20 / $15.00. Source: https://platform.openai.com/docs/pricing, checked 2026-12-18."],
                             "gpt-6-luna": ["Long context (>272,000 input tokens, including cached input): Standard $0.20 input, $0.02 cached input, $0.75 output per 1M tokens (2x input, 1.5x output); Batch $0.10 / $0.01 / $0.375; Priority $0.40 / $0.04 / $1.50. Source: https://platform.openai.com/docs/pricing, checked 2026-12-18."]}.get(mid, []))))

# ================================ Anthropic ================================
U = "https://docs.anthropic.com/en/docs/about-claude/pricing"; UM = "https://docs.anthropic.com/en/docs/about-claude/models/overview"
UP = "https://claude.com/pricing"
PR(id="anthropic", name="Anthropic", website="https://www.anthropic.com", consumer="Claude",
   sources=[SRC(U + ".md", "api"), SRC(UP, "plans", "curl")],
   words_per_token=dict(value=0.555, source_url=UM, evidence="1M tokens is roughly 555k words or 2.5M Unicode characters on the current tokenizer (introduced with Claude Opus 4.7)"),
   plans=[PL("free", "Free", 0, src=UP, ev="$0 Free for everyone"),
          PL("pro_m", "Pro", 20, src=UP, ev="$20 if billed monthly."),
          PL("pro_a", "Pro", 17, billing="annual", src=UP, ev="$17 Per month with annual subscription discount ($200 billed up front)."),
          PL("max_m", "Max", 100, src=UP, ev="Max $100 ... Both plans are billed monthly. 5x Pro usage; $100 a month in API credits"),
          PL("ultra_m", "Ultra", 200, src=UP, ev="Ultra $200 ... Both plans are billed monthly. 10x Pro usage every week; $200 a month in API credits")],
   notes=["Batch API requests are 50% off. Prompt cache reads cost 10% of the base input price (2.5% on Fable 5.2, 5% on Opus 5.6, Opus 5.5, Sonnet 5.6 and Sonnet 5.5).",
          "US-only inference (inference_geo: \"us\") applies a 1.1x multiplier on Claude 4.6 and later models.",
          "Claude 4.7 and later models use a newer tokenizer that produces about 30 percent more tokens for the same text."],
   notes_src=U)
for (mid, name, i, o, c, bi, bo, kind, tier, chk, mnotes) in [
    ("claude-fable-5-2", "Claude Fable 5.2", 8, 40, 0.20, 4, 20, "flagship", None, None, []),
    ("claude-opus-5-6", "Claude Opus 5.6", 4, 20, 0.20, 2, 10, "flagship", None, "2026-12-22",
     ["Fast mode (up to 2.5x higher output tokens per second across the full 1M context window): $8 input / $40 output per 1M tokens (2x base). Prompt caching and US-only data residency multipliers stack on top; not available with Batch API. Source: https://platform.claude.com/docs/en/about-claude/pricing, checked 2026-12-22."]),
    ("claude-opus-5-5", "Claude Opus 5.5", 4, 20, 0.20, 2, 10, "flagship", None, None, []),
    ("claude-sonnet-5-6", "Claude Sonnet 5.6", 2, 10, 0.10, 1, 5, "mid", None, "2026-12-22", []),
    ("claude-sonnet-5-5", "Claude Sonnet 5.5", 2, 10, 0.10, 1, 5, "mid", None, None, []),
    ("claude-haiku-5-5", "Claude Haiku 5.5", 0.10, 0.50, 0.01, 0.05, 0.25, "small", "prompts up to 100,000 tokens", None,
     ["Prompts over 100,000 tokens cost $0.50 input / $2.50 output per MTok."])]:
    MODELS.append(M(mid, name, "anthropic", None, i, o, U,
                    f"{name}{' (for prompts up to 100,000 tokens)' if tier else ''} | ${i} / MTok input | cache hits ${c} / MTok | ${o} / MTok output; Batch ${bi} / ${bo}",
                    cached=c, batch_in=bi, batch_out=bo, batch_pct=50, context=1000000, context_ev="Context window | 1M tokens | 1M tokens | 1M tokens | 1M tokens",
                    context_src=UM, tier=tier, kind=kind, checked=chk or D, notes=mnotes))

# ================================ Google Gemini ================================
U = "https://ai.google.dev/gemini-api/docs/pricing"; UP = "https://gemini.google/subscriptions/"
PR(id="google", name="Google Gemini", website="https://ai.google.dev", consumer="Gemini app (Google AI plans)",
   sources=[SRC(U + ".md.txt", "api", note="markdown copy of the pricing page; the HTML version yields no price text after cleanup"), SRC(UP, "plans", "curl")],
   plans=[PL("free", "Free", 0, src=UP, ev="Free $0/mo", region="United States"),
          PL("ai_plus", "Google AI Plus", 4.99, src=UP, ev="Google AI Plus $4.99/mo", region="United States"),
          PL("ai_pro", "Google AI Pro", 19.99, src=UP, ev="Google AI Pro $19.99/mo", region="United States"),
          PL("ai_ultra_5x", "Google AI Ultra 5x", 99.99, src=UP, ev="Google AI Ultra 5x $99.99/mo", region="United States"),
          PL("ai_ultra_20x", "Google AI Ultra 20x", 199.99, src=UP, ev="Google AI Ultra 20x $199.99/mo", region="United States"),
          PL("team_std_a", "Gemini Team Standard", 20, billing="annual", src=UP, ev="Team Standard: Starting at $20 USD per seat per month, billed annually. $25 if billed monthly.", region="United States", per="seat", segment="business", note="Teams and small businesses, up to 200 seats.", checked="2026-12-14"),
          PL("team_std_m", "Gemini Team Standard", 25, src=UP, ev="Team Standard: Starting at $20 USD per seat per month, billed annually. $25 if billed monthly.", region="United States", per="seat", segment="business", note="Teams and small businesses, up to 200 seats.", checked="2026-12-14"),
          PL("team_prem_a", "Gemini Team Premium", 100, billing="annual", src=UP, ev="Team Premium: Starting at $100 USD per seat per month, billed annually. $125 if billed monthly. 5x more usage", region="United States", per="seat", segment="business", note="Teams and small businesses, up to 200 seats.", checked="2026-12-14"),
          PL("team_prem_m", "Gemini Team Premium", 125, src=UP, ev="Team Premium: Starting at $100 USD per seat per month, billed annually. $125 if billed monthly. 5x more usage", region="United States", per="seat", segment="business", note="Teams and small businesses, up to 200 seats.", checked="2026-12-14")],
   notes=["Paid tier includes the Batch API at a 50% cost reduction.", "Prices shown are the Paid Tier of the Gemini Developer API (Google AI Studio).",
          "Gemini Live Duplex 1 (gemini-live-duplex-1, full-duplex audio-visual model on v1beta via the Live Interactions API) is billed by session time, not per token: $0.09 per minute of audio and $0.105 per minute of audio + video at 1 FPS, billed per second, plus thinking tokens at $1.50 input and $7.50 output per 1M ($0.075 cached). A $0.02 per minute standby rate is listed as coming soon. Google's example: a 10-minute audio-only call costs $0.90 for session time plus thinking tokens. WebRTC sessions that end with no conversation are charged a 15-second minimum (checked 2026-12-17).",
          "Gemini 4 Argon, which Google had marked as deprecated, is no longer listed on the pricing page as of 2026-12-17. It was never part of our ranked Gemini models."],
   notes_src=U)
G_B = "Paid: Batch API (50% cost reduction)"
MODELS += [
  M("gemini-4-carbon", "Gemini 4 Carbon", "google", "gemini-4-carbon", 4.00, 20.00, U, "Gemini 4 Carbon | Input price $4.00 | Output price (including thinking tokens) $20.00 | Context caching price $0.20", cached=0.20, batch_pct=50, kind="flagship", notes=["Not available on the Free tier."]),
  M("gemini-4-neon", "Gemini 4 Neon", "google", "gemini-4-neon", 3.00, 15.00, U, "Gemini 4 Neon | Input price $3.00 | Output price $15.00 | Context caching price $0.15", cached=0.15, batch_pct=50, context=1000000, context_ev="featuring a unified 1M-token context window", context_src=U, kind="flagship"),
  M("gemini-4-hydrogen", "Gemini 4 Hydrogen", "google", "gemini-4-hydrogen", 1.50, 7.50, U, "Gemini 4 Hydrogen | Input price $1.50 | Output price $7.50 | Context caching price $0.075; Free Tier: Free of charge", cached=0.075, batch_pct=50, context=1000000, context_ev="featuring a unified 1M-token context window", context_src=U, kind="mid", notes=["Also on the Free tier (free of charge, content used to improve Google products)."]),
  M("gemini-3-8-flash", "Gemini 3.8 Flash", "google", "gemini-3.8-flash", 0.75, 3.75, U, "Input price $0.75 through December 31, 2026. $1.50 starting January 1, 2027. Output price $3.75 through December 31, 2026. $7.50 starting January 1, 2027.", cached=0.075, batch_pct=50, kind="small",
    notes=["Scheduled change on the official page: input $1.50 and output $7.50 per 1M tokens starting January 1, 2027 (double today's rates)."]),
  M("gemini-live-1", "Gemini Live 1", "google", "gemini-live-1", 0.75, 4.50, U, "Gemini Live 1 (gemini-live-1) | Paid Tier, per 1M tokens in USD | Input price $0.75 (text), $3.00 or $0.005/min (audio), $1.00 or ~$0.015/min (image/video at 1 FPS) | Output price (including thinking tokens) $4.50 (text), $12.00 or $0.018/min (audio) | Context caching price $0.0375 (text), $0.15 (audio), $0.05 (image/video); Free Tier: Free of charge", cached=0.0375, kind="mid", checked="2026-12-17",
    notes=["Real-time conversational audio and video model (Live Interactions API over WebRTC and WebSocket, and BidiGenerateContent). The input and output prices shown are the text rates.",
           "Audio: $3.00 per 1M input tokens (about $0.005 per minute) and $12.00 per 1M output tokens (about $0.018 per minute). Image/video input at 1 FPS: $1.00 per 1M tokens (about $0.015 per minute).",
           "Context caching is implicit only (95% discount): $0.0375 text, $0.15 audio, $0.05 image/video per 1M tokens. Also available on the Free tier (free of charge).",
           "Added 2026-12-17, when it first appeared on Google's pricing page."]),
  M("gemini-3-5-flash-lite", "Gemini 3.5 Flash-Lite", "google", "gemini-3.5-flash-lite", 0.30, 2.50, U, "Gemini 3.5 Flash-Lite | Input price $0.30 (text / image / video / audio) | Output price $2.50 | Context caching price $0.03", cached=0.03, batch_pct=50, kind="small"),
]

# ================================ xAI ================================
U = "https://docs.x.ai/docs/models"; UP = "https://x.ai/grok"
PR(id="xai", name="xAI Grok", website="https://x.ai", consumer="Grok (X subscription)",
   sources=[SRC(U, "api"), SRC(UP, "plans", "curl")],
   plans=[PL("free", "Free", 0, src=UP, ev="Free $ 0 /month"),
          PL("plus", "Plus", 8, src=UP, ev="Plus $ 8 /month ... Grok Chat, Grok Build, Grok API access", note="Plus, Premium, Super and Ultra are X subscriptions that include Grok."),
          PL("premium", "Premium", 30, src=UP, ev="Premium $ 30 /month ... 4x more usage compared to Plus"),
          PL("super", "Super", 100, src=UP, ev="Super $ 100 /month ... 15x more usage compared to Plus"),
          PL("ultra", "Ultra", 200, src=UP, ev="Ultra $ 200 /month ... 50x more usage compared to Plus")],
   notes=["Models listed with two rows use long context pricing: requests whose prompt reaches 200K tokens are billed at the higher rate for all tokens.",
          "Not every model accepts Batch API requests; xAI lists batch support on each model page (not on the pricing table)."],
   notes_src=U)
MODELS += [
  M("grok-4-7", "Grok 4.7", "xai", "grok-4.7", 2.00, 6.00, U, "grok-4.7 (< 200k prompt tokens) | 500k | $2.00 | $0.50 | $6.00", cached=0.50, context=500000, context_ev="grok-4.7 | Context 500k", context_src=U, tier="prompts under 200K tokens", kind="flagship", notes=["Prompts of 200K tokens or more: $4.00 input / $12.00 output per 1M tokens."]),
  M("grok-4-3", "Grok 4.3", "xai", "grok-4.3", 1.25, 2.50, U, "grok-4.3 (< 200k prompt tokens) | 1M | $1.25 | $0.20 | $2.50", cached=0.20, context=1000000, context_ev="grok-4.3 | Context 1M", context_src=U, tier="prompts under 200K tokens", kind="mid", notes=["Prompts of 200K tokens or more: $2.50 input / $5.00 output per 1M tokens."]),
]

# ================================ Mistral ================================
U = "https://mistral.ai/pricing"; UL = "https://docs.mistral.ai/models/mistral-large-4-0"; US = "https://docs.mistral.ai/models/model-cards/mistral-small-4-0-26-03"
PR(id="mistral", name="Mistral AI", website="https://mistral.ai", consumer="Mistral Vibe (formerly Le Chat)",
   sources=[SRC(U, "plans", "curl", checked="2026-12-23"), SRC(UL, "api", "curl"), SRC(US, "api", "curl"), SRC("https://docs.mistral.ai/inference/pricing", "api", "curl")],
   plans=[PL("free", "Free", 0, src=U, ev="Free: Limited messages and web searches"),
          PL("pro", "Pro", 14.99, src=U, ev="Pro $14.99 /mo Excluding taxes", note="Excluding taxes. USD shown; the page also offers EUR. (An earlier read of this page also listed a $5.99 / month student price; the page no longer shows it as of 2026-12-14.)", method="browser"),
          PL("max", "Max", 74.99, src=U, ev="Max - For heavy, all-day use of Vibe. $74.99 /mo Excluding taxes. 5x Pro's usage in Vibe, in the CLI, IDE, or on web.", note="Excluding taxes. Includes everything in Pro, Mistral 5 Flash and Nano, faster responses, priority access at peak times, and 5x Pro's usage in Vibe (CLI, IDE, or web).", checked="2026-12-23"),
          PL("team", "Team", 24.99, src=U, ev="Team – Secure, collaborative workspace for teams building with AI. $24.99 /user/mo Excluding taxes. Up to 30GB of storage /user",
             per="user", segment="business", method="browser",
             note="Excluding taxes. The same card also shows \"$50 /mo\" next to \"Users\" and the Get Team button, without saying how many seats that covers; the official per-user price is $24.99.")],
   notes=["Batch processing reduces the price by 50%; cached input tokens reduce input cost by up to 90% (pricing page FAQ)."], notes_src=U)
MODELS += [
  M("mistral-large-4", "Mistral Large 4", "mistral", "mistral-large-4-0", 0.70, 2.10, UL, "Context 1M | Input (/M Tokens) $0.7 | Cached input (/M Tokens) $0.07 | Output (/M Tokens) $2.1",
    cached=0.07, batch_pct=50, context=1000000, context_ev="Context 1M", context_src=UL, kind="flagship",
    notes=["Price from the Large 4 docs table (Standard tab, Prices /M Tokens), confirmed in a browser on docs.mistral.ai/inference/pricing and the model page.",
           "The FAQ on mistral.ai/pricing says \"Mistral Large costs $0.5 /M tokens in and $1.5 /M tokens out\". That line names \"Mistral Large\", not Large 4, and its figures match the Magistral Small row of the docs table, so we treat it as a different or older model name and use the Large 4 table."]),
  M("mistral-small-4", "Mistral Small 4", "mistral", "mistral-small-4-0-26-03", 0.15, 0.60, US, "Context 256K | Input (/M Tokens) $0.15 | Output (/M Tokens) $0.6",
    batch_pct=50, context=256000, context_ev="Context 256K", context_src=US, kind="small"),
  M("mistral-5-flash", "Mistral 5 Flash", "mistral", "mistral-5-flash", 0.21, 0.60, "https://docs.mistral.ai/inference/pricing",
    "Mistral 5 Flash | Input $0.21 | Cached input $0.025 | Output $0.6 (/M Tokens, Standard)",
    cached=0.025, batch_pct=50, context=1000000, context_ev="Context window 1M (Max output 256K), Public Preview",
    context_src="https://docs.mistral.ai/models/mistral-5-flash", kind="mid", checked="2026-12-18"),
  M("mistral-5-nano", "Mistral 5 Nano", "mistral", "mistral-5-nano", 0.105, 0.30, "https://docs.mistral.ai/inference/pricing",
    "Mistral 5 Nano | Input $0.105 | Cached input $0.0125 | Output $0.3 (/M Tokens, Standard)",
    cached=0.0125, batch_pct=50, context=1000000, context_ev="Context window 1M (Max output 256K), Public Preview",
    context_src="https://docs.mistral.ai/models/mistral-5-nano", kind="small", checked="2026-12-18"),
]

# ================================ DeepSeek ================================
U = "https://api-docs.deepseek.com/quick_start/pricing"
PR(id="deepseek", name="DeepSeek", website="https://www.deepseek.com", consumer=None,
   sources=[SRC(U, "api", checked="2026-12-15")],
   notes=["Off-peak rates are half of the peak rates. Peak hours are 01:00-04:00 and 06:00-10:00 UTC, Monday through Friday (excluding Chinese public holidays); all other hours are off-peak. We rank on the peak (higher) price.", "Other billed items on the same page (checked 2026-12-15): Search API and Fetch API $0.75 per 1,000 successful requests; file parsing and OCR $0.225 per 1,000 pages; text to speech $0.45 per 10,000 characters (limited-time 50% off: $0.225); speech to text $0.116 per hour of audio (limited-time 50% off: $0.058)."],
   notes_src=U)
MODELS += [
  M("deepseek-flash", "DeepSeek V4.1 Flash", "deepseek", "deepseek-flash", 0.30, 1.20, U, "deepseek-flash | 1M INPUT TOKENS (CACHE MISS) PEAK $0.3 (OFF-PEAK $0.15) | 1M OUTPUT TOKENS PEAK $1.2 (OFF-PEAK $0.6) | CACHE HIT PEAK $0.006",
    checked="2026-12-15", cached=0.006, context=1000000, context_ev="CONTEXT LENGTH 1M (row shared by both models)", context_src=U, tier="peak hours (off-peak is half)", kind="small",
    notes=["Off-peak: $0.15 input, $0.60 output, $0.003 cached input per 1M tokens."]),
  M("deepseek-v4-pro", "DeepSeek V4 Pro", "deepseek", "deepseek-v4-pro", 1.32, 3.96, U, "deepseek-v4-pro | CACHE MISS PEAK $1.32 (OFF-PEAK $0.66) | OUTPUT PEAK $3.96 (OFF-PEAK $1.98) | CACHE HIT PEAK $0.044",
    checked="2026-12-15", cached=0.044, context=1000000, context_ev="CONTEXT LENGTH 1M (row shared by both models)", context_src=U, tier="peak hours (off-peak is half)", kind="mid",
    notes=["Off-peak: $0.66 input, $1.98 output, $0.022 cached input per 1M tokens."]),
]

# ================================ Meta ================================
U = "https://dev.meta.ai/products/meta-model-api"; UD = "https://dev.meta.ai/docs/pricing-rate-limits"
PR(id="meta", name="Meta (Muse)", website="https://dev.meta.ai", consumer=None,
   sources=[SRC(U, "api"), SRC(UD, "api")],
   notes=["Meta sells its own Muse models on Meta Model API, so no third-party Llama host is used here.",
          "Contributor mode (Muse Spark 1.2 and 1.3 only) was far cheaper but let Meta train on your prompts and outputs; we list Standard mode. Since December 16, 2026 Contributor mode is no longer available on Model API: muse-spark-1.3-contributor and muse-spark-1.2-contributor were removed and requests to them fail (checked 2026-12-17).",
          "No long-context premium on Muse Wonder, Muse Spark and Muse Ember 1.1; Muse Ember 1.0 bills requests over 200K input tokens at higher rates.",
          "Muse Realtime Voice (muse-realtime-voice-1.0) is billed by session time, not per character or per token: $0.02 per minute of session time. Session time is the wall-clock time a session is connected, from the handshake until the socket closes, metered per second, and the time when nobody is speaking counts too. With server-side delegation, the Muse model's calls are billed separately: tokens at the chosen model's token prices, and each web_search query at the web search rate ($2.50 per 1,000 search queries). It is a voice-conversation session price, so it is not compared with per-character text-to-speech prices (checked 2026-12-18).",
          "Muse Image 1.0 (muse-image-1.0) and Muse Image 2.0 (muse-image-2.0) cost $0.01 per generated image. See our Meta Muse Image pricing page (checked 2026-12-18).",
          "Code execution: no charge for running code until 11:59pm UTC on January 15, 2027, during a pilot. A request that uses the code_interpreter tool bills its tokens at the model's rates (checked 2026-12-18).",
],
   notes_src=UD)
MODELS += [
  M("muse-wonder-1", "Muse Wonder 1.0", "meta", "muse-wonder-1.0", 4.00, 20.00, U, "muse-wonder-1.0 Available in Model API and Muse Code. 1M $4.00 $0.20 $20.00", cached=0.20, context=1000000, context_ev="Context window 1M", context_src=U, kind="flagship"),
  M("muse-spark-1-3", "Muse Spark 1.3", "meta", "muse-spark-1.3", 1.25, 4.25, U, "muse-spark-1.3 Not used to improve our products. 1M $1.25 $0.15 $4.25", cached=0.15, context=1000000, context_ev="Context window 1M", context_src=U, kind="mid",
    notes=["Contributor mode (muse-spark-1.3-contributor) was $0.10 input, $0.002 cached, $0.20 output per 1M tokens, in exchange for training rights on your content. It was removed from Model API and Muse Code pay-as-you-go on December 16, 2026; requests to it fail. Muse Spark 1.3 remains available in Standard mode at the listed rates (checked 2026-12-17)."]),
  M("muse-ember-1", "Muse Ember 1.0", "meta", "muse-ember-1.0", 0.10, 0.50, U, "muse-ember-1.0 <200k context 1M $0.10 $0.004 $0.50", cached=0.004, context=1000000, context_ev="Context window 1M", context_src=U, tier="requests under 200K input tokens", kind="small",
    notes=["Over 200K input tokens: $0.30 input, $0.012 cached, $1.50 output per 1M tokens."]),
  M("muse-ember-1-1", "Muse Ember 1.1", "meta", "muse-ember-1.1", 0.07, 0.35, U, "muse-ember-1.1 1M $0.07 $0.002 $0.35", cached=0.002, context=1000000, context_ev="Context window 1M", context_src=U, kind="small", checked="2026-12-14",
    notes=["Was free on Meta Model API from December 8 until 11:59pm Pacific Time on December 15, 2026 (rate limited to 150 RPM and 3,000,000 TPM while free). Since then the listed rates apply; on 2026-12-17 the page no longer shows the free offer and lists 3,000 RPM and 4,000,000 TPM for muse-ember-1.1.",
           "No long-context rates: the same price at any context length (Muse Ember 1.0 charges more above 200K input tokens)."]),
]

# ================================ MiniMax ================================
U = "https://platform.minimax.io/docs/guides/pricing"
PR(id="minimax", name="MiniMax", website="https://www.minimax.io", consumer=None,
   sources=[SRC(U, "api", note="MiniMax API Platform pricing overview (same page the Hailuo collector watches as hailuo__2)")],
   notes=["All prices are in USD, pay-as-you-go. The page lists input, output and prompt caching read prices per 1M tokens.",
          "US Hosting (by partners) is a dedicated U.S.-based inference endpoint (api-us.minimax.io, pay-as-you-go only) and costs more than the standard rates: MiniMax-M4 $1.20 input / $4.65 output / $0.075 cached read, MiniMax-M4-Highspeed $2.40 / $9.30 / $0.15 per 1M tokens. We rank the standard rates (checked 2026-12-18).",
          "MiniMax-M3.1-Flash is listed at $0.15 input / $0.60 output / $0.015 cached read per 1M tokens (checked 2026-12-18).",
          "Legacy model MiniMax-M3 is marked \"Permanent 50% off\": standard tier $0.30 input / $1.20 output / $0.06 cached read per 1M tokens up to 512k input tokens (list $0.60 / $2.40 / $0.12), and $0.60 / $2.40 / $0.12 above 512k (list $1.20 / $4.80 / $0.24). Priority tier costs 1.5 times the Standard rate. Legacy models are not ranked here (checked 2026-12-18).",
          "MiniMax also resells DeepSeek-Flash (current model version DeepSeek-V4.1-Flash-1214): peak $0.30 input / $1.20 output / $0.006 cached read, off-peak $0.15 / $0.60 / $0.003 per 1M tokens. This is another lab's model, so it is not ranked as a MiniMax model here (checked 2026-12-18).",
          "The page estimates that approximately 750 English words consume 1000 tokens."],
   notes_src=U)
MODELS += [
  M("minimax-m4", "MiniMax-M4", "minimax", "MiniMax-M4", 0.80, 3.10, U, "Official Models | MiniMax-M4 | $0.80 | $3.10 | $0.05 (Input / Output / Prompt caching Read, $ / M tokens)", cached=0.05, kind="mid", checked="2026-12-18",
    notes=["US Hosting (by partners), dedicated U.S.-based endpoint api-us.minimax.io: $1.20 input, $4.65 output, $0.075 cached read per 1M tokens."]),
  M("minimax-m4-highspeed", "MiniMax-M4-Highspeed", "minimax", "MiniMax-M4-Highspeed", 1.60, 6.20, U, "Official Models | MiniMax-M4-Highspeed | $1.60 | $6.20 | $0.10 (Input / Output / Prompt caching Read, $ / M tokens)", cached=0.10, kind="mid", checked="2026-12-18",
    notes=["US Hosting (by partners), dedicated U.S.-based endpoint api-us.minimax.io: $2.40 input, $9.30 output, $0.15 cached read per 1M tokens."]),
  M("minimax-m3-1-flash", "MiniMax-M3.1-Flash", "minimax", "MiniMax-M3.1-Flash", 0.15, 0.60, U, "Official Models | MiniMax-M3.1-Flash | $0.15 | $0.60 | $0.015 (Input / Output / Prompt caching Read, $ / M tokens)", cached=0.015, kind="small", checked="2026-12-18"),
]

# ================================ Alibaba Qwen ================================
U = "https://www.alibabacloud.com/help/en/model-studio/model-pricing"
PR(id="qwen", name="Alibaba Qwen", website="https://www.alibabacloud.com/product/modelstudio", consumer=None,
   sources=[SRC(U, "api")],
   notes=["Prices are for the Singapore (International) deployment of Alibaba Cloud Model Studio; Beijing prices differ.",
          "Context caching gives an input discount, but the page does not print a cached-input price for these models.",
          "Model Studio also resells third-party models (Singapore, International deployment, per 1M tokens, checked 2026-12-17): kimi-k3.1-pro-prime $4 input ($0.2 cache hit) / $20 output; glm-5.3-prime $2.80 / $8.80 (non-thinking and thinking modes, no tiered pricing); deepseek-v4.1-flash-1214 peak $0.3 / $1.2, off-peak $0.15 / $0.6. In China (Beijing) the same models are $3.674 / $19.222, $2.262 / $7.914 and peak $0.283 / $1.131. These are other labs' models, so they are not ranked as Qwen models here."],
   notes_src=U)
MODELS += [
  M("qwen4-max", "Qwen4 Max", "qwen", "qwen4-max", 1.50, 4.50, U, "Singapore: qwen4-max | International | Non-thinking and thinking modes | 0<Token≤1M | $1.5 | $4.5", tier="Singapore (International), 0-1M input tokens", kind="flagship"),
  M("qwen3-8-flash", "Qwen3.8 Flash", "qwen", "qwen3.8-flash", 0.15, 0.47, U, "Singapore: qwen3.8-flash | International | 0<Token≤1M | $0.15 | $0.47", tier="Singapore (International), 0-1M input tokens", kind="small"),
]

# ================================ Perplexity ================================
U = "https://docs.perplexity.ai/docs/agent-api/models"; UPP = "https://www.perplexity.ai/pro"
PR(id="perplexity", name="Perplexity", website="https://www.perplexity.ai", consumer="Perplexity",
   sources=[SRC(U + ".md", "api"), SRC(UPP, "plans", "browser", "browser_verified", "returns HTTP 403 to plain fetches; read in a real browser (no login) on 2026-12-06")],
   plans=[PL("pro_a", "Pro", 17, billing="annual", src=UPP, ev="Pro $17 /month when billed annually", method="browser",
             note="For personal use only. The page shows only the annual-billing price (no monthly price, no yearly total).", promo="+$40 bonus Computer credits (limited time)"),
          PL("max_a", "Max", 167, billing="annual", src=UPP, ev="Max $167 /month when billed annually", method="browser",
             note="For personal use only. The page shows only the annual-billing price (no monthly price, no yearly total).", promo="+$350 bonus Computer credits (limited time)")],
   notes=["The Agent API also resells other providers' models; web_search tool calls cost $0.0025 each on top of tokens."], notes_src="https://docs.perplexity.ai/guides/pricing")
MODELS += [
  M("perplexity-sonar", "Perplexity Sonar", "perplexity", "perplexity/sonar", 0.25, 2.50, U, "`perplexity/sonar` | 0.25 | 2.50 | 0.0625 (Input / Output / Cache read, $ per 1M)", cached=0.0625, kind="small"),
]

# ================================ Cohere ================================
U = "https://cohere.com/pricing"
PR(id="cohere", name="Cohere", website="https://cohere.com", consumer=None,
   sources=[SRC("https://docs.cohere.com/docs/command-r", "api", "curl"),
            SRC(U, "api", "browser", "browser_verified", "model prices sit in a tab (Generative models) rendered in the browser; read in a real browser on 2026-12-06")],
   notes=["Trial API keys are free but rate limited and not for production use.",
          "Legacy prices for existing customers only (pricing page FAQ): Command R 03-2024 is $0.50 input / $1.50 output per 1M tokens; Command R+ 08-2024 is $2.50 / $10.00. The current Command R is $0.15 / $0.60."],
   notes_src=U)
MODELS += [
  M("cohere-command-r", "Command R", "cohere", "command-r", 0.15, 0.60, U, "Generative models: Command R, Input $0.15 / 1M tokens, Output $0.60 / 1M tokens (pricing page, browser-checked); docs: Pricing Input $ 0.15 / 1M tokens Output $ 0.6 / 1M tokens, Context Window: 128,000 tokens",
    context=128000, context_ev="Context Window: 128,000 tokens", context_src="https://docs.cohere.com/docs/command-r", kind="small"),
]
