"""
Hand-curated seed data (phase 1). EVERY number below was read from the vendor's own
pricing page / official docs on CHECKED (see snapshots/raw/ for the fetched copy).
Never add a number here without a source URL and the quoted evidence.
Run scripts/build_data.py to turn this into data/tools.json + data/costs.json.
"""
CHECKED = "2026-12-05"      # default check date of the first collection pass
D2 = "2026-12-06"           # browser pass (rendered pages): records below carry this date explicitly
D4 = "2026-12-14"          # collector-review pass: only the records that changed carry this date
D5 = "2026-12-15"          # collector-review pass 2026-12-15: only the records that changed carry this date
D6 = "2026-12-16"          # collector-review pass 2026-12-16: only the records that changed carry this date
D7 = "2026-12-17"          # collector-review pass 2026-12-17: only the records that changed carry this date
D8 = "2026-12-18"          # collector-review pass 2026-12-18: only the records that changed carry this date
D9 = "2026-12-19"          # collector-review pass 2026-12-19: only the records that changed carry this date
D10 = "2026-12-22"         # collector-review pass 2026-12-22: only the records that changed carry this date
D11 = "2026-12-23"         # collector-review pass 2026-12-23: only the records that changed carry this date
D12 = "2026-12-25"         # collector-review pass 2026-12-25: only the records that changed carry this date
D13 = "2026-12-26"         # collector-review pass 2026-12-26: only the records that changed carry this date
D14 = "2026-12-27"         # collector-review pass 2026-12-27: only the records that changed carry this date
D15 = "2026-12-29"         # collector-review pass 2026-12-29: only the records that changed carry this date
D16 = "2026-12-30"         # collector-review pass 2026-12-30: only the records that changed carry this date
D16 = "2026-12-30"         # content-quality pass 2026-12-30 (just after midnight Berlin): official pricing pages re-read in a browser; only new facts carry this date
D17 = "2026-12-31"         # collector-review pass 2026-12-31: only the records that changed carry this date
D18 = "2027-01-01"         # owner-approved addition 2027-01-01: Qwen Image and Qwen speech recognition; official Alibaba Model Studio pricing
SITE_CHECKED = D2           # date label of the index point written by build_data.py; the site-wide "data last checked" date is computed from the newest recorded check date (see build_data.py)

def P(id, name, price, currency="USD", billing="monthly", credits=None, credit_unit="credits",
      list_price=None, promo_price=None, promo_note=None, promo_ends=None, src=None, ev=None, note=None, checked=None):
    return dict(id=id, name=name, billing=billing, price=price, currency=currency, list_price=list_price,
                promo_price=promo_price, promo_note=promo_note, promo_ends=promo_ends,
                credits_per_month=credits, credit_unit=credit_unit, source_url=src, evidence=ev,
                checked_at=checked or CHECKED, note=note)

def R(id, label, per, credits=None, money=None, currency="USD", approx=False, src=None, ev=None, model=None, resolution=None, audio=None, checked=None):
    """unit rate: either credits per `per` (subscription credits) or money per `per` (API price)."""
    return dict(id=id, label=label, model=model, resolution=resolution, audio=audio, per=per,
                credits=credits, money=money, currency=currency, approx=approx,
                source_url=src, evidence=ev, checked_at=checked or CHECKED)

def C(id, label, unit, method, plan=None, rate=None, seconds_per=None, minutes_included=None,
      images_included=None, headline=False, assumptions="", promo=False, approx=False):
    """calculation recipe; evaluated by scripts/build_data.py (no number typed by hand)."""
    return dict(id=id, label=label, unit=unit, method=method, plan=plan, rate=rate, seconds_per=seconds_per,
                minutes_included=minutes_included, images_included=images_included,
                headline=headline, assumptions=assumptions, promo=promo, approx=approx)

def G(text, src, checked=None):
    return dict(text=text, source_url=src, checked_at=checked or CHECKED)

def S(url, kind, method, status, note=None, snapshot=None, checked=None):
    return dict(url=url, kind=kind, fetch_method=method, status=status, note=note, snapshot=snapshot, checked_at=checked or CHECKED)

TOOLS = []
def T(**kw):
    kw.setdefault("plans", []); kw.setdefault("rates", []); kw.setdefault("calcs", []); kw.setdefault("gotchas", [])
    kw.setdefault("affiliate", {"allowed": True, "url": None, "note": "placeholder - no program joined yet"})
    kw.setdefault("categories", [kw["category"]])
    TOOLS.append(kw)

# ============================ VIDEO: GENERATORS ============================
U = "https://runwayml.com/pricing"; UA = "https://docs.dev.runwayml.com/guides/pricing/"
T(id="runway", name="Runway", category="video", subtype="generator", website="https://runwayml.com",
  status="verified",
  sources=[S(U, "plans", "curl", "ok", snapshot="runway"), S(UA, "api", "curl", "ok", snapshot="runway_api")],
  plans=[P("free","Free",0,credits=None,src=U,ev="$0/month, 125 one-time credits"),
         P("standard_m","Standard",15,src=U,credits=625,ev="$15 /month (monthly), 625 credits /mo"),
         P("standard_a","Standard",12,billing="annual",src=U,credits=625,ev="$12 /month billed annually, 7,500 credits/year"),
         P("pro_m","Pro",35,src=U,credits=2250,ev="$35 /month, 2250 credits /mo"),
         P("pro_a","Pro",28,billing="annual",src=U,credits=2250,ev="$28/month billed annually"),
         P("max_m","Max",95,src=U,credits=9500,ev="$95 /month, 9500 credits /mo"),
         P("max_a","Max",76,billing="annual",src=U,credits=9500,ev="$76/month billed annually")],
  rates=[R("gen45","Gen-4.5","second",credits=12,src=U,model="Gen-4.5",ev="Gen-4.5 uses 12 credits per second of generated video (FAQ); 60 credits/5s"),
         R("kling4_1080","Kling 4.0 1080p (inside Runway)","5s",credits=118,src=U,model="Kling 4.0",resolution="1080p",ev="Kling 4.0 1080p 118 credits/5s"),
         R("img_gen4","Gen-4 Image 1080p","image",credits=8,src=U,ev="Gen-4 Image 1080p 8 credits/image"),
         R("api_credit","API credit","credit",money=0.01,src=UA,ev="Credits can be purchased for $0.01 per credit"),
         R("api_kling3std","API kling3.0_standard (no audio)","second",credits=9,src=UA,ev="kling3.0_standard (no audio) 9 credits per second"),
         R("api_kling45_480","API kling_4_5 480p (draft previews)","second",credits=6.6,src=UA,model="Kling 4.5",resolution="480p",checked=D5,
           ev="kling_4_5 (480p) 6.6 credits per second (draft previews), rounded up to the next credit (20-credit minimum at 3 s)"),
         R("api_kling45_1080","API kling_4_5 1080p","second",credits=24.6,src=UA,model="Kling 4.5",resolution="1080p",checked=D5,
           ev="kling_4_5 (1080p) 24.6 credits per second for direct generation and draft enhancement, rounded up to the next credit (74-credit minimum at 3 s)"),
         R("api_pixv7_480","API pixverse_v7 480p","second",credits=3.552,src=UA,model="PixVerse V7",resolution="480p",checked=D6,
           ev="pixverse_v7 (480p) 3.552 credits per second of output and reference video, rounded up to a whole credit (11-credit minimum at 3 s)"),
         R("api_pixv7_720","API pixverse_v7 720p (default)","second",credits=7.104,src=UA,model="PixVerse V7",resolution="720p",checked=D6,
           ev="pixverse_v7 (720p) 7.104 credits per second of output and reference video, rounded up to a whole credit (22-credit minimum at 3 s); a 5-second 720p video without reference video costs 36 credits ($0.36)"),
         R("api_pixv7_1080","API pixverse_v7 1080p","second",credits=14.208,src=UA,model="PixVerse V7",resolution="1080p",checked=D6,
           ev="pixverse_v7 (1080p) 14.208 credits per second of output and reference video, rounded up to a whole credit (43-credit minimum at 3 s)"),
         R("api_pixv7_2k","API pixverse_v7 2K","second",credits=26.64,src=UA,model="PixVerse V7",resolution="2K",checked=D6,
           ev="pixverse_v7 (2k) 26.64 credits per second of output and reference video, rounded up to a whole credit (80-credit minimum at 3 s)"),
         R("api_seedance26_720","API seedance2_6 720p (output)","second",credits=32,src=UA,model="Seedance 2.6",resolution="720p",checked=D9,
           ev="seedance2_6 (720p) 32 credits per second of output, plus 16 credits per second of input and reference video (combined video capped at 30 seconds); reference images and audio are free (128 credit minimum per generation)"),
         R("api_seedance26_1080","API seedance2_6 1080p (output)","second",credits=72,src=UA,model="Seedance 2.6",resolution="1080p",checked=D9,
           ev="seedance2_6 (1080p) 72 credits per second of output, plus 36 credits per second of input and reference video (combined video capped at 30 seconds); reference images and audio are free (128 credit minimum per generation)"),
         R("api_seedance26_4k","API seedance2_6 4K (output)","second",credits=117,src=UA,model="Seedance 2.6",resolution="4K",checked=D9,
           ev="seedance2_6 (4K) 117 credits per second of output, plus 61 credits per second of input and reference video (combined video capped at 30 seconds); reference images and audio are free (128 credit minimum per generation)"),
         R("api_happywan_4k_sdr","API happywan_prime 4K SDR (output)","second",credits=51,src=UA,model="HappyWan Prime",resolution="4K",checked=D9,
           ev="happywan_prime (4K SDR) 51 credits per second of output, plus 31 credits per second of input video"),
         R("api_happywan_4k_hdr","API happywan_prime 4K HDR (output)","second",credits=59,src=UA,model="HappyWan Prime",resolution="4K",checked=D9,
           ev="happywan_prime (4K HDR) 59 credits per second of output, plus 31 credits per second of input video"),
         R("api_krea_img3","API krea_image_3","image",credits=6,src=UA,model="Krea Image 3",checked=D9,
           ev="krea_image_3 6 credits per image, any ratio, thinking mode or variant. Reference images add no charge"),
         R("api_muse_vid2_720","API muse_video_2 720p","second",credits=8,src=UA,model="Muse Video 2",resolution="720p",checked=D10,
           ev="muse_video_2 (720p) 8 credits per second of output, with no additional charge for image, video, or audio references"),
         R("api_muse_img2","API muse_image_2","image",credits=1,src=UA,model="Muse Image 2",checked=D10,
           ev="muse_image_2 1 credit per image, multiplied by outputCount; reference images add no charge")],
  calcs=[C("gen45_std_m","Gen-4.5, Standard plan (monthly)","video_second","plan_credits",plan="standard_m",rate="gen45",headline=True,
           assumptions="All plan credits spent on Gen-4.5; failed/re-rolled generations not counted."),
         C("gen45_max_a","Gen-4.5, Max plan (annual)","video_second","plan_credits",plan="max_a",rate="gen45"),
         C("img_std_m","Gen-4 Image 1080p, Standard (monthly)","image","plan_credits",plan="standard_m",rate="img_gen4")],
  gotchas=[G("Standard and Pro monthly credits do not roll over; they reset each billing cycle. Max rolls over up to one month.",U),
           G("Free plan credits are a one-time 125-credit deposit, not monthly.",U),
           G("API pixverse_v7 bills output seconds and reference video seconds (including promptVideo on video to video) at the same per-second rate; image and audio references add no charge. Example from the page: 5 s at 720p without reference video costs 36 credits ($0.36), with 4.2 s of reference video 72 credits ($0.72).",UA,checked=D6),
           G("API seedance2_6 has a 128-credit ($1.28) minimum per generation and no draft mode; input/reference video adds 16/36/61 credits per second at 720p/1080p/4K (capped at 30s), while image and audio references are free. HappyWan Prime 4K defaults to SDR (51 cr/s output, 59 cr/s HDR, plus 31 cr/s input video). Runway API also lists fish_s2_1_pro and fish_drama_3 audio generation at 4 credits per 1,000 characters (1 credit per 250, min 1 credit).",UA,checked=D9),
           G("API also lists tripo3d_h3_5 3D mesh generation at 30 credits ($0.30) without textures, 40 ($0.40, default) standard, 50 ($0.50) detailed, or 60 ($0.60) extreme textures, plus 15 credits ($0.15) for detailed geometry (max 75 credits / $0.75 per mesh; same for text and image input), and ace_music_v1 at 12 credits ($0.12) per song.",UA,checked=D10),
           G("Extra credits: minimum purchase 1,000 credits; purchased credits never expire.",U)],
  affiliate={"allowed": True, "url": None, "note": "Runway Rewards: one-off payout per canvas notes - low value"})

U = "https://kling.ai/app/membership/membership-plans"; UA="https://kling.ai/document-api/pricing/base/video.md"
T(id="kling", name="Kling AI", category="video", subtype="generator", website="https://kling.ai", status="verified",
  sources=[S(U,"plans","webfetch","ok_rendered","curl returns JS shell; rendered fetch 2026-12-15 shows four paid plans; each card states the recurring price as 'Then $X/month' next to the one-off first-month price",checked=D5), S(UA,"api","curl","ok",snapshot="kling_api",checked=D5)],
  plans=[P("standard_m","Standard",8.8,list_price=10,promo_price=6.99,promo_note="first month only",src=U,credits=660,
           ev="$6.99 / 1st mo, $10 crossed out, Then $8.8/month; 660 Credits/month; 100 Credits = $1.06",checked=D5),
         P("pro_m","Pro",32.56,list_price=37,promo_price=25.99,promo_note="first month only",src=U,credits=3000,
           ev="$25.99 / 1st mo, $37, Then $32.56/month; 3000 Credits/month",checked=D5),
         P("premier_m","Premier",181.99,list_price=207,promo_price=144.99,promo_note="first month only",src=U,credits=18000,
           ev="$144.99 / 1st mo, $207, Then $181.99/month; 18000 Credits/month",checked=D5),
         P("ultraplus_m","Ultra+",544.99,list_price=619,promo_price=432.99,promo_note="first month only",src=U,credits=57000,
           ev="Ultra+ Best offer: $432.99 / 1st mo, $619, Then $544.99/month; 57000 Credits/month; 100 Credits = $0.76",checked=D5)],
  rates=[R("api_k4_720","API Kling 4.0, 720p, no input video","second",money=0.157,src=UA,model="Kling 4.0",resolution="720p",audio=True,ev="Kling 4.0 | No Input Video | 1.0 Unit ($0.157) /s (720p)",checked=D5),
         R("api_k4_1080","API Kling 4.0, 1080p","second",money=0.235,src=UA,model="Kling 4.0",resolution="1080p",audio=True,ev="1.5 Units ($0.235) /s (1080p)",checked=D5),
         R("api_k4flash_720","API Kling 4.0 Flash, 720p","second",money=0.094,src=UA,model="Kling 4.0 Flash",resolution="720p",ev="Kling 4.0 Flash No Input Video 0.6 Units ($0.094) /s",checked=D5),
         R("api_k30_720","API Kling 3.0, 720p, no audio","second",money=0.084,src=UA,model="Kling 3.0",resolution="720p",audio=False,ev="Kling 3.0 | No Native Audio | 0.6 Units ($0.084) /s",checked=D5),
         R("api_k25t_720","API Kling 2.5 Turbo, 720p","second",money=0.042,src=UA,model="Kling 2.5 Turbo",resolution="720p",audio=False,ev="Kling 2.5 Turbo | No Native Audio | 0.3 Units ($0.042) /s",checked=D5),
         R("api_k45p_480","API Kling 4.5 Preview, 480p draft","second",money=0.066,src=UA,model="Kling 4.5 Preview",resolution="480p",checked=D10,
           ev="Kling 4.5 Preview | No Input Video | 0.42 Units ($0.066) /s (480p)"),
         R("api_k45p_1080","API Kling 4.5 Preview, 1080p","second",money=0.246,src=UA,model="Kling 4.5 Preview",resolution="1080p",checked=D10,
           ev="Kling 4.5 Preview | No Input Video | 1.57 Units ($0.246) /s (1080p)"),
         R("api_k45p_d2v_1080","API Kling 4.5 Preview, draft to 1080p video","second",money=0.246,src=UA,model="Kling 4.5 Preview",resolution="1080p",checked=D10,
           ev="Kling 4.5 Preview | Draft to Video | 1.57 Units ($0.246) /s (1080p)")],
  calcs=[C("api_k4_720","Kling 4.0 API, 720p (audio included)","video_second","api_direct",rate="api_k4_720",headline=True),
         C("api_k30_720","Kling 3.0 API, 720p, no audio","video_second","api_direct",rate="api_k30_720"),
         C("api_k25t_720","Kling 2.5 Turbo API, 720p","video_second","api_direct",rate="api_k25t_720")],
  gotchas=[G("Each plan card shows a one-off first-month price (30% off, 'First-purchase offer available once') and then the recurring price ('Then $8.8/month' for Standard); we list the recurring price and show the first-month price as a promo. The page's '100 Credits = $1.06' style figures match the first-month price (for example $6.99 / 660 x 100), so the recurring cost per credit is higher.",U,checked=D5),
           G("App credits per second of video are not listed on the public plans page, so subscription cost per second is not computed.",U),
           G("API Kling 4.5 Preview is billed in two steps in Draft Mode: a 480p draft at 0.42 Units ($0.066)/s, then the 1080p video from the draft at 1.57 Units ($0.246)/s (combined $0.312/s). The earlier Limited-Time Offer ($0.049/s at 480p, $0.197/s at 1080p) ended by 2026-12-22.",UA,checked=D10),
           G("API: with an input video, billed duration doubles (price x output x 2) or input+output seconds.",UA)],
  affiliate={"allowed": True, "url": None, "note": "Only in-app referral credits per canvas notes"})

U="https://lumalabs.ai/pricing"
T(id="luma", name="Luma Dream Machine", category="video", categories=["video","image"], subtype="generator", website="https://lumalabs.ai", status="verified",
  sources=[S(U,"plans","curl","ok",snapshot="luma",checked=D8), S("https://lumalabs.ai/api/pricing","api","curl","js_required","API page body not in HTML")],
  plans=[P("plus_m","Plus",30,src=U,checked=D5,credits=10000,ev="$30 /month, $300 billed yearly, 10,000 credits, Commercial use"),
         P("plus_a","Plus",25,billing="annual",src=U,checked=D5,credits=10000,ev="$300 billed yearly (= $25/month)"),
         P("pro_m","Pro",90,src=U,checked=D5,credits=40000,ev="$90 /month, $900 billed yearly, 40,000 credits"),
         P("ultra_m","Ultra",300,src=U,checked=D5,credits=150000,ev="$300 /month, $3,000 billed yearly, 150,000 credits")],
  rates=[R("ray32_720","Ray3.2 SDR 720p (text/image-to-video)","5s",credits=100,src=U,checked=D5,model="Ray3.2",resolution="720p",ev="720p 100 credits/5 sec, 300 credits/10 sec"),
         R("ray32_1080","Ray3.2 SDR 1080p","5s",credits=400,src=U,checked=D5,model="Ray3.2",resolution="1080p",ev="1080p 400 credits/5 sec"),
         R("ray32_540","Ray3.2 SDR 540p","5s",credits=50,src=U,checked=D5,model="Ray3.2",resolution="540p",ev="540p 50 credits/5 sec"),
         R("img26_low_1k","GPT Image 2.6 (Flare & Sunburst) Create Low-1K","image",credits=9,src=U,checked=D8,model="GPT Image 2.6",resolution="1K",ev="GPT Image 2.6 Flare & GPT Image 2.6 Sunburst | Create | Low-1K | 9 credits (Modify: 18)"),
         R("img26_low_2k","GPT Image 2.6 (Flare & Sunburst) Create Low-2K","image",credits=18,src=U,checked=D8,model="GPT Image 2.6",resolution="2K",ev="GPT Image 2.6 Flare & GPT Image 2.6 Sunburst | Create | Low-2K | 18 credits (Modify: 27)"),
         R("img26_low_4k","GPT Image 2.6 (Flare & Sunburst) Create Low-4K","image",credits=29,src=U,checked=D8,model="GPT Image 2.6",resolution="4K",ev="GPT Image 2.6 Flare & GPT Image 2.6 Sunburst | Create | Low-4K | 29 credits (Modify: 38)"),
         R("img26_medium_1k","GPT Image 2.6 (Flare & Sunburst) Create Medium-1K","image",credits=15,src=U,checked=D8,model="GPT Image 2.6",resolution="1K",ev="GPT Image 2.6 Flare & GPT Image 2.6 Sunburst | Create | Medium-1K | 15 credits (Modify: 24)"),
         R("img26_medium_2k","GPT Image 2.6 (Flare & Sunburst) Create Medium-2K","image",credits=30,src=U,checked=D8,model="GPT Image 2.6",resolution="2K",ev="GPT Image 2.6 Flare & GPT Image 2.6 Sunburst | Create | Medium-2K | 30 credits (Modify: 39)"),
         R("img26_medium_4k","GPT Image 2.6 (Flare & Sunburst) Create Medium-4K","image",credits=50,src=U,checked=D8,model="GPT Image 2.6",resolution="4K",ev="GPT Image 2.6 Flare & GPT Image 2.6 Sunburst | Create | Medium-4K | 50 credits (Modify: 59)"),
         R("img26_high_1k","GPT Image 2.6 (Flare & Sunburst) Create High-1K","image",credits=18,src=U,checked=D8,model="GPT Image 2.6",resolution="1K",ev="GPT Image 2.6 Flare & GPT Image 2.6 Sunburst | Create | High-1K | 18 credits (Modify: 27)"),
         R("img26_high_2k","GPT Image 2.6 (Flare & Sunburst) Create High-2K","image",credits=37,src=U,checked=D8,model="GPT Image 2.6",resolution="2K",ev="GPT Image 2.6 Flare & GPT Image 2.6 Sunburst | Create | High-2K | 37 credits (Modify: 46)"),
         R("img26_high_4k","GPT Image 2.6 (Flare & Sunburst) Create High-4K","image",credits=61,src=U,checked=D8,model="GPT Image 2.6",resolution="4K",ev="GPT Image 2.6 Flare & GPT Image 2.6 Sunburst | Create | High-4K | 61 credits (Modify: 70)"),
         R("img26_xhigh_1k","GPT Image 2.6 (Flare & Sunburst) Create XHigh-1K","image",credits=32,src=U,checked=D8,model="GPT Image 2.6",resolution="1K",ev="GPT Image 2.6 Flare & GPT Image 2.6 Sunburst | Create | XHigh-1K | 32 credits (Modify: 41)"),
         R("img26_xhigh_2k","GPT Image 2.6 (Flare & Sunburst) Create XHigh-2K","image",credits=65,src=U,checked=D8,model="GPT Image 2.6",resolution="2K",ev="GPT Image 2.6 Flare & GPT Image 2.6 Sunburst | Create | XHigh-2K | 65 credits (Modify: 74)"),
         R("img26_xhigh_4k","GPT Image 2.6 (Flare & Sunburst) Create XHigh-4K","image",credits=108,src=U,checked=D8,model="GPT Image 2.6",resolution="4K",ev="GPT Image 2.6 Flare & GPT Image 2.6 Sunburst | Create | XHigh-4K | 108 credits (Modify: 117)"),
         R("img26_max_1k","GPT Image 2.6 (Flare & Sunburst) Create Max-1K","image",credits=72,src=U,checked=D8,model="GPT Image 2.6",resolution="1K",ev="GPT Image 2.6 Flare & GPT Image 2.6 Sunburst | Create | Max-1K | 72 credits (Modify: 81)"),
         R("img26_max_2k","GPT Image 2.6 (Flare & Sunburst) Create Max-2K","image",credits=146,src=U,checked=D8,model="GPT Image 2.6",resolution="2K",ev="GPT Image 2.6 Flare & GPT Image 2.6 Sunburst | Create | Max-2K | 146 credits (Modify: 155)"),
         R("img26_max_4k","GPT Image 2.6 (Flare & Sunburst) Create Max-4K","image",credits=241,src=U,checked=D8,model="GPT Image 2.6",resolution="4K",ev="GPT Image 2.6 Flare & GPT Image 2.6 Sunburst | Create | Max-4K | 241 credits (Modify: 250; was 179 on 2026-12-16)"),
         R("nb3_min_1k","Gemini Nano Banana 3 Minimal-1K","image",credits=13,src=U,checked=D8,model="Gemini Nano Banana 3",resolution="1K",ev="Gemini Nano Banana 3 | Create/Modify | Minimal-1K | 13 credits (up to High-8K 121 credits; SVG 30 credits)"),
         R("kling45_480","Kling 4.5 Preview 480p (text/image-to-video, audio)","second",credits=22,src=U,checked=D9,model="Kling 4.5 Preview",resolution="480p",audio=True,
           ev="Kling 4.5 Preview | Text-to-Video / Image-to-Video | 480p | Audio: Yes | 22 credits/sec"),
         R("kling45_1080","Kling 4.5 Preview 1080p (text/image-to-video, audio)","second",credits=82,src=U,checked=D9,model="Kling 4.5 Preview",resolution="1080p",audio=True,
           ev="Kling 4.5 Preview | Text-to-Video / Image-to-Video | 1080p | Audio: Yes | 82 credits/sec"),
         R("seedance26_720","Seedance 2.6 720p (text/image-to-video, audio)","second",credits=82,src=U,checked=D9,model="Seedance 2.6",resolution="720p",audio=True,
           ev="Seedance 2.6 | Text-to-Video / Image-to-Video | 720p | Audio: Yes | 82 credits/sec (V2V: 50/sec of gen+ref; Modify: 100/sec)"),
         R("seedance26_1080","Seedance 2.6 1080p (text/image-to-video, audio)","second",credits=203,src=U,checked=D9,model="Seedance 2.6",resolution="1080p",audio=True,
           ev="Seedance 2.6 | Text-to-Video / Image-to-Video | 1080p | Audio: Yes | 203 credits/sec (V2V: 121/sec of gen+ref; Modify: 242/sec)"),
         R("seedance26_4k","Seedance 2.6 4K (text/image-to-video, audio)","second",credits=327,src=U,checked=D9,model="Seedance 2.6",resolution="4K",audio=True,
           ev="Seedance 2.6 | Text-to-Video / Image-to-Video | 4K | Audio: Yes | 327 credits/sec (V2V: 203/sec of gen+ref; Modify: 406/sec)"),
         R("seedance25_4k","Seedance 2.5 4K (text/image-to-video, audio)","second",credits=307,src=U,checked=D9,model="Seedance 2.5",resolution="4K",audio=True,
           ev="Seedance 2.5 | Text-to-Video / Image-to-Video | 4K | Audio: Yes | 307 credits/sec (V2V: 190/sec of gen+ref; Modify: 380/sec)")],
  calcs=[C("ray32_720_plus_m","Ray3.2 720p, Plus (monthly)","video_second","plan_credits",plan="plus_m",rate="ray32_720",headline=True,
           assumptions="Ignores the '+30 credits with no keyframes' surcharge shown on the page."),
         C("ray32_1080_plus_m","Ray3.2 1080p, Plus (monthly)","video_second","plan_credits",plan="plus_m",rate="ray32_1080"),
         C("ray32_720_plus_a","Ray3.2 720p, Plus (annual)","video_second","plan_credits",plan="plus_a",rate="ray32_720"),
         C("img26_low_1k_plus_m","GPT Image 2.6 Low-1K, Plus (monthly)","image","plan_credits",plan="plus_m",rate="img26_low_1k"),
         C("img26_low_2k_plus_m","GPT Image 2.6 Low-2K, Plus (monthly)","image","plan_credits",plan="plus_m",rate="img26_low_2k"),
         C("img26_low_4k_plus_m","GPT Image 2.6 Low-4K, Plus (monthly)","image","plan_credits",plan="plus_m",rate="img26_low_4k"),
         C("img26_medium_1k_plus_m","GPT Image 2.6 Medium-1K, Plus (monthly)","image","plan_credits",plan="plus_m",rate="img26_medium_1k"),
         C("img26_medium_2k_plus_m","GPT Image 2.6 Medium-2K, Plus (monthly)","image","plan_credits",plan="plus_m",rate="img26_medium_2k"),
         C("img26_medium_4k_plus_m","GPT Image 2.6 Medium-4K, Plus (monthly)","image","plan_credits",plan="plus_m",rate="img26_medium_4k"),
         C("img26_high_1k_plus_m","GPT Image 2.6 High-1K, Plus (monthly)","image","plan_credits",plan="plus_m",rate="img26_high_1k"),
         C("img26_high_2k_plus_m","GPT Image 2.6 High-2K, Plus (monthly)","image","plan_credits",plan="plus_m",rate="img26_high_2k"),
         C("img26_high_4k_plus_m","GPT Image 2.6 High-4K, Plus (monthly)","image","plan_credits",plan="plus_m",rate="img26_high_4k"),
         C("img26_xhigh_1k_plus_m","GPT Image 2.6 XHigh-1K, Plus (monthly)","image","plan_credits",plan="plus_m",rate="img26_xhigh_1k"),
         C("img26_xhigh_2k_plus_m","GPT Image 2.6 XHigh-2K, Plus (monthly)","image","plan_credits",plan="plus_m",rate="img26_xhigh_2k"),
         C("img26_xhigh_4k_plus_m","GPT Image 2.6 XHigh-4K, Plus (monthly)","image","plan_credits",plan="plus_m",rate="img26_xhigh_4k"),
         C("img26_max_1k_plus_m","GPT Image 2.6 Max-1K, Plus (monthly)","image","plan_credits",plan="plus_m",rate="img26_max_1k"),
         C("img26_max_2k_plus_m","GPT Image 2.6 Max-2K, Plus (monthly)","image","plan_credits",plan="plus_m",rate="img26_max_2k"),
         C("img26_max_4k_plus_m","GPT Image 2.6 Max-4K, Plus (monthly)","image","plan_credits",plan="plus_m",rate="img26_max_4k"),
         C("img26_low_1k_plus_a","GPT Image 2.6 Low-1K, Plus (annual)","image","plan_credits",plan="plus_a",rate="img26_low_1k")],
  gotchas=[
           G("Third-party video models added 2026-12-19: Kling 4.5 Preview (22 cr/s at 480p, 82 cr/s at 1080p, audio included), Seedance 2.6 (82/203/327 cr/s T2V/I2V at 720p/1080p/4K; V2V 50/121/203 cr/s of generated+reference video; Modify 100/242/406 cr/s), and Seedance 2.5 4K (307 cr/s T2V/I2V, 190 V2V, 380 Modify).",U,checked=D9),
           G("Image generation: GPT Image 2.6 (Flare & Sunburst) now has separate Create and Modify credit tables. Modify adds 9 credits at every tier (Low-1K 18 vs 9, Max-4K 250 vs 241). Gemini Nano Banana 3 is also listed (13 credits Minimal-1K to 121 credits High-8K; SVG 30; Upscale 2K 18 / 4K 39 / 8K 114).",U,checked=D8),
           G("Ray3.2 table notes 'No keyframes: plus 30 credits' - text-to-video without keyframes costs extra.",U),
           G("HDR doubles cost (2x), HDR+EXR triples it (3x).",U),
           G("1080p costs 4x the credits of 720p for the same clip length.",U)],
  affiliate={"allowed": True, "url": None, "note": "PartnerStack per canvas notes - rate to verify"})

U="https://pika.art/pricing"
T(id="pika", name="Pika", category="video", subtype="generator", website="https://pika.art", status="verified",
  sources=[S(U,"plans","curl","ok",snapshot="pika",checked=D8)],
  plans=[P("starter_m","Starter",10,src=U,credits=600,ev="Starter is $8/month billed annually or $10/month billed monthly; 600 credits / month"),
         P("starter_a","Starter",8,billing="annual",src=U,credits=600,ev="$8/month billed annually ($96/year)"),
         P("creator_m","Creator",35,src=U,credits=2600,ev="Creator $28 annual / $35 monthly; 2,600 credits / month"),
         P("fancy_m","Fancy",95,src=U,credits=8550,ev="$143 crossed, $95 /mo; 8,550 credits / month")],
  rates=[R("pika25_720","Pika 2.5 720p","5s",credits=20,src=U,model="Pika 2.5",resolution="720p",ev="Pika 2.5 720p · 5s | 20 credits"),
         R("h3flex_768","Pika H3 Flex 768p","5s",credits=10,src=U,model="Pika H3 Flex",resolution="768p",ev="Pika H3 Flex 768p · 5s | 10"),
         R("seed25_720","Seedance 2.5 720p","5s",credits=116,src=U,model="Seedance 2.5",resolution="720p",ev="Seedance 2.5 720p · 5s | 116; FAQ: about 116 credits, around $1.93 on Starter",checked=D4),
         R("nb21_1k","Nano Banana 2.1 1K image","image",credits=4,src=U,ev="Nano Banana 2.1 1 image · 1K | 4"),
         R("kling40_1080","Kling 4.0 1080p","5s",credits=94,src=U,model="Kling 4.0",resolution="1080p",ev="Kling 4.0 1080p · 5s | 94 credits (was 118 credits)",checked=D8)],
  calcs=[C("pika25_720_starter_m","Pika 2.5 720p, Starter (monthly)","video_second","plan_credits",plan="starter_m",rate="pika25_720",headline=True),
         C("h3flex_starter_m","Pika H3 Flex 768p, Starter (monthly)","video_second","plan_credits",plan="starter_m",rate="h3flex_768"),
         C("seed25_starter_m","Seedance 2.5 720p via Pika, Starter (monthly)","video_second","plan_credits",plan="starter_m",rate="seed25_720"),
         C("kling40_starter_m","Kling 4.0 1080p via Pika, Starter (monthly)","video_second","plan_credits",plan="starter_m",rate="kling40_1080")],
  gotchas=[G("Free plan has no commercial license (Starter and above include it).",U),
           G("Plan credits do not roll over; top-up credits expire 365 days after purchase.",U),
           G("Top-up credits can't be used with the API or iOS app.",U),
           G("Pricing page updated 2026-12-17: Kling 4.0 1080p 5s dropped from 118 to 94 credits; GPT 2.6 Sunburst (Quality, 1K Medium) is 5 credits (was 3) and GPT 2.5 Sunburst is 2 credits (was 1); Kling Image 4.0 is free on paid plans until Dec 20, 2026.",U,checked=D8)])

U="https://hailuoai.video/subscribe"; UA="https://platform.minimax.io/docs/guides/pricing"
T(id="hailuo", name="Hailuo (MiniMax)", category="video", subtype="generator", website="https://hailuoai.video", status="partial",
  sources=[S(U,"plans","browser","ok_rendered","consumer plans rendered in a browser 2026-12-06; yearly view (-47%) shown",checked=D2), S("https://www.minimax.io/price","plans","curl","js_required"), S(UA,"api","curl","ok",snapshot="hailuo_api")],
  plans=[P("free","Free",0,src=U,checked=D2,ev="Free $0, 0 credits monthly, one-time trial credits, Hailuo models only."),
         P("standard_a","Standard",8.4,billing="annual",credits=1000,list_price=14.99,src=U,checked=D2,ev="Standard list $14.99, $8.40/month, $100.80 billed yearly, 1000 credits/month (yearly view, -47%)."),
         P("pro_a","Pro",30.4,billing="annual",credits=4500,list_price=54.99,src=U,checked=D2,ev="Pro list $54.99, $30.40/month, $364.80 billed yearly, 4500 credits/month."),
         P("master_a","Master",71.2,billing="annual",credits=10500,list_price=119.99,src=U,checked=D2,ev="Master list $119.99, $71.20/month, $854.40 billed yearly, 10500 credits/month."),
         P("max_a","Max",184,billing="annual",credits=27000,src=U,checked=D2,ev="Max $184.00/month, $2208.00 per year, 27000 credits/month.")],
  rates=[R("api_h3_768","API MiniMax-H3 768P","second",money=0.08,src=UA,model="MiniMax-H3",resolution="768p",ev="MiniMax-H3 | 768P | $0.08 per second output"),
         R("api_h3lite_768","API MiniMax-H3-Lite 768P","second",money=0.04,src=UA,model="MiniMax-H3-Lite",resolution="768p",ev="MiniMax-H3-Lite 768P $0.04"),
         R("api_h3_2k","API MiniMax-H3 2K","second",money=0.13,src=UA,model="MiniMax-H3",resolution="2K",ev="MiniMax-H3 2K $0.13"),
         R("std_h3_2k","MiniMax H3 2K","second",money=0.101,src=U,checked=D2,model="MiniMax-H3",resolution="2K",ev="Standard plan conversion: MiniMax H3 2K $0.101/sec"),
         R("std_h3_768","MiniMax H3 768P","second",money=0.059,src=U,checked=D2,model="MiniMax-H3",resolution="768p",ev="Standard plan conversion: H3 768P $0.059/sec"),
         R("std_h3max_768","MiniMax H3 Max 768P","second",money=0.059,src=U,checked=D2,model="MiniMax-H3 Max",resolution="768p",ev="Standard plan conversion: H3 Max 768P $0.059/sec"),
         R("std_h3max_480","MiniMax H3 Max 480P","second",money=0.034,src=U,checked=D2,model="MiniMax-H3 Max",resolution="480p",ev="Standard plan conversion: H3 Max 480P $0.034/sec")],
  calcs=[C("api_h3_768","MiniMax-H3 API, 768p","video_second","api_direct",rate="api_h3_768",headline=True),
         C("api_h3lite_768","MiniMax-H3-Lite API, 768p","video_second","api_direct",rate="api_h3lite_768"),
         C("std_h3_768","MiniMax H3 768p, Standard plan (yearly billing)","video_second","plan_stated_rate",plan="standard_a",rate="std_h3_768",assumptions="Vendor-stated conversion on the Standard plan, yearly view."),
         C("std_h3_2k","MiniMax H3 2K, Standard plan (yearly billing)","video_second","plan_stated_rate",plan="standard_a",rate="std_h3_2k",assumptions="Vendor-stated conversion on the Standard plan, yearly view."),
         C("std_h3max_480","MiniMax H3 Max 480p, Standard plan (yearly billing)","video_second","plan_stated_rate",plan="standard_a",rate="std_h3max_480",assumptions="Vendor-stated conversion on the Standard plan, yearly view."),
         C("std_h3max_768","MiniMax H3 Max 768p, Standard plan (yearly billing)","video_second","plan_stated_rate",plan="standard_a",rate="std_h3max_768",assumptions="Vendor-stated conversion on the Standard plan, yearly view.")],
  gotchas=[G("Input video in reference tasks is billed by its duration at the output resolution rate.",UA),
           G("Priority service tier costs 1.5x standard.",UA),
           G("Plan prices are the yearly view only. On Pro the page states H3 2K $0.081/sec, 768P $0.047/sec and Max 480P $0.027/sec.",U,checked=D2)])

U="https://higgsfield.ai/pricing.md"
T(id="higgsfield", name="Higgsfield", category="video", subtype="generator", website="https://higgsfield.ai", status="partial",
  sources=[S(U,"plans","curl","ok","machine-readable markdown, vendor 'Last updated: 2026-12-29'",snapshot="higgsfield",checked=D15)],
  plans=[P("starter_m","Starter",19,src=U,credits=270,ev="Starter | 270 | $19/mo",checked=D5),
         P("plus_m","Plus",59,promo_price=47,promo_note="first month",src=U,credits=1200,ev="Plus | 1,200 | $47 first month, then $59/mo | $30/mo billed $360 yearly",checked=D5),
         P("plus_a","Plus",30,billing="annual",src=U,credits=1200,ev="$30/mo, billed $360 yearly (list price $59/mo)",checked=D5),
         P("ultra3k_m","Ultra 3,000",129,promo_price=79,promo_note="first month",src=U,credits=3000,ev="$79 first month, then $129/mo",checked=D5),
         P("ultra3k_a","Ultra 3,000",45,billing="annual",src=U,credits=3000,ev="$45/mo, billed $540 yearly (list price $129/mo)",checked=D5),
         P("ultra6k_m","Ultra 6,000",250,promo_price=150,promo_note="first month",src=U,credits=6000,ev="$150 first month, then $250/mo",checked=D5),
         P("ultra6k_a","Ultra 6,000",80,billing="annual",src=U,credits=6000,ev="$80/mo, billed $960 yearly (list price $258/mo)",checked=D5),
         P("ultra9k_m","Ultra 9,000",375,promo_price=225,promo_note="first month",src=U,credits=9000,ev="$225 first month, then $375/mo",checked=D5),
         P("ultra9k_a","Ultra 9,000",115,billing="annual",src=U,credits=9000,ev="$115/mo, billed $1,380 yearly (list price $387/mo); was $119/mo ($1,428/yr) on 2026-12-29",checked=D17)],
  gotchas=[G("Subscription credits do not roll over and expire at the end of each credit cycle.",U),
           G("Subscriptions renew automatically.",U),
           G("Prices exclude VAT; US prices - other regions can differ.",U),
           G("Team (2-9 seats, 1,000 credits per seat) is listed at $55/mo per seat on monthly billing (list price $79) and $45/mo per seat billed yearly; Scale (5-15 seats, 2,500 credits per seat) at $119.99/mo (list price $215) monthly and $80/mo billed yearly. Business seat plans are not in our plan table.",U,checked=D5),
           G("'Unlimited' and free generations work on higgsfield.ai and via MCP (Claude chat, Cowork, ChatGPT), not in CLI, Canvas or Supercomputer.",U,checked=D15)],
  notes="Pricing markdown lists credits per plan but not credits per second of video, so cost per second is not computed.")

U="https://gemini.google/subscriptions/"; UF="https://support.google.com/flow/answer/16526234?hl=en"; UA="https://ai.google.dev/gemini-api/docs/pricing"
T(id="google-flow", name="Google Flow / Veo / Gemini Omni", category="video", subtype="generator", website="https://labs.google/flow", status="verified",
  sources=[S(U,"plans","curl","ok",snapshot="gemini_subs"), S(UF,"credits","curl","ok",snapshot="flow_credits"), S(UA,"api","webfetch","ok_rendered","curl gets JS shell (aistudio redirect)",snapshot="gemini_api_webfetch")],
  plans=[P("plus","Google AI Plus",4.99,src=U,credits=200,credit_unit="Flow credits",ev="$4.99/mo; Google Flow Credits 200/mo"),
         P("pro","Google AI Pro",19.99,src=U,credits=1000,credit_unit="Flow credits",ev="$19.99/mo; 1,000/mo Flow credits (+50/day for everyone)"),
         P("ultra100","Google AI Ultra",99.99,src=U,credits=10000,credit_unit="Flow credits",ev="$99.99 per month; 10,000/mo"),
         P("ultra200","Google AI Ultra (higher)",199.99,src=U,credits=25000,credit_unit="Flow credits",ev="$199.99 per month; 25,000/mo")],
  rates=[R("omni12_720","Omni Flash 1.2, 720p (Flow)","second",credits=3,src=UF,model="Omni Flash 1.2",resolution="720p",ev="720p | 3 credits per second (videos up to 10s)"),
         R("veo31lite_8s","Veo 3.1 Lite 8s 720p (non-Ultra)","8s",credits=10,src=UF,model="Veo 3.1 Lite",resolution="720p",ev="Veo 3.1 - Lite | 4s, 6s, 8s videos | Non-Ultra subscribers: 10"),
         R("api_omni12_720","Gemini API: Gemini Omni 1.2 Flash, 720p","second",money=0.07,approx=True,src=UA,model="Gemini Omni 1.2 Flash",resolution="720p",audio=True,
           ev="5,792 tokens per second of 720p video... $12.00 per 1M tokens... approximately $0.07 per second")],
  calcs=[C("api_omni12_720","Gemini Omni 1.2 Flash API, 720p (native audio)","video_second","api_direct",rate="api_omni12_720",headline=True),
         C("omni12_pro","Omni Flash 1.2 720p in Flow, Google AI Pro","video_second","plan_credits",plan="pro",rate="omni12_720",
           assumptions="Whole $19.99 attributed to Flow (the plan also includes Gemini, storage etc.); ignores the free 50 credits/day."),
         C("veo31lite_pro","Veo 3.1 Lite 8s 720p in Flow, Google AI Pro","video_second","plan_credits",plan="pro",rate="veo31lite_8s",
           assumptions="8-second generations; whole subscription attributed to Flow; ignores daily free credits.")],
  gotchas=[G("Veo 3.1 Fast, Veo 3.1 Quality and Omni Flash 1.1 are retired in Flow on December 5, 2026.",UF),
           G("Monthly Flow credits and the 50 daily credits do not roll over.",UF),
           G("A single Flow request may produce 2 videos; credits are charged per generation, not per request.",UF),
           G("API requests to gemini-omni-1.1-flash auto-route to 1.2 and are billed at 1.2 rates from Dec 3, 2026.",UA)],
  affiliate={"allowed": False, "url": None, "note": "No affiliate program"})

U="https://dreamina.capcut.com/pricing/dreamina-price"
T(id="dreamina", name="Dreamina (Seedance)", category="video", subtype="generator", website="https://dreamina.capcut.com", status="partial",
  sources=[S(U,"plans","curl","ok","plan cards load via JS; FAQ table is static",snapshot="dreamina")],
  plans=[P("basic","Basic",15,src=U,credits=1575,promo_price=0.29,promo_note="eligible first month only",ev="Basic | USD 15 | 1,575 (US reference, reviewed Nov 17, 2026); first month of Basic for $0.29"),
         P("standard","Standard",36,src=U,credits=3885,ev="Standard | USD 36 | 3,885"),
         P("advanced","Advanced",79,src=U,credits=8645,ev="Advanced | USD 79 | 8,645"),
         P("ultra","Ultra",520,src=U,credits=59000,ev="Ultra | USD 520 | 59,000")],
  gotchas=[G("Intro offers ($0.29 first month, '98% discount') depend on account, region and payment method; check the renewal price.",U),
           G("Subscription, daily, purchased and promo credits can have different expiry dates.",U)],
  notes="Vendor's FAQ table itself says 'Reviewed November 17, 2026'. Credits per second not published -> no per-second cost.")

U="https://www.vidu.com/pricing"
T(id="vidu", name="Vidu", category="video", subtype="generator", website="https://www.vidu.com", status="partial",
  sources=[S(U,"plans","browser","ok_rendered","rendered in a browser 2026-12-06; yearly view (18% OFF) shown, struck-through prices are monthly billing",checked=D2)],
  plans=[P("free","Free",0,src=U,checked=D2,ev="Free $0/month. Q4 540P 2 credits/sec. 10 references/month."),
         P("standard_a","Standard",8.25,billing="annual",credits=800,src=U,checked=D2,ev="Standard $8.25/month, billed yearly as $99 (yearly view, 18% OFF). 800 credits monthly. 100 credits = $1.03."),
         P("standard_m","Standard",10,src=U,credits=800,checked=D2,ev="Standard $10 (struck-through on the yearly view; the page says struck-through = monthly billing). 800 credits monthly."),
         P("premium_a","Premium",35.42,billing="annual",credits=3500,src=U,checked=D2,ev="Premium $35.42/month, billed yearly as $425. 3500 credits monthly. 100 credits = $1.01. Off-peak 20 videos/day."),
         P("premium_m","Premium",43,src=U,credits=3500,checked=D2,ev="Premium $43 (struck-through on the yearly view = monthly billing). 3500 credits monthly."),
         P("ultimate_a","Ultimate",None,billing="annual",src=U,checked=D2,ev="Conflict on the page: the plan card says $95.83/month billed yearly $1150 with 20,000 credits, the compare table says $191.67/month billed yearly $2300 with 10,000 / 8000 credits. No price is used.")],
  rates=[R("q4_540","Q4 540P (rate shown on the Free card)","second",credits=2,src=U,checked=D2,resolution="540p",ev="Free $0/month. Q4 540P 2 credits/sec.")],
  calcs=[C("std_a_540","Q4 540P on Standard (yearly billing)","video_second","plan_credits",plan="standard_a",rate="q4_540",
           assumptions="The 2 credits/sec rate is quoted on the Free card; the page does not say it is the same on paid plans, so this row is under review.")],
  gotchas=[G("Subscription credits are valid for 30 days; purchased/bonus credits for 2 years.",U),
           G("Stripe subscriptions auto-renew; Vidu states it does not provide refunds.",U),
           G("Commercial use and download without watermark are listed on Standard, Premium and Ultimate.",U,checked=D2)])

U="https://pixverse.ai/en/ai-info-page"
T(id="pixverse", name="PixVerse", category="video", subtype="generator", website="https://pixverse.ai", status="partial",
  sources=[S("https://app.pixverse.ai/subscribe","plans","curl","blocked_403"), S(U,"plans+api","curl","ok","official vendor info page; vendor states prices checked Oct 15, 2026 (API Oct 19)",snapshot="pixverse_info")],
  plans=[P("standard_m","Standard",10,src=U,credits=1200,ev="Standard | $10 | $8 | $96 | 1,200 (vendor-checked Oct 15, 2026)"),
         P("standard_a","Standard",8,billing="annual",src=U,credits=1200,ev="$8 monthly equivalent, $96/year"),
         P("pro_m","Pro",30,src=U,credits=6000,ev="Pro | $30 | $24 | $288 | 6,000"),
         P("premium_m","Premium",60,src=U,credits=15000,ev="Premium | $60 | $48 | $576 | 15,000")],
  rates=[R("api_credit","API credit","credit",money=round(1/225,6),src=U,ev="225 Credits = US$1"),
         R("api_v6_720","API V6, 720p, no audio","second",credits=9,src=U,model="PixVerse V6",resolution="720p",audio=False,ev="720p, no audio | 9 credits / second | 45 | $0.200 per 5s"),
         R("api_v6_1080","API V6, 1080p, no audio","second",credits=18,src=U,model="PixVerse V6",resolution="1080p",audio=False,ev="1080p, no audio | 18 credits / second")],
  calcs=[C("api_v6_720","PixVerse V6 API, 720p, no audio","video_second","api_credits",rate="api_v6_720",plan="api_credit",headline=True,
           assumptions="Vendor reference rate 225 API credits = $1.")],
  gotchas=[G("Membership credits refresh every 30 days and unused ones expire; daily credits expire at end of day.",U),
           G("'Unlimited' applies only to specified eligible models/modes.",U),
           G("Ultra monthly $199 is a displayed promotion; reference price $249.",U)],
  affiliate={"allowed": True, "url": None, "note": "30% recurring 12 months per official affiliate page (canvas) - apply"})

UA="https://www.alibabacloud.com/help/en/model-studio/wan3-0-video"
T(id="wan", name="Wan (Alibaba)", category="video", subtype="generator", website="https://wan.video", status="partial",
  sources=[S("https://create.wan.video/pricing","plans","browser","ok_rendered","app pricing rendered in a browser 2026-12-06; API is sold separately",checked=D2), S(UA,"api","curl","ok",snapshot="wan_api")],
  plans=[P("free","Free",0,src="https://create.wan.video/pricing",checked=D2,ev="Free $0: daily check-in credits, 1 concurrent."),
         P("pro","Pro",None,src="https://create.wan.video/pricing",credits=300,checked=D2,ev="Pro US$5/month vs $10 billed yearly (50% off); the page does not make clear which is monthly and which yearly. 300 credits/month. Accelerate up to 1200 images or 60 videos. Watermark-free, 1080p, 10-30s."),
         P("premium","Premium",None,src="https://create.wan.video/pricing",credits=1200,checked=D2,ev="Premium US$20 vs $40 billed yearly; billing assignment unclear. 1200 credits/month, up to 4800 images or 240 videos, 8 concurrent.")],
  rates=[R("api_sg_720","API Wan3.0 720P (Singapore, international)","second",money=0.1,src=UA,resolution="720p",ev="Singapore | Video generation (720P) | 0.1 | Per second"),
         R("api_sg_1080","API Wan3.0 1080P (Singapore)","second",money=0.2,src=UA,resolution="1080p",ev="Singapore 1080P 0.2 per second"),
         R("api_fra_720","API Wan3.0 720P (Frankfurt / Virginia, global)","second",money=0.082513,src=UA,resolution="720p",ev="Germany (Frankfurt) 720P 0.082513 Per second")],
  calcs=[C("api_fra_720","Wan 3.0 API, 720p (Frankfurt/US region)","video_second","api_direct",rate="api_fra_720",headline=True),
         C("api_sg_720","Wan 3.0 API, 720p (Singapore region)","video_second","api_direct",rate="api_sg_720")],
  gotchas=[G("Input video seconds are billed too: billable duration = input + output duration.",UA),
           G("Prices differ by region; page shows list price without promotions.",UA),
           G("The app plans auto-renew. App prices apply to create.wan.video only; the API is sold separately.","https://create.wan.video/pricing",checked=D2)])

U="https://www.krea.ai/pricing"
T(id="krea", name="Krea", category="video", categories=["video","image"], subtype="generator", website="https://www.krea.ai", status="verified",
  sources=[S(U,"plans","curl","ok",snapshot="krea",checked=D8)],
  plans=[P("basic_m","Basic",9,src=U,credits=5000,credit_unit="compute units",ev="Basic 5,000 units / month, ~200 Nano Banana 2.1 generations, ~16 Seedance 2.5 videos, $9 / $5 /month"),
         P("basic_a","Basic",5,billing="annual",src=U,credits=5000,credit_unit="compute units",ev="$5 /month (yearly)"),
         P("pro_m","Pro",35,src=U,credits=20000,credit_unit="compute units",ev="Pro 20,000 units/month $35 / $21"),
         P("pro_a","Pro",21,billing="annual",src=U,credits=20000,credit_unit="compute units",ev="Pro 20,000 units/month $21 /month (yearly; Save $168 compared to monthly)",checked=D8),
         P("max_m","Max",105,src=U,credits=60000,credit_unit="compute units",ev="Max 60,000 units/month $105 monthly"),
         P("max_a","Max",42,billing="annual",src=U,credits=60000,credit_unit="compute units",ev="Max 60,000 units/month: 70% off, $42 /month billed yearly (Save $756 compared to monthly; was $63/mo; FAQ still lists $63/mo)",checked=D8)],
  calcs=[C("nb21_basic_m","Nano Banana 2.1 image, Basic (monthly)","image","vendor_stated_count",plan="basic_m",images_included=200,
           assumptions="Uses the vendor's own '~200 Nano Banana 2.1 generations' estimate (approximate).")],
  gotchas=[G("Compute-unit packs are valid for 90 days.",U),
           G("Plan cards give '~16 Seedance 2.5 videos' without clip length/resolution, so per-second cost is not computed.",U),
           G("On 2026-12-18 the pricing cards show up to 70% off yearly billing (Max 40k $28/mo, Max 60k $42/mo, Business 80k $96/mo) with no stated end date, while the FAQ at the bottom of the same page still lists the regular yearly rates ($42, $63, $160).",U,checked=D8)])

U="https://ltx.io/studio/pricing"
T(id="ltx-studio", name="LTX Studio", category="video", subtype="generator", website="https://ltx.io", status="partial",
  sources=[S(U,"plans","curl","ok",snapshot="ltx")],
  plans=[P("lite_m","Lite",15,src=U,credits=8000,ev="Lite $15 /month (monthly), $12 yearly ($144), 8,000 credits/month"),
         P("standard_m","Standard",35,src=U,credits=28000,ev="Standard $35 monthly / $28 yearly, 28,000 credits/month"),
         P("pro_m","Pro",125,src=U,credits=110000,ev="Pro $125 monthly / $100 yearly, 110,000 credits/month")],
  gotchas=[G("Free plan: personal use license only - cannot be used for business or paid work.",U),
           G("Commercial use license is listed from the Standard plan.",U)],
  notes="Credits per second not on pricing page -> no per-second cost.")

HU = "https://www.hedra.com/pricing"; HUA = "https://api.hedra.com/v3/models/hedra-avatar"
T(id="hedra", name="Hedra", category="video", subtype="generator", website="https://www.hedra.com", status="partial",
  sources=[S(HU,"plans","curl","no_public_prices","Re-checked 2026-12-15: the pricing page lists Model Factory (custom pricing per engagement), GPU compute per GPU-second and CPU sandboxes. It does not list prices for the consumer Play / Hedra Agent subscription.",checked=D5),
           S(HUA,"api","curl","ok","Hedra's public v3 model catalog (JSON). Its price_description field is the per-model API price; the API billing docs tell developers to read each model's published pricing information.",snapshot="hedra_avatar_api",checked=D5)],
  rates=[R("api_avatar_540","Hedra Avatar API, 540p","second",money=0.025,src=HUA,model="Hedra Avatar",resolution="540p",ev="Hedra Avatar: 540p 2.5¢/second, 720p 5¢/second, 1080p 6.25¢/second.",checked=D5),
         R("api_avatar_720","Hedra Avatar API, 720p","second",money=0.05,src=HUA,model="Hedra Avatar",resolution="720p",ev="Hedra Avatar: 540p 2.5¢/second, 720p 5¢/second, 1080p 6.25¢/second.",checked=D5),
         R("api_avatar_1080","Hedra Avatar API, 1080p","second",money=0.0625,src=HUA,model="Hedra Avatar",resolution="1080p",ev="Hedra Avatar: 540p 2.5¢/second, 720p 5¢/second, 1080p 6.25¢/second.",checked=D5)],
  calcs=[C("api_avatar_720","Hedra Avatar API, 720p","video_second","api_direct",rate="api_avatar_720",headline=True,
           assumptions="Prepaid USD API wallet, billed per second of generated video. Hedra Avatar makes a talking video from a start image and an audio track, up to 10 minutes. The Play (Hedra Agent) subscription is priced separately and not published."),
         C("api_avatar_540","Hedra Avatar API, 540p","video_second","api_direct",rate="api_avatar_540"),
         C("api_avatar_1080","Hedra Avatar API, 1080p","video_second","api_direct",rate="api_avatar_1080")],
  gotchas=[G("Hedra Play subscription credits and the API wallet are separate. The API uses a prepaid USD wallet; Play subscription prices are not published on hedra.com/pricing, so no plan prices are shown.","https://www.hedra.com/pricing",checked=D5),
           G("hedra.com/pricing now lists infrastructure pricing (for example an NVIDIA H100 at $3.00 per GPU-hour on demand), a custom-priced Model Factory and CPU sandboxes, not consumer plan prices. These are not comparable with a cost per second of video, so they are not calculated.","https://www.hedra.com/pricing",checked=D5),
           G("Hedra Character 3 is listed as deprecated (use Hedra Avatar); it has the same per-second prices as Hedra Avatar.",HUA,checked=D5),
           G("Hedra's model catalog also resells third-party video, image, audio and language models at their own prices; only Hedra's own Avatar model is listed here.",HUA,checked=D5)],
  notes="Hedra publishes API prices for its own Avatar model only. Its Play subscription prices are not published, so no plan prices are shown (checked 2026-12-15).")

# ============================ VIDEO: AVATARS ============================
U="https://www.heygen.com/pricing"
T(id="heygen", name="HeyGen", category="video", subtype="avatar", website="https://www.heygen.com", status="partial",
  sources=[S(U,"plans","curl","ok",snapshot="heygen",checked=D5), S("https://www.heygen.com/api-pricing","api","curl","js_required")],
  plans=[P("free","Free",0,src=U,ev="$0/mo, 3 videos a month, watermarked, up to 1 minute each",checked=D5),
         P("creator_m","Creator",29,src=U,credits=600,ev="Creator plan costs $29/month (or $24/month if you pay annually); 600 credits",checked=D5),
         P("creator_a","Creator",24,billing="annual",src=U,credits=600,ev="$24/month if you pay annually"),
         P("pro_m","Pro",49,src=U,credits=1000,ev="$49 / mo, 1,000 credits",checked=D5),
         P("business_m","Business",149,src=U,credits=1500,ev="$149 / mo + $20/seat/month, 1,500 credits",checked=D5)],
  gotchas=[G("Free plan: 3 videos/month, watermarked, max 1 minute each.",U),
           G("Credits per avatar minute are not published; cost varies by model, duration and complexity.",U),
           G("Unused credits roll over one month on monthly plans; credits do not carry over after cancellation.",U)],
  affiliate={"allowed": False, "url": None, "note": "OWNER RULE: no affiliate - HeyGen program forbids SEO/blog promotion. Neutral review only."})

U="https://www.synthesia.io/pricing"
T(id="synthesia", name="Synthesia", category="video", subtype="avatar", website="https://www.synthesia.io", status="verified",
  sources=[S(U,"plans","curl","ok",snapshot="synthesia")],
  plans=[P("basic","Basic",0,src=U,credits=500,ev="$0 /month, 500 credits / month, videos carry a Synthesia watermark"),
         P("starter_m","Starter",19,promo_price=9,promo_note="first month",src=U,credits=1250,ev="$19 $9 first month /month, then $19 per month, 1,250 credits / month"),
         P("starter_a","Starter",14,billing="annual",src=U,credits=1250,ev="$14 /month, $168 billed yearly, 15,000 credits / year"),
         P("pro_m","Pro",89,promo_price=49,promo_note="first month",src=U,credits=6000,ev="$89 $49 first month, then $89 per month, 6,000 credits / month"),
         P("pro_a","Pro",59,billing="annual",src=U,credits=6000,ev="$59 /month, $708 billed yearly, 72,000 credits / year")],
  rates=[R("studio_min","Studio avatar video, typical finished minute","minute",credits=100,approx=True,src=U,ev="A typical finished minute uses about 100 credits, more if the avatar is on screen throughout")],
  calcs=[C("studio_starter_m","Avatar video, Starter (monthly)","video_minute","plan_credits",plan="starter_m",rate="studio_min",headline=True,
           assumptions="Vendor's 'about 100 credits per typical finished minute'. NOTE: plan card also says 'Studio video up to ~150 min' - conflicting; flagged for manual review."),
         C("studio_starter_a","Avatar video, Starter (annual)","video_minute","plan_credits",plan="starter_a",rate="studio_min")],
  gotchas=[G("Monthly credits reset each billing period, no rollover; purchased credits valid 12 months.",U),
           G("Free (Basic) videos carry a watermark; Syren videos capped at 3 minutes.",U),
           G("Credits are charged on avatar footage generated; editing 3 seconds re-charges only those seconds.",U)])

U="https://www.colossyan.com/pricing/"
T(id="colossyan", name="Colossyan", category="video", subtype="avatar", website="https://www.colossyan.com", status="verified",
  sources=[S(U,"plans","curl","ok",snapshot="colossyan")],
  plans=[P("starter","Starter",0,src=U,ev="Starter Free ($27/mo value), 20 min/mo with NEO"),
         P("pro_a","Professional",59,billing="annual",src=U,ev="Professional ($59/month annual), 30 min/mo with NEO, 10 min/mo with NEO2, watermark removal",note="+$30/mo per additional member; monthly price not shown")],
  calcs=[C("neo_pro_a","NEO avatar minutes, Professional (annual)","video_minute","vendor_stated_minutes",plan="pro_a",minutes_included=30,headline=True,
           assumptions="Uses the 30 NEO minutes/month included; NEO2 minutes ignored.")],
  gotchas=[G("Unused minutes do not roll over.",U),
           G("Watermark removal is a Professional feature.",U),
           G("Annual plans get all minutes upfront for the year.",U)])

U="https://www.d-id.com/pricing/studio/"
T(id="d-id", name="D-ID", category="video", subtype="avatar", website="https://www.d-id.com", status="partial",
  sources=[S(U,"plans","browser","ok_rendered","rendered in a browser 2026-12-06; the page shows a per-month figure next to a billed-annually total",checked=D2)],
  plans=[P("trial","Trial",0,billing="trial",src=U,checked=D2,ev="Trial $0, 14-day. 3 minutes of Videos/Agents/Video Translate & API. Full-screen watermark. Personal license."),
         P("lite_a","Lite",4.7,billing="annual",src=U,checked=D2,note="billing basis as printed on the page",ev="Lite $4.7/month, $56 billed annually (20% off). 10 min/month. D-ID watermark."),
         P("pro_a","Pro",16,billing="annual",src=U,checked=D2,note="billing basis as printed on the page",ev="Pro $16/month, $191 billed annually (45% off). 15 min/month. AI watermark. Commercial license."),
         P("advanced_a","Advanced",108,billing="annual",src=U,checked=D2,note="billing basis as printed on the page",ev="Advanced $108/month, $1,293 billed annually (45% off). 100 min/month. Custom logo.")],
  gotchas=[G("Video length is rounded up to the nearest 15 seconds (1:10 consumes 1:15).",U),
           G("Unused minutes do not carry over.",U),
           G("Trial and Lite videos carry a D-ID watermark (full-screen on trial).",U),
           G("The page does not say whether the per-month headline is monthly billing or the annual total divided by 12; each plan is shown with the figure and the billed-annually total as printed. No unit cost is calculated.",U,checked=D2)])

U="https://captions.ai/pricing"
T(id="captions", name="Captions", category="video", subtype="avatar", website="https://captions.ai", status="partial",
  sources=[S(U,"plans","curl","ok",snapshot="captions")],
  plans=[P("max","Max",29.99,src=U,credits=500,ev="Max $29.99/mo, 500 credits per month"),
         P("frontier","Frontier",69.99,src=U,credits=1400,ev="$69.99/mo, 1,400 credits per month"),
         P("frontier2x","Frontier 2x",139.99,src=U,credits=2800,ev="$139.99/mo, 2,800 credits")],
  gotchas=[G("Unused credits roll over, balance capped at 3x monthly allowance.",U),
           G("Since the pricing page redesign (seen 2026-12-17) the free plan is listed as $0 with 'Up to 200 free credits to start' (one-time, these credits don't renew); 'Export needs a subscription'. On 2026-12-05 the page described the free version as basic tools only. Paid prices and monthly credits are unchanged. Subscribers can buy extra credits for 7 cents each.",U,checked=D7)],
  notes="Credits per video minute not published -> no per-minute cost.")

# ============================ VIDEO: EDITORS ============================
U="https://invideo.io/pricing/"
T(id="invideo", name="InVideo AI", category="video", subtype="editor", website="https://invideo.io", status="verified",
  sources=[S(U,"plans","curl","ok",snapshot="invideo",checked=D12)],
  plans=[P("starter_m","Starter",20,src=U,credits=400,ev="$20 $10 per seat/mo, billed annually; 400 credits per seat/mo",note="per seat"),
         P("starter_a","Starter",10,billing="annual",src=U,credits=400,ev="$10 per seat/mo billed annually ($120)"),
         P("plus_m","Plus",60,src=U,credits=2000,checked=D5,ev="Was $60. $30 per seat/mo, billed annually; 2,000 credits per seat/mo"),
         P("plus_a","Plus",30,billing="annual",list_price=60,promo_note="'50% off' badge; page banner: 'Christmas sale, Up to 75% off'",src=U,credits=2000,checked=D5,
           ev="Plus 50% off. Was $60. $30 per seat/mo, billed annually. $360 billed annually for 1 seat."),
         P("max_m","Max",150,src=U,credits=5000,checked=D5,ev="Was $150. $75 per seat/mo, billed annually; 5,000 credits per seat/mo"),
         P("max_a","Max",150,billing="annual",list_price=150,promo_price=37,promo_ends="2026-12-17",promo_note="first year only: Christmas sale, 75% off ($450 for the first year, then $1,800/year); offer ends 2026-12-17 12:24 UTC per the page's countdown data",src=U,credits=5000,checked=D6,
           ev="Max 75% off, Limited offer. Was $150. $37 per seat/mo, billed annually. $450 billed annually for 1 seat.. $450 today for 1 year. Then $1,800/year")],
  rates=[R("seed26_720","Seedance 2.6 720p","5s",credits=59,approx=True,src=U,model="Seedance 2.6",resolution="720p",checked=D12,ev="Seedance 2.6 720p ~59 credits/5s (33 videos on Plus, 84 on Max)"),
         R("seed26_1080","Seedance 2.6 1080p","5s",credits=145,approx=True,src=U,model="Seedance 2.6",resolution="1080p",checked=D12,ev="Seedance 2.6 1080p ~145 credits/5s (13 videos on Plus, 34 on Max)"),
         R("seed26_4k","Seedance 2.6 4K","5s",credits=236,approx=True,src=U,model="Seedance 2.6",resolution="4K",checked=D12,ev="Seedance 2.6 4K ~236 credits/5s (8 videos on Plus, 21 on Max)"),
         R("nb3_2k","Nano Banana 3 2K","image",credits=2.41,approx=True,src=U,model="Nano Banana 3",resolution="2K",checked=D12,ev="Nano Banana 3 2K ~2.41 credits/image (165 images on Starter, 829 on Plus, 2,074 on Max)"),
         R("nb3_4k","Nano Banana 3 4K","image",credits=5.44,approx=True,src=U,model="Nano Banana 3",resolution="4K",checked=D12,ev="Nano Banana 3 4K ~5.44 credits/image (73 images on Starter, 367 on Plus, 919 on Max)")],
  calcs=[C("seed26_plus_m","Seedance 2.6 720p, Plus (monthly)","video_second","plan_credits",plan="plus_m",rate="seed26_720",
           assumptions="Vendor rate is marked '~' (approximate). Starter does not include Seedance 2.6 or 2.5."),
         C("seed26_1080_plus_m","Seedance 2.6 1080p, Plus (monthly)","video_second","plan_credits",plan="plus_m",rate="seed26_1080",
           assumptions="Vendor rate is marked '~' (approximate).")],
  gotchas=[G("Unused credits don't roll over to the next month.",U), G("Priced per seat.",U),
           G("Starter does not include Seedance 2.6 or Seedance 2.5 (Plus and Max include Seedance 2.6 up to 4K).",U,checked=D12),
           G("MiniMax H3 Image and MiniMax H3 Image Highspeed are unlimited until 31 December 2026 on Starter, Plus and Max (single generation at a time, shared across all workspace members).",U,checked=D12),
           G("Annual Plus and Starter are shown at 50% off the monthly price. Annual Max (5,000 credits) is in the 'Christmas sale': 75% off the first year ($37 per seat/mo, $450 today for 1 year, then $1,800/year); the page's offer data gives the end as 2026-12-17 12:24 UTC. On 2026-12-15 annual Max was shown at 50% off ($75 per seat/mo, $900 a year). The page text does not show prices for the Max 8,000 and 10,000 credit options.",U,checked=D6)])

U="https://pictory.ai/pricing"
T(id="pictory", name="Pictory", category="video", subtype="editor", website="https://pictory.ai", status="verified",
  sources=[S(U,"plans","curl","ok","earlier canvas run saw 403; 200 on 2026-12-05",snapshot="pictory")],
  plans=[P("starter_a","Starter",25,billing="annual",list_price=29,promo_note="'Was $29' shown next to the annual price; page banner: 'Limited Offer: 40% Off Pro Annual'",src=U,credits=2000,checked=D4,
           ev="$25 Was $29 per month, billed annually; 24,000 credits, up to 360 mins/yr"),
         P("starter_m","Starter",29,src=U,credits=2000,checked=D4,ev="$29 per month, billed monthly; 2,000 credits, up to 30 mins/mth"),
         P("pro_a","Professional",35,billing="annual",list_price=59,promo_note="'Was $59'; banner: 'Limited Offer: 40% Off Pro Annual'",src=U,credits=6000,checked=D4,ev="$35 Was $59 per month, billed annually; 72,000 credits, up to 1,080 mins/yr"),
         P("teams_a","Teams",119,billing="annual",list_price=199,promo_note="'Was $199'",src=U,credits=18000,checked=D4,ev="$119 Was $199 per month, billed annually; 216,000 credits, up to 3,600 mins/yr")],
  calcs=[C("starter_a_min","Video minutes, Starter (annual, current offer)","video_minute","vendor_stated_minutes",plan="starter_a",minutes_included=30,headline=True,promo=True,
           assumptions="Vendor: 24,000 credits = up to 360 min/yr (30 min/month). Current discounted price."),
         C("pro_a_min","Video minutes, Professional (annual, current offer)","video_minute","vendor_stated_minutes",plan="pro_a",minutes_included=90,promo=True,
           assumptions="1,080 min/yr = 90/month.")],
  gotchas=[G("Annual plans grant all credits upfront.",U), G("Annual prices are shown next to a struck-through 'Was' price under a 'Limited Offer: 40% Off Pro Annual' banner; the page gives no end date for the offer.",U,checked=D4)])

U="https://fliki.ai/pricing"
T(id="fliki", name="Fliki", category="video", categories=["video","voice"], subtype="editor", website="https://fliki.ai", status="partial",
  sources=[S(U,"plans","browser","ok_rendered","rendered in a browser 2026-12-06",snapshot="fliki",checked=D2)],
  plans=[P("free","Free",0,src=U,credits=3,checked=D2,ev="Free $0, 3 credits/month, 720p, Fliki watermark."),
         P("standard","Standard",28,src=U,credits=180,checked=D2,ev="Standard monthly $28/user/month, 180 credits/month. 1080p, videos up to 15 min, commercial rights."),
         P("standard_a","Standard",21,billing="annual",src=U,checked=D2,ev="Standard yearly $21/user/month ($252 billed annually), 2160 credits/year. 1080p, videos up to 15 min, commercial rights."),
         P("premium","Premium",88,src=U,credits=600,checked=D2,ev="Premium monthly $88, 600 credits/month. Videos up to 40 min, API."),
         P("premium_a","Premium",66,billing="annual",src=U,checked=D2,ev="Premium yearly $66 ($792/year), 7200 credits/year. Videos up to 40 min, API.")],
  gotchas=[G("Free plan exports carry a Fliki watermark.",U),
           G("Credits are re-charged every time text/voice is reprocessed; 180 'minutes of credits' ≈ 60-90 min of finished video per vendor.",U),
           G("The vendor estimator says 5 minutes of video = 2.5 credits (0.5 credits per minute), assuming AI video and avatars in about 25% of the video. This is an estimate, not a rate.",U,checked=D2),
           G("The compare table shows 36 credits for Free (looks like a yearly figure) while the plan card shows 3 credits per month. We use the card.",U,checked=D2)])

T(id="veed", name="VEED", category="video", subtype="editor", website="https://www.veed.io", status="partial",
  sources=[S("https://www.veed.io/pricing","plans","browser","ok_rendered","rendered in a browser 2026-12-06; yearly view only (monthly toggle not read)",checked=D2)],
  plans=[P("creator_a","Creator",12,billing="annual",src="https://www.veed.io/pricing",checked=D2,ev="Creator $12 per user/month billed yearly. 6,000 credits/year. AI Talking video up to 12 min, AI video assets up to 125 min. 1080p without VEED logo. 5 GB."),
         P("pro_a","Pro",22,billing="annual",src="https://www.veed.io/pricing",checked=D2,ev="Pro $22 per user/month billed yearly. 18,000 credits/year. AI Talking video up to 37 min, AI video assets up to 375 min. 4K."),
         P("enterprise","Enterprise",None,src="https://www.veed.io/pricing",checked=D2,ev="Enterprise: custom pricing.")],
  gotchas=[G("AI credits do not carry over; translation minutes don't roll over.","https://www.veed.io/pricing"),
           G("Priced per seat (editor).","https://www.veed.io/pricing"),
           G("Monthly-billing prices were not read; only the yearly view is captured.","https://www.veed.io/pricing",checked=D2),
           G("The page estimator says up to 75 talking videos a year at 30 seconds each with 18,000 credits. This is the vendor's estimate, not a published rate.","https://www.veed.io/pricing",checked=D2)])

U="https://www.capcut.com/pricing"
T(id="capcut", name="CapCut", category="video", subtype="editor", website="https://www.capcut.com", status="partial",
  sources=[S(U,"plans","webfetch","ok_rendered","rendered fetch 2026-12-15 showed USD (US visitor); the page is geo-localised (GBP seen earlier from another region) and says 'Displayed pricing is for reference only. Sign in to see final pricing, taxes, and any applicable offers'",snapshot="capcut",checked=D5)],
  plans=[P("pro_usd_m","Pro",19.99,src=U,credits=1200,checked=D5,ev="Pro USD 19.99 /month; 1200 monthly AI credits; Generate up to 240s at 720p or 600s at 480p with Seedance 2.0 Mini"),
         P("pro_usd_a","Pro",15.0,billing="annual",src=U,credits=1200,checked=D5,ev="Pro USD 179.99 /year (about $15.00/month); 1200 monthly AI credits"),
         P("ultra_usd_m","Ultra",79,src=U,credits=8645,checked=D5,ev="Ultra USD 79 /month; 8645 monthly AI credits; Generate up to 1,700s at 720p or 4,300s at 480p with Seedance 2.0 Mini"),
         P("ultra_usd_a","Ultra",75.0,billing="annual",src=U,credits=8645,checked=D5,ev="Ultra USD 900 /year (about $75.00/month); 8645 monthly AI credits"),
         P("team_usd_m","Team",12.49,src=U,checked=D5,ev="Team USD 12.49 /month per seat (2 seats; USD 12 /month per seat at 5 or 7 seats); 1200 monthly AI credits per seat")],
  calcs=[C("pro_720","Seedance 2.0 Mini 720p, Pro","video_second","vendor_stated_seconds",plan="pro_usd_m",seconds_per=240,
           assumptions="Vendor: 'Generate up to 240s at 720p' on Pro (USD list price as shown to a US visitor; page says the displayed price is for reference only).")],
  gotchas=[G("Prices are regional and the page says 'Displayed pricing is for reference only. Sign in to see final pricing, taxes, and any applicable offers for your account.' We saw USD on 2026-12-15; an earlier check from another region saw GBP 21.99 (Pro), 58 (Ultra) and 13.49 (Team per seat) with 6,464 Ultra credits. Amounts are not converted.",U,checked=D5),
           G("Per-second Seedance prices advertised are first-month prices: Seedance 2.5 from $0.12/sec on Pro and $0.18/sec on Ultra, Seedance 2.0 Mini at 480p from $0.007/sec on Pro and $0.009/sec on Ultra (promo, not headline).",U,checked=D5),
           G("Team shows 'Sign in to save up to 80% on Team'; Team seat prices fall with seat count (USD 12.49 per seat at 2 seats, USD 12 at 5 and 7 seats). Renews automatically.",U,checked=D5)])

U="https://www.opus.pro/pricing"
T(id="opusclip", name="OpusClip", category="video", subtype="editor", website="https://www.opus.pro", status="partial",
  sources=[S(U,"plans","curl","ok",snapshot="opus")],
  plans=[P("free","Free",0,src=U,credits=60,ev="$0, 60 credits, has watermark"),
         P("starter_m","Starter",15,src=U,credits=150,ev="$15 billed monthly, 150 credits per month (monthly only)"),
         P("pro_a","Pro",14.5,billing="annual",list_price=29,src=U,credits=300,ev="$29 / $14.5 USD /mo, $174 billed annually, 3600 credits over 12 months")],
  gotchas=[G("Free plan exports have a watermark.",U), G("Unused credits roll over for 2 months.",U)],
  notes="The pricing page does not give a credit-to-minute conversion.")

# ============================ VOICE ============================
U="https://elevenlabs.io/pricing"; UA="https://elevenlabs.io/pricing/api"
T(id="elevenlabs", name="ElevenLabs", category="voice", subtype="tts", website="https://elevenlabs.io", status="verified",
  sources=[S(U,"plans","curl","ok",snapshot="elevenlabs"), S(UA,"api","curl","ok",snapshot="elevenlabs_api")],
  plans=[P("starter_m","Starter",6,promo_price=1,promo_note="first month",promo_ends="2026-12-29",src=U,credits=30000,checked=D7,ev="$1 first month, then $6 per month; ~30 TTS minutes; page banner: First month for $1 ... Ends December 29"),
         P("starter_a","Starter",5,billing="annual",src=U,credits=30000,ev="$60 a year = $5/mo"),
         P("creator_m","Creator",22,promo_price=11,promo_note="first month",src=U,credits=121000,ev="$11 first month, then $22; ~121 minutes"),
         P("pro_m","Pro",99,src=U,credits=600000,ev="$99/mo; ~600 minutes"),
         P("scale_m","Scale",299,src=U,credits=1800000,ev="$299/mo; 1,800,000 credits")],
  rates=[R("api_v4","API Eleven v4","1k_chars",money=0.08,src=UA,ev="v4 $0.08 Price per 1K characters, ~$0.08/minute"),
         R("api_flash","API Flash / Turbo","1k_chars",money=0.04,src=UA,ev="Flash / Turbo $0.04 Price per 1K characters"),
         R("ui_min","Web TTS minute","minute",credits=1000,approx=True,src=U,ev="Starter ~30 minutes for 30k credits; 1 credit per character on website")],
  calcs=[C("starter_m_min","TTS on Starter (monthly, after promo)","audio_minute","vendor_stated_minutes",plan="starter_m",minutes_included=30,headline=True,
           assumptions="Vendor table: ~30 TTS minutes on Starter."),
         C("creator_m_min","TTS on Creator (monthly)","audio_minute","vendor_stated_minutes",plan="creator_m",minutes_included=121),
         C("api_v4_min","API Eleven v4","audio_minute","api_direct_vendor_minute",rate="api_v4",
           assumptions="Vendor states 1K characters ≈ 1 minute ('~$0.08/minute')."),
         C("api_flash_min","API Flash/Turbo","audio_minute","api_direct_vendor_minute",rate="api_flash")],
  gotchas=[G("Promo: first month $1 (Starter) ends December 29, 2026 per the page banner (on 2026-12-05 the banner said December 15); then $6/month.",U,checked=D7),
           G("Unused credits roll over up to two months on paid plans (balance capped).",U),
           G("Dubbing uses 2,000 credits/min with watermark or 3,000 without.",U),
           G("Seats: every plan from Free to Business now includes 11 Full seats plus 20 Basic seats; teams that need more than 11 Full seats need Enterprise. On 2026-12-05 the page gave Scale 3 seats and Business 10 seats.",U,checked=D7)],
  affiliate={"allowed": True, "url": None, "note": "22% first 12 months (canvas) - apply"})

U="https://murf.ai/pricing"
T(id="murf", name="Murf AI", category="voice", subtype="tts", website="https://murf.ai", status="partial",
  sources=[S(U,"plans","browser","ok_rendered","Studio tab rendered in a browser 2026-12-06; annual-billing figures (monthly toggle not read)",checked=D2),
           S(U,"api","webfetch","ok_rendered","API tab")],
  plans=[P("free","Free",0,src=U,checked=D2,ev="Free $0. 10 minutes voice. No commercial rights."),
         P("creator_a","Creator",19,billing="annual",src=U,checked=D2,ev="Creator $19/month, $228 billed annually. 24 hrs/year voice. Commercial rights."),
         P("business_a","Business",66,billing="annual",src=U,checked=D2,ev="Business $66/month, $792 billed annually. 96 hrs/year. Business license.")],
  rates=[R("api_falcon","API Falcon 2.1 TTS","1k_chars",money=0.01,src=U,ev="Text to Speech ... time-to-first-audio under 100ms $0.01 / 1000 characters"),
         R("api_gen3","API Gen3 studio TTS","1k_chars",money=0.03,src=U,ev="Studio-quality speech synthesis ... $0.03 / 1000 characters")],
  calcs=[C("api_falcon_k","Falcon 2.1 API","per_1k_chars","api_direct",rate="api_falcon",headline=True),
         C("api_gen3_k","Gen3 API","per_1k_chars","api_direct",rate="api_gen3"),
         C("creator_a_min","Studio Creator (annual billing)","audio_minute","vendor_stated_minutes",plan="creator_a",minutes_included=120,
           assumptions="Vendor states 24 hrs/year (1,440 min); shown as 120 min per month. Annual-billing price; the monthly toggle was not read."),
         C("business_a_min","Studio Business (annual billing)","audio_minute","vendor_stated_minutes",plan="business_a",minutes_included=480,
           assumptions="Vendor states 96 hrs/year (5,760 min); shown as 480 min per month. Annual-billing price; the monthly toggle was not read.")],
  gotchas=[G("Purchased API credit never expires.",U,checked=D2),
           G("Free plan has no commercial rights; Creator adds commercial rights.",U,checked=D2)],
  affiliate={"allowed": True, "url": None, "note": "20% for 24 months (canvas) - apply"})

T(id="speechify", name="Speechify", category="voice", subtype="tts", website="https://speechify.com", status="partial",
  sources=[S("https://speechify.com/pricing/","plans","curl","ok",snapshot="speechify")],
  plans=[P("premium_m","Premium (reader app)",29,src="https://speechify.com/pricing/",ev="Premium $29 /Month or $139 billed yearly"),
         P("premium_a","Premium (reader app)",round(139/12,2),billing="annual",src="https://speechify.com/pricing/",ev="$139 billed yearly")],
  notes="Premium is the listening/reader app, not voice-over generation. Speechify Studio / API prices not captured.")

U="https://www.cartesia.ai/pricing"
T(id="cartesia", name="Cartesia", category="voice", subtype="tts", website="https://cartesia.ai", status="verified",
  sources=[S(U,"plans","curl","ok",snapshot="cartesia")],
  plans=[P("free","Free",0,src=U,credits=20000,ev="$0 /mo, 20K credits / month, ~27 TTS minutes"),
         P("pro","Pro",5,src=U,credits=100000,ev="$5 /mo, 100K credits / month, 133 Text to Speech minutes / month"),
         P("startup","Startup",49,src=U,credits=1250000,ev="$49 /mo, 1.25M credits, ~1,667 minutes"),
         P("scale","Scale",299,src=U,credits=8000000,ev="$299 /mo, 8M credits, ~10,667 minutes")],
  calcs=[C("pro_min","Sonic TTS, Pro","audio_minute","vendor_stated_minutes",plan="pro",minutes_included=133,headline=True),
         C("scale_min","Sonic TTS, Scale","audio_minute","vendor_stated_minutes",plan="scale",minutes_included=10667)])

U="https://platform.openai.com/docs/pricing"
T(id="openai-tts", name="OpenAI TTS (API)", category="voice", subtype="tts", website="https://platform.openai.com", status="partial",
  sources=[S(U,"api","curl","ok","prices embedded in page data; TTS models flagged deprecated",snapshot="openai_platform")],
  rates=[R("tts1","tts-1 (deprecated)","1k_chars",money=0.015,src=U,ev="tts-1: $15.00 / 1M characters (deprecated: true)"),
         R("mini_tts_out","gpt-4o-mini-tts audio output (deprecated)","1m_tokens",money=12,src=U,ev="gpt-4o-mini-tts Audio output 12 per 1M tokens; Text input 0.6")],
  calcs=[C("tts1_k","tts-1 (deprecated model)","per_1k_chars","api_direct",rate="tts1",headline=True)],
  gotchas=[G("OpenAI's pricing data marks tts-1, tts-1-hd and gpt-4o-mini-tts as deprecated.",U)],
  affiliate={"allowed": False, "url": None, "note": "No affiliate program"})

U="https://cloud.google.com/text-to-speech/pricing"; UA="https://ai.google.dev/gemini-api/docs/pricing"
T(id="google-tts", name="Google Cloud TTS / Gemini TTS", category="voice", subtype="tts", website="https://cloud.google.com/text-to-speech", status="verified",
  sources=[S(U,"api","curl","ok",snapshot="google_tts"), S(UA,"api","webfetch","ok_rendered",snapshot="gemini_api_webfetch")],
  rates=[R("chirp3hd","Chirp 3: HD voices","1k_chars",money=0.03,src=U,ev="US$30 per 1 million characters (after 1M free)"),
         R("neural2","Neural2 voices","1k_chars",money=0.016,src=U,ev="US$16 per 1 million characters"),
         R("standard","Standard / WaveNet voices","1k_chars",money=0.004,src=U,ev="US$4 per 1 million characters"),
         R("gem38tts","Gemini 3.8 Flash TTS (audio output)","10s",money=0.00225,src=UA,ev="Equivalent to $0.00225 per 10s audio through December 31, 2026. $0.0045 per 10s starting January 1, 2027")],
  calcs=[C("chirp_k","Chirp 3 HD","per_1k_chars","api_direct",rate="chirp3hd",headline=True),
         C("gem38_min","Gemini 3.8 Flash TTS (output audio only)","audio_minute","api_direct_time",rate="gem38tts",
           assumptions="Audio output tokens only; text input tokens extra. Price doubles on 2027-01-01.")],
  gotchas=[G("Gemini 3.8 Flash TTS price doubles on January 1, 2027 ($9 -> $18 per 1M audio tokens).",UA),
           G("Free monthly tiers: 1M chars (Chirp 3 HD, Neural2), 4M (Standard/WaveNet).",U)],
  affiliate={"allowed": False, "url": None, "note": "No affiliate program"})

U="https://aws.amazon.com/polly/pricing/"
T(id="amazon-polly", name="Amazon Polly", category="voice", subtype="tts", website="https://aws.amazon.com/polly/", status="verified",
  sources=[S(U,"api","curl","ok",snapshot="polly",checked=D5)],
  rates=[R("standard","Standard voices","1k_chars",money=0.004,src=U,ev="Standard voices are priced at $4.00 per 1 million characters",checked=D5),
         R("neural","Neural voices","1k_chars",money=0.016,src=U,ev="Neural voices are priced at $16.00 per 1 million characters",checked=D5),
         R("generative","Generative voices","1k_chars",money=0.03,src=U,ev="Generative voices are priced at $30 per 1 million characters",checked=D5),
         R("longform","Long-Form voices","1k_chars",money=0.1,src=U,ev="Long-Form voices are priced at $100.00 per 1 million characters",checked=D5)],
  calcs=[C("neural_k","Neural voices","per_1k_chars","api_direct",rate="neural",headline=True),
         C("gen_k","Generative voices","per_1k_chars","api_direct",rate="generative")],
  gotchas=[G("AWS GovCloud prices are higher ($4.80 / $19.20 / $36 per 1M chars).",U,checked=D5),
           G("Free tier: Standard voices 5M characters a month; Neural 1M, Long-Form 500K and Generative 100K characters a month for the first 12 months.",U,checked=D5)],
  affiliate={"allowed": False, "url": None, "note": "No affiliate program"})

T(id="wellsaid", name="WellSaid", category="voice", subtype="tts", website="https://www.wellsaid.io", status="missing",
  sources=[S("https://www.wellsaid.io/ai-voice-pricing","plans","curl","no_public_prices","Re-checked 2026-12-15: the page says every plan is custom-scoped and quoted by sales ('Talk to sales for a quote'); no plan prices and no free plan are published.",checked=D5)],
  gotchas=[G("WellSaid does not publish prices. Its pricing page says: 'Every WellSaid plan is custom-scoped to your team ... Most plans combine a platform fee with usage. Talk to sales for a quote based on your content.' It also says 'WellSaid doesn't offer a free plan', so no price or cost per minute is shown.","https://www.wellsaid.io/ai-voice-pricing",checked=D5),
           G("The pricing page states a commercial license for every voice and offers a demo instead of public prices.","https://www.wellsaid.io/ai-voice-pricing",checked=D5),
           G("Per the same page, plans are measured on finished voiceover, not characters; auditioning voices and re-renders do not add to the bill.","https://www.wellsaid.io/ai-voice-pricing",checked=D5)],
  notes="WellSaid publishes no prices (custom quotes only), checked 2026-12-15, so no price is shown.")

# ============================ IMAGES ============================
U="https://docs.midjourney.com/hc/en-us/articles/27870484040333-Comparing-Midjourney-Plans"
T(id="midjourney", name="Midjourney", category="image", subtype="image", website="https://www.midjourney.com", status="verified",
  sources=[S("https://www.midjourney.com/pricing","plans","webfetch","ok_rendered","rendered fetch 2026-12-15 shows monthly and yearly prices for all four plans (curl returns 403)",checked=D5), S(U,"plans","webfetch","ok_rendered","official help center; curl 403",checked=D5)],
  plans=[P("basic_m","Basic",10,src=U,credits=200,credit_unit="fast GPU minutes",checked=D5,ev="Monthly $10; Annual $96 ($8/month); Fast GPU 3.3 hr/month (200 minutes)"),
         P("basic_a","Basic",8,billing="annual",src=U,credits=200,credit_unit="fast GPU minutes",checked=D5,ev="$96 ($8 / month)"),
         P("standard_m","Standard",30,src=U,credits=900,credit_unit="fast GPU minutes",checked=D5,ev="$30; 15 hr/month; unlimited Relax images"),
         P("standard_a","Standard",24,billing="annual",src=U,credits=900,credit_unit="fast GPU minutes",checked=D5,ev="Annual $288 ($24 / month)"),
         P("pro_m","Pro",60,src=U,credits=1800,credit_unit="fast GPU minutes",checked=D5,ev="$60; 30 hr/month"),
         P("pro_a","Pro",48,billing="annual",src=U,credits=1800,credit_unit="fast GPU minutes",checked=D5,ev="Annual $576 ($48 / month)"),
         P("mega_m","Mega",120,src=U,credits=3600,credit_unit="fast GPU minutes",checked=D5,ev="$120; 60 hr/month"),
         P("mega_a","Mega",96,billing="annual",src=U,credits=3600,credit_unit="fast GPU minutes",checked=D5,ev="Annual $1,152 ($96 / month)")],
  gotchas=[G("All plans auto-renew monthly or yearly unless set to cancel.",U,checked=D5),
           G("Companies with > $1M gross revenue/year must buy Pro or Mega.",U,checked=D5),
           G("No per-image price: plans sell GPU time; extra fast time $4/hr.",U,checked=D5)],
  affiliate={"allowed": False, "url": None, "note": "No affiliate program"})

U="https://platform.openai.com/docs/pricing"; UG="https://developers.openai.com/api/docs/guides/image-generation"
T(id="gpt-image", name="GPT Image (OpenAI API)", category="image", subtype="image", website="https://platform.openai.com", status="partial",
  sources=[S(U,"api","curl","ok",snapshot="openai_docs_pricing"), S(UG,"api","curl","ok","per-image cost is only in an interactive calculator",snapshot="openai_imgguide")],
  rates=[R("out_tokens","gpt-image-2.6 image output","1m_tokens",money=30,src=U,ev="gpt-image-2.6-sunburst | Image | $8.00 input | $30.00 output")],
  gotchas=[G("Billed per token; per-image cost depends on quality and size (calculator only).",UG),
           G("Responses API adds the mainline model's tokens on top of image cost.",UG)],
  notes="No fixed per-image price is published; billed by tokens, so no per-image cost is computed.",
  affiliate={"allowed": False, "url": None, "note": "No affiliate program"})

U="https://ai.google.dev/gemini-api/docs/pricing"
T(id="gemini-image", name="Gemini Image (Nano Banana)", category="image", subtype="image", website="https://ai.google.dev", status="verified",
  sources=[S(U,"api","webfetch","ok_rendered",snapshot="gemini_api_webfetch")],
  rates=[R("nb21_1k","Nano Banana 2.1, 1K","image",money=0.0336,src=U,ev="$30.00 (images) Equivalent to $0.0336 per 1K image"),
         R("nb2_1k","Nano Banana 2 (Gemini 3.1 Flash Image), 1K","image",money=0.067,src=U,ev="$0.067 per 1K image"),
         R("nbpro_1k","Nano Banana Pro, 1K/2K","image",money=0.134,src=U,ev="Equivalent to $0.134 per 1K/2K image")],
  calcs=[C("nb21","Nano Banana 2.1, 1K","image","api_direct",rate="nb21_1k",headline=True),
         C("nbpro","Nano Banana Pro, 1K/2K","image","api_direct",rate="nbpro_1k")],
  affiliate={"allowed": False, "url": None, "note": "No affiliate program"})

U="https://leonardo.ai/pricing/"; UB="https://leonardo.ai/news/midjourney-vs-leonardo-ai"
T(id="leonardo", name="Leonardo.Ai", category="image", subtype="image", website="https://leonardo.ai", status="partial",
  sources=[S(U,"plans","webfetch","ok_rendered","curl 403; rendered fetch 2026-12-15 shows $12 / $30 / $60 per month ex. tax; the page's yearly/monthly toggle state is not visible in the text, so the billing period was confirmed on Leonardo's own comparison article (below)",snapshot="leonardo_webfetch",checked=D5),
           S(UB,"plans","webfetch","ok","Leonardo.Ai's own article 'Midjourney vs Leonardo.Ai: Price & Features (2026)' (last updated Nov 29, 2026) states monthly and yearly prices: Essential $12 / $10, Premium $30 / $24, Ultimate $60 / $48 per month billed monthly / yearly",checked=D5)],
  plans=[P("essential","Essential",12,src=U,credits=8500,credit_unit="fast tokens",checked=D5,ev="Essential $12 /month ex. tax, Fast Tokens 8,500 / month; Leonardo article: 'Essential plan costs $10/month billed yearly ($12 billed monthly)'"),
         P("essential_a","Essential",10,billing="annual",src=UB,credits=8500,credit_unit="fast tokens",checked=D5,ev="'The Essential plan costs $10/month billed yearly ($12 billed monthly)'"),
         P("premium","Premium",30,src=U,credits=25000,credit_unit="fast tokens",checked=D5,ev="$30 /month, 25,000 / month; Leonardo article: 'Premium plan costs $24/month billed yearly ($30 billed monthly)'"),
         P("premium_a","Premium",24,billing="annual",src=UB,credits=25000,credit_unit="fast tokens",checked=D5,ev="'The Premium plan costs $24/month billed yearly ($30 billed monthly)'"),
         P("ultimate","Ultimate",60,src=U,credits=60000,credit_unit="fast tokens",checked=D5,ev="$60 /month, 60,000 / month; Leonardo article: 'Ultimate plan costs $48/month billed yearly ($60 billed monthly)'"),
         P("ultimate_a","Ultimate",48,billing="annual",src=UB,credits=60000,credit_unit="fast tokens",checked=D5,ev="'The Ultimate plan costs $48/month billed yearly ($60 billed monthly)'")],
  gotchas=[G("Public (non-private) generations can be used to train AI models.",U), G("Subscription tokens are non-refundable.",U),
           G("Free plan: 150 fast tokens per day. Teams: Starter $72/month for 3 seats ($24 per seat), Growth $144/month ($48 per seat), ex. tax.",U,checked=D5)],
  notes="No credit-to-image conversion is published on the pricing page (token cost varies by model and settings), so no cost per image is computed.",
  affiliate={"allowed": False, "url": None, "note": "Affiliate program closed Apr 7 2026 (canvas)"})

U="https://ideogram.ai/pricing"
T(id="ideogram", name="Ideogram", category="image", subtype="image", website="https://ideogram.ai", status="verified",
  sources=[S(U,"plans+api","webfetch","ok_rendered","curl gets JS shell",snapshot="ideogram_webfetch")],
  plans=[P("plus_m","Plus",20,src=U,credits=2400,credit_unit="priority credits",ev="Plus costs $20 per month; yearly $15/month ($180); 2,400 priority credits/mo"),
         P("plus_a","Plus",15,billing="annual",src=U,credits=2400,credit_unit="priority credits",ev="$15 per month, $180 billed annually"),
         P("pro_m","Pro",60,src=U,credits=7500,credit_unit="priority credits",ev="Pro $60 monthly / $42 yearly; 7,500 priority credits/mo")],
  rates=[R("api_46_low_1k","API Ideogram 4.6 Generate Low 1K","image",money=0.03,src=U,ev="Ideogram 4.6 Generate Low 1K | US $0.03"),
         R("api_46_vlow_1k","API Ideogram 4.6 Generate Very Low 1K","image",money=0.008,src=U,ev="Very Low 1K US $0.008"),
         R("api_46_high_1k","API Ideogram 4.6 Generate High 1K","image",money=0.10,src=U,ev="High 1K US $0.10")],
  calcs=[C("api_low","Ideogram 4.6 API, Low quality 1K","image","api_direct",rate="api_46_low_1k",headline=True),
         C("api_high","Ideogram 4.6 API, High quality 1K","image","api_direct",rate="api_46_high_1k")],
  gotchas=[G("Unused priority credits expire each billing cycle; purchased credits expire 365 days after purchase.",U),
           G("API fees are non-refundable; pricing may change with 14 days' notice.",U)])

U="https://bfl.ai/pricing"
T(id="flux-bfl", name="FLUX (Black Forest Labs)", category="image", subtype="image", website="https://bfl.ai", status="verified",
  sources=[S(U,"api","curl","ok",snapshot="bfl")],
  rates=[R("f31fast_1k","FLUX 3.1 Image Fast, 1K","image",money=0.015,src=U,ev="FLUX 3.1 Image Fast 50% off until 17 Dec | 1K $0.015 $0.0075 /img"),
         R("f31q_1k","FLUX 3.1 Image Quality, 1K","image",money=0.03,src=U,ev="FLUX 3.1 Image Quality 1K $0.03 $0.015 /img"),
         R("f3klein_1k","FLUX 3 Image Klein, 1K","image",money=0.009,src=U,ev="FLUX 3 Image Klein 1K $0.009 /img"),
         R("f3video_hd","FLUX 3 Video HD","second",money=0.15,src=U,ev="Text / Image -> Video, HD $0.15 /s")],
  calcs=[C("f31fast","FLUX 3.1 Fast 1K (list price)","image","api_direct",rate="f31fast_1k",headline=True,
           assumptions="List price; 25% promo ($0.01125) until Dec 31, 2026 stored separately (was 50%, $0.0075, until Dec 17)."),
         C("f3klein","FLUX 3 Klein 1K","image","api_direct",rate="f3klein_1k")],
  promos=[dict(rate="f31fast_1k", promo_money=0.01125, ends="2026-12-31", source_url=U),
          dict(rate="f31q_1k", promo_money=0.0225, ends="2026-12-31", source_url=U)],
  gotchas=[G("FLUX 3.1 Image Fast and Quality are listed at 25% off until December 31, 2026 (Fast 1K $0.01125, Quality 1K $0.0225 per image). Until 17 December the same models were listed at 50% off (Fast 1K $0.0075, Quality 1K $0.015). List prices are unchanged.",U,checked=D7), G("Pay-as-you-go, no subscription.",U)])

U="https://www.adobe.com/products/firefly/plans.html"
T(id="adobe-firefly", name="Adobe Firefly", category="image", subtype="image", website="https://www.adobe.com/products/firefly.html", status="verified",
  sources=[S(U,"plans","webfetch","ok_rendered","curl 403",snapshot="firefly_webfetch")],
  plans=[P("standard","Firefly Standard",9.99,src=U,credits=2000,credit_unit="generative credits",ev="US$ 9.99/mo; 2,000 credits to generate up to 400 images and 20 five-second videos"),
         P("pro","Firefly Pro",19.99,src=U,credits=4000,credit_unit="generative credits",ev="US$ 19.99/mo — 4,000 generative credits"),
         P("proplus","Firefly Pro Plus",49.99,src=U,credits=10000,credit_unit="generative credits",ev="US$ 49.99/mo — 10,000 generative credits"),
         P("premium","Firefly Premium",199.99,src=U,credits=50000,credit_unit="generative credits",ev="US$ 199.99/mo — 50,000 generative credits")],
  calcs=[C("std_img","Credit-based image, Firefly Standard","image","vendor_stated_count",plan="standard",images_included=400,headline=True,
           assumptions="Vendor: 2,000 credits = up to 400 images. Standard Firefly image generations are unlimited on paid plans; this covers credit-based (premium/partner) generations."),
         C("std_vid","5-second video, Firefly Standard","video_second","vendor_stated_seconds",plan="standard",seconds_per=100,
           assumptions="Vendor: up to 20 five-second videos = 100 s.")],
  gotchas=[G("Outputs from Adobe's own Firefly models are commercially safe; partner-model outputs are your responsibility.",U),
           G("Paid plans keep unlimited standard image/vector generations after credits run out.",U)])

U="https://www.recraft.ai/docs/api-reference/pricing"
T(id="recraft", name="Recraft", category="image", subtype="image", website="https://www.recraft.ai", status="partial",
  sources=[S("https://www.recraft.ai/pricing","plans","browser","ok_rendered","annual view (save 20%), USD excl. VAT; monthly prices not read. Rendered 2026-12-06",snapshot="recraft",checked=D2), S(U,"api","curl","ok",snapshot="recraft_api")],
  plans=[P("free","Free",0,src="https://www.recraft.ai/pricing",checked=D2,ev="Free $0: limited credits, 3 generations per style per day, public images, no commercial use."),
         P("basic_a","Basic",10,billing="annual",credits=1000,src="https://www.recraft.ai/pricing",checked=D2,ev="Basic $10/month billed annually ($120), 1000 credits/month, commercial + private."),
         P("pro_a","Pro",16,billing="annual",credits=2000,src="https://www.recraft.ai/pricing",checked=D2,ev="Pro $16/month billed annually ($192), 2000 credits/month (selector 2k-16k), includes video (Kling, Veo and others)."),
         P("teams_a","Teams",18,billing="annual",credits=2000,src="https://www.recraft.ai/pricing",checked=D2,ev="Teams $18/month/seat billed annually ($211), 2000 credits/seat.")],
  rates=[R("v41","Recraft V4.1 (API)","image",money=0.035,src=U,ev="V4.1 | $0.035 | 35"),
         R("v41flash","Recraft V4.1 Flash V2 (API)","image",money=0.007,src=U,ev="V4.1 Flash V2 | $0.007 | 7"),
         R("v41vector","Recraft V4.1 Vector (API)","image",money=0.08,src=U,ev="V4.1 Vector | $0.08")],
  calcs=[C("v41","Recraft V4.1 API","image","api_direct",rate="v41",headline=True),
         C("v41vector","Recraft V4.1 Vector API","image","api_direct",rate="v41vector")],
  gotchas=[G("Subscription credits reset each cycle, no rollover; top-up credits never expire.","https://www.recraft.ai/pricing"),
           G("The pricing page does not state a credit cost per image, so no per-image cost is calculated for the plans. Prices are USD excluding VAT; the monthly toggle was not read.","https://www.recraft.ai/pricing",checked=D2),
           G("API: no free units; packages non-refundable; can't use outputs to train AI models.",U)])

DISCONTINUED = [
  dict(id="sora", name="OpenAI Sora", event_id="sora-shutdown",
       note="Sora web and app discontinued April 26, 2026; Sora API discontinued September 24, 2026.",
       source_url="https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation", checked_at=CHECKED),
  dict(id="playht", name="PlayHT", event_id="playht-shutdown",
       note="Official homepage (archived 2026-03-10) states: “We have shut down the service.” Live site did not respond on 2026-12-05. A Dec 31, 2025 end date is not verified from an official page.",
       source_url="https://web.archive.org/web/20260310162301/https://play.ht/", checked_at=CHECKED),
]


# ============================ NEW CATEGORIES (2026-12-11) ============================
# Music, speech to text, AI coding assistants, 3D generation, plus new avatar-video tools.
# Every figure below was read on D3 from the vendor's own page (copies in snapshots/raw/nc_*).
D3 = "2026-12-11"

# ---------------- AI MUSIC ----------------
U = "https://suno.com/pricing"
T(id="suno", name="Suno", category="music", subtype="music", website="https://suno.com", status="verified",
  sources=[S(U, "plans", "curl", "ok", snapshot="nc_suno", checked=D3)],
  plans=[P("free","Free",0,src=U,ev="Free $0 / month, Free forever; 50 song credits per day; No monthly song downloads; No commercial rights",checked=D3),
         P("pro_m","Pro",10,src=U,credits=2500,credit_unit="song credits",ev="Pro $10 $8 / month (Monthly / Annual toggle), Billed $96/year; 2,500 song credits per month; 20 song downloads per month; Commercial use rights",checked=D3),
         P("pro_a","Pro",8,billing="annual",src=U,credits=2500,credit_unit="song credits",ev="Pro $8 / month, Billed $96/year",checked=D3),
         P("premier_m","Premier",30,src=U,credits=10000,credit_unit="song credits",ev="Premier $30 $24 / month, Billed $288/year; 10,000 song credits per month; 60 song downloads per month",checked=D3),
         P("premier_a","Premier",24,billing="annual",src=U,credits=10000,credit_unit="song credits",ev="Premier $24 / month, Billed $288/year",checked=D3),
         P("platinum_m","Platinum",120,src=U,credits=15000,credit_unit="song credits",ev="Platinum $120 $100 / month, Billed $1,200/year; 15,000 song credits per month; 20,000 visual credits a month; 120 song downloads per month",checked=D3),
         P("platinum_a","Platinum",100,billing="annual",src=U,credits=15000,credit_unit="song credits",ev="Platinum $100 / month, Billed $1,200/year",checked=D3)],
  calcs=[C("pro_m_dl","Pro (monthly), per song download","song","plan_divided",plan="pro_m",images_included=20,headline=True,
           assumptions="Plan price / 20 song downloads included per month (vendor-stated cap). Generating songs uses credits; the page does not state credits per song, so this is the cost per downloadable song if you use every download."),
         C("pro_a_dl","Pro (annual), per song download","song","plan_divided",plan="pro_a",images_included=20,assumptions="Plan price / 20 song downloads per month."),
         C("premier_m_dl","Premier (monthly), per song download","song","plan_divided",plan="premier_m",images_included=60,assumptions="Plan price / 60 song downloads per month."),
         C("platinum_m_dl","Platinum (monthly), per song download","song","plan_divided",plan="platinum_m",images_included=120,assumptions="Plan price / 120 song downloads per month.")],
  gotchas=[G("Credits included in subscriptions do not carry over from day to day or month to month.",U,checked=D3),
           G("The Free plan has no monthly song downloads and no commercial rights.",U,checked=D3),
           G("Top-up credits require an active subscription to purchase (they do not expire).",U,checked=D3),
           G("Paid plans cap downloads: 20 (Pro), 60 (Premier) or 120 (Platinum) song downloads per month.",U,checked=D3)])

U = "https://www.udio.com/pricing"; UH = "https://help.udio.com/en/articles/10739134-credits-and-credit-limits"; UH2 = "https://help.udio.com/en/articles/12683565-changes-associated-with-the-universal-music-group-umg-partnership"
T(id="udio", name="Udio", category="music", subtype="music", website="https://www.udio.com", status="verified",
  sources=[S(U, "plans", "webfetch", "ok_rendered", "rendered fetch 2026-12-15 shows all three plans with monthly and annual prices (a plain fetch returns only a JavaScript shell)", checked=D5),
           S(UH, "docs", "curl", "ok", snapshot="nc_udio_help", checked=D5)],
  plans=[P("free","Free",0,credits=100,src=U,checked=D5,ev="Free $0/month; 10 credits per day and 100 credits per month (no rollovers); Limit of 3 full length (2:10s) song generations per day"),
         P("standard_m","Standard",10,credits=2400,src=U,checked=D5,ev="Standard $10 $8/month; $96 billed annually; 2400 credits per month (monthly credit limit, no rollovers)",note="Monthly price is the struck-through price in the annual view of the page."),
         P("standard_a","Standard",8,billing="annual",credits=2400,src=U,checked=D5,ev="Standard $10 $8/month; $96 billed annually; 2400 credits per month (monthly credit limit, no rollovers)"),
         P("pro_m","Pro",30,credits=6000,src=U,checked=D5,ev="Pro $30 $24/month; $288 billed annually; 6000 credits per month (monthly credit limit, no rollovers)",note="Monthly price is the struck-through price in the annual view of the page."),
         P("pro_a","Pro",24,billing="annual",credits=6000,src=U,checked=D5,ev="Pro $30 $24/month; $288 billed annually; 6000 credits per month (monthly credit limit, no rollovers)")],
  rates=[R("song130","130-second song","song",credits=2,src=UH,checked=D5,ev="Each set of two 130-second songs costs four credits (two credits for each song)")],
  calcs=[C("song130_standard_m","130-second song (about 2 minutes), Standard (monthly)","song","plan_credits",plan="standard_m",rate="song130",headline=True,
           assumptions="All plan credits spent on 130-second songs at 2 credits per song. Every Create makes two songs, and each counts. Credits are a monthly limit with no rollover; failed or discarded takes still use credits."),
         C("song130_standard_a","130-second song, Standard (annual)","song","plan_credits",plan="standard_a",rate="song130",assumptions="All plan credits spent on 130-second songs at 2 credits per song; annual-billing price."),
         C("song130_pro_m","130-second song, Pro (monthly)","song","plan_credits",plan="pro_m",rate="song130",assumptions="All plan credits spent on 130-second songs at 2 credits per song."),
         C("song130_pro_a","130-second song, Pro (annual)","song","plan_credits",plan="pro_a",rate="song130",assumptions="All plan credits spent on 130-second songs at 2 credits per song; annual-billing price.")],
  gotchas=[G("Credits per song (help center): each set of two 32-second songs costs two credits; each set of two 130-second songs costs four credits.",UH,checked=D5),
           G("Free accounts get 10 daily credits plus a 100-credit monthly limit, and can make only 3 full-length (130-second) songs a day; credits do not roll over.",UH,checked=D5),
           G("Credit top-ups on the pricing page: 100 credits for $3.00 or 1000 credits for $25.00 ('Out of generations?').",U,checked=D5),
           G("Standard and Pro have monthly credit limits that do not roll over; the page marks 2-minute song generations without the 3-per-day limit as not included in free trials.",U,checked=D5),
           G("After the UMG partnership, downloading of audio, video and stems has been disabled (help center).",UH2,checked=D3)],
  notes="Udio's plan prices were read on 2026-12-15. Cost per song is the plan price divided by the credits the help center says each song uses.")

U = "https://stableaudio.com/pricing"
T(id="stable-audio", name="Stable Audio", category="music", subtype="music", website="https://stableaudio.com", status="verified",
  sources=[S(U, "plans", "webfetch", "ok_rendered", "plain fetch returns a JS shell; rendered fetch shows plans", snapshot="nc_stableaudio_rendered", checked=D3)],
  plans=[P("free","Free",0,src=U,credits=50,ev="$0/mo; 50 credits a month; About 12 full-mix generations or 8 multi-track generations a month; Commercial license",checked=D3),
         P("solo","Solo",12,src=U,credits=660,ev="Solo $12/mo; 660 credits/mo; About 165 full-mix generations or 110 multi-track generations a month, any length up to 6 minutes",checked=D3),
         P("session","Session",30,src=U,credits=1800,ev="Session $30/mo; 1,800 credits/mo; About 450 full-mix generations or 300 multi-track generations a month",checked=D3),
         P("producer","Producer",90,src=U,credits=6000,ev="Producer $90/mo; 6,000 credits/mo; About 1,500 full-mix generations or 1,000 multi-track generations a month",checked=D3),
         P("studio","Studio",199,src=U,credits=14000,ev="Studio $199/mo; 14,000 credits/mo; About 3,500 full-mix generations or 2,333 multi-track generations a month",checked=D3)],
  calcs=[C("solo_mix","Solo, per full-mix generation","song","plan_divided",plan="solo",images_included=165,headline=True,approx=True,
           assumptions="Plan price / 'about 165 full-mix generations a month' (vendor's own estimate). Multi-track generations cost more credits."),
         C("session_mix","Session, per full-mix generation","song","plan_divided",plan="session",images_included=450,approx=True,assumptions="Plan price / about 450 full-mix generations."),
         C("studio_mix","Studio, per full-mix generation","song","plan_divided",plan="studio",images_included=3500,approx=True,assumptions="Plan price / about 3,500 full-mix generations.")],
  gotchas=[G("Credits reset to the plan's monthly amount each month.",U,checked=D3),
           G("Companies making over $1M a year are asked to contact Stability about an enterprise license.",U,checked=D3)])

U = "https://elevenlabs.io/pricing/api"
T(id="eleven-music", short="Eleven Music", name="Eleven Music (ElevenLabs API)", category="music", subtype="music", website="https://elevenlabs.io/music", status="verified",
  sources=[S(U, "api", "curl", "ok", snapshot="nc_el_api", checked=D3)],
  rates=[R("music_min","Eleven Music API","minute",money=0.15,src=U,ev="Via ElevenAPI, Eleven Music is $0.15 per minute plus $1.50 per finetune.",checked=D3),
         R("finetune","Music finetune","finetune",money=1.5,src=U,ev="$1.50 per finetune",checked=D3)],
  calcs=[C("api_min","Eleven Music API, per minute of music","music_minute","api_direct",rate="music_min",headline=True,assumptions="List price per minute of generated music; finetunes cost $1.50 each on top.")],
  gotchas=[G("ElevenAPI dollar prices are the same on every plan; self-serve plans deduct credits at a plan-specific rate.",U,checked=D3)],
  affiliate={"allowed": True, "url": None, "note": "placeholder - no program joined yet"})

U = "https://mubert.com/render/pricing"
T(id="mubert", name="Mubert", category="music", subtype="music", website="https://mubert.com", status="verified",
  sources=[S(U, "plans", "curl", "ok", snapshot="nc_mubert", checked=D13)],
  plans=[P("ambassador","Ambassador",0,src=U,ev="Ambassador Non-commercial, Free; 25 tracks/mo; 5 MP3 downloads/mo; Mubert AIR radio unlimited",checked=D12),
         P("creator_m","Creator",14,src=U,ev="Creator $14 / month; 100 tracks/mo; Up to 10 min; 50 downloads/mo",checked=D12),
         P("creator_a","Creator",11.67,billing="annual",list_price=14,src=U,ev="Creator $11.67/mo ($14 monthly list), Billed $140",checked=D13),
         P("pro_m","Pro",39,src=U,ev="Pro $39 / month; 500 tracks/mo; Up to 25 min; unlimited downloads",checked=D12),
         P("pro_a","Pro",32.49,billing="annual",list_price=39,src=U,ev="Pro $32.49/mo ($39 monthly list), Billed $390",checked=D13),
         P("ultra_m","Ultra",89,src=U,ev="Ultra $89 / month; 1,000 tracks/mo; Up to 60 min; unlimited downloads",checked=D12),
         P("ultra_a","Ultra",62.5,billing="annual",list_price=89,src=U,ev="Ultra $62.50/mo ($89 monthly list), Billed $750",checked=D13)],
  calcs=[C("creator_m_tr","Creator (monthly), per generated track","song","plan_divided",plan="creator_m",images_included=100,headline=True,
           assumptions="Plan price / 100 track generations a month. Creator allows 50 downloads a month."),
         C("pro_m_tr","Pro (monthly), per generated track","song","plan_divided",plan="pro_m",images_included=500,assumptions="Plan price / 500 track generations a month (unlimited downloads, monetization rights)."),
         C("ultra_m_tr","Ultra (monthly), per generated track","song","plan_divided",plan="ultra_m",images_included=1000,assumptions="Plan price / 1,000 track generations a month.")],
  gotchas=[
           G("All plans now include unlimited Mubert AIR radio as a free bonus.",U,checked=D12),
           G("Commercial licences exclude selling tracks, publishing on streaming platforms, Content ID registration and stock/library distribution.",U,checked=D3),
           G("Creating a standalone track or a new edited version uses one generation from the monthly allowance.",U,checked=D3)])

# ---------------- SPEECH TO TEXT ----------------
U = "https://platform.openai.com/docs/pricing"
T(id="openai-whisper", short="OpenAI Whisper", name="OpenAI Transcribe API (Whisper)", category="stt", subtype="stt", website="https://platform.openai.com", status="verified",
  sources=[S(U, "api", "curl", "ok", snapshot="nc_openai_docs", checked=D3)],
  rates=[R("gpt_transcribe","gpt-transcribe","minute",money=0.0045,src=U,model="gpt-transcribe",ev="gpt-transcribe | Transcription | $0.0045 / minute",checked=D3),
         R("whisper1","whisper-1 (Whisper, deprecated)","minute",money=0.006,src=U,model="whisper-1",ev="Whisper whisper-1 | Transcription | $0.006 / minute (marked deprecated)",checked=D3),
         R("gpt4o_mini_tr","gpt-4o-mini-transcribe (deprecated)","minute",money=0.003,src=U,model="gpt-4o-mini-transcribe",ev="gpt-4o-mini-transcribe | Transcription | $0.003 / minute (marked deprecated)",checked=D3),
         R("live_tr","gpt-live-transcribe (live)","minute",money=0.017,src=U,model="gpt-live-transcribe",ev="gpt-live-transcribe | Live transcription | $0.017 / minute",checked=D3)],
  calcs=[C("gpt_transcribe_h","gpt-transcribe (file transcription)","audio_hour","api_per_hour",rate="gpt_transcribe",headline=True,assumptions="$0.0045 per minute x 60."),
         C("whisper1_h","whisper-1 (deprecated)","audio_hour","api_per_hour",rate="whisper1",assumptions="$0.006 per minute x 60. OpenAI marks whisper-1 as deprecated."),
         C("gpt4o_mini_h","gpt-4o-mini-transcribe (deprecated)","audio_hour","api_per_hour",rate="gpt4o_mini_tr",assumptions="$0.003 per minute x 60. Marked deprecated on the pricing page."),
         C("live_h","gpt-live-transcribe (live)","audio_hour","api_per_hour",rate="live_tr",assumptions="$0.017 per minute x 60.")],
  gotchas=[G("whisper-1, gpt-4o-transcribe and gpt-4o-mini-transcribe are marked deprecated on the pricing page; gpt-transcribe is the current file-transcription model.",U,checked=D3)])

U = "https://deepgram.com/pricing"
T(id="deepgram", name="Deepgram", category="stt", subtype="stt", website="https://deepgram.com", status="verified",
  sources=[S(U, "api", "curl", "ok", snapshot="nc_deepgram", checked=D3)],
  rates=[R("nova3_pre","Nova-3 Monolingual, pre-recorded","minute",money=0.0043,src=U,model="Nova-3",ev="Speech-to-text (Promo pricing), Pre-recorded tab: Nova-3 Monolingual $0.0043 / min Pay as you go, $0.0036 Growth (read from the page's embedded table data)",checked=D3),
         R("nova3_stream","Nova-3 Monolingual, streaming","minute",money=0.0048,src=U,model="Nova-3",ev="Streaming: Nova-3 Monolingual $0.0048 was $0.0077 / min (Pay as you go)",checked=D3),
         R("nova3_multi_pre","Nova-3 Multilingual, pre-recorded","minute",money=0.0052,src=U,model="Nova-3 Multilingual",ev="Pre-recorded tab: Nova-3 Multilingual $0.0052 / min Pay as you go",checked=D3),
         R("whisper_pre","Whisper Large (hosted), pre-recorded","minute",money=0.0048,src=U,model="Whisper Large",ev="Pre-recorded tab: Whisper Large $0.0048 / min",checked=D3),
         R("flux_en","Flux STT English, streaming","minute",money=0.0065,src=U,model="Flux STT",ev="Flux STT English $0.0065 was $0.0077 / min",checked=D3)],
  calcs=[C("nova3_pre_h","Nova-3, pre-recorded (promo rate)","audio_hour","api_per_hour",rate="nova3_pre",headline=True,promo=True,assumptions="$0.0043 per minute x 60, Pay as you go. The page labels the speech-to-text table 'Promo pricing'; its data gives the promo end as 2027-02-13."),
         C("nova3_stream_h","Nova-3, streaming (promo rate)","audio_hour","api_per_hour",rate="nova3_stream",promo=True,assumptions="$0.0048 per minute x 60; shown as 'was $0.0077 / min'."),
         C("whisper_pre_h","Whisper Large on Deepgram, pre-recorded","audio_hour","api_per_hour",rate="whisper_pre",promo=True,assumptions="$0.0048 per minute x 60."),
         C("flux_en_h","Flux STT English, streaming (promo rate)","audio_hour","api_per_hour",rate="flux_en",promo=True,assumptions="$0.0065 per minute x 60; shown as 'was $0.0077 / min'.")],
  gotchas=[G("Speech-to-text rates are labeled 'Promo pricing' (page data: promo ends 2027-02-13); streaming Nova-3 shows 'was $0.0077 / min'.",U,checked=D3),
           G("Pay as you go starts with a $200 free credit that does not expire; no credit card required.",U,checked=D3),
           G("Add-ons cost extra per minute: speaker diarization $0.0020, redaction $0.0020, keyterm prompting $0.0013 (Pay as you go, streaming).",U,checked=D3),
           G("Billed per second, with no block-based rounding for normal audio requests.",U,checked=D3)])

U = "https://www.assemblyai.com/pricing"
T(id="assemblyai", name="AssemblyAI", category="stt", subtype="stt", website="https://www.assemblyai.com", status="verified",
  sources=[S(U, "api", "curl", "ok", snapshot="nc_assemblyai", checked=D3)],
  rates=[R("stt37","AssemblyAI-STT-3.7, pre-recorded","hour",money=0.21,src=U,model="AssemblyAI-STT-3.7",ev="Pre-recorded Speech-to-Text API: AssemblyAI-STT-3.7 New ... $0.21 /hr (Pay as you go)",checked=D3),
         R("universal2","Universal-2, pre-recorded","hour",money=0.15,src=U,model="Universal-2",ev="Universal-2 ... Supports 99 languages ... $0.15 /hr",checked=D3),
         R("diar","Speaker diarization add-on","hour",money=0.02,src=U,ev="Speaker Diarization ... $0.02 /hr",checked=D3)],
  calcs=[C("u2_h","Universal-2, pre-recorded","audio_hour","api_per_hour",rate="universal2",headline=True,assumptions="List price per hour of audio, Pay as you go."),
         C("stt37_h","AssemblyAI-STT-3.7, pre-recorded","audio_hour","api_per_hour",rate="stt37",assumptions="List price per hour of audio, Pay as you go.")],
  gotchas=[G("Add-ons are billed per hour on top: speaker diarization $0.02/hr, keyterms prompting $0.05/hr on STT-3.7, medical mode $0.15/hr.",U,checked=D3)])

U = "https://cloud.google.com/speech-to-text/pricing"
T(id="google-stt", short="Google Speech-to-Text", name="Google Cloud Speech-to-Text", category="stt", subtype="stt", website="https://cloud.google.com/speech-to-text", status="verified",
  sources=[S(U, "api", "curl", "ok", snapshot="nc_gstt", checked=D3)],
  rates=[R("v2_std","Speech-to-Text V2, standard recognition (first 500,000 min/month)","minute",money=0.016,src=U,ev="Speech-to-Text V2 API ... Recognition Standard 0 minute to 500,000 minute $0.016 / 1 minute, per 1 month / account",checked=D3),
         R("v2_batch","Speech-to-Text V2, dynamic batch","minute",money=0.003,src=U,ev="Dynamic Batch Recognition Standard $0.003 / 1 minute",checked=D3)],
  calcs=[C("v2_std_h","V2 standard recognition","audio_hour","api_per_hour",rate="v2_std",headline=True,assumptions="$0.016 per minute x 60 (tier for the first 500,000 minutes a month)."),
         C("v2_batch_h","V2 dynamic batch (lower urgency)","audio_hour","api_per_hour",rate="v2_batch",assumptions="$0.003 per minute x 60. Dynamic batch processes audio at a lower level of urgency.")],
  gotchas=[G("Volume tiers: $0.016/min up to 500,000 minutes a month, then $0.01, $0.008 and $0.004 per minute at higher volumes (V2 standard).",U,checked=D3),
           G("Dynamic batch is cheaper but processes audio at a lower level of urgency.",U,checked=D3)])

U = "https://elevenlabs.io/pricing/api"
T(id="elevenlabs-scribe", short="ElevenLabs Scribe", name="ElevenLabs Scribe (Speech to Text API)", category="stt", subtype="stt", website="https://elevenlabs.io/speech-to-text", status="verified",
  sources=[S(U, "api", "curl", "ok", snapshot="nc_el_api", checked=D3)],
  rates=[R("scribe_batch","Scribe v3 / v2 batch","hour",money=0.20,src=U,model="Scribe v3",ev="Batch transcription with Scribe v3, Scribe v2 or Scribe v2 Medical costs $0.20 per hour.",checked=D3),
         R("scribe_rt","Scribe v3 Live / v2 Realtime","hour",money=0.22,src=U,model="Scribe v3 Live",ev="Realtime with Scribe v3 Live or Scribe v2 Realtime costs $0.22 per hour.",checked=D3)],
  calcs=[C("batch_h","Scribe v3 batch","audio_hour","api_per_hour",rate="scribe_batch",headline=True,assumptions="List price per hour; billing is per second with no minimum."),
         C("rt_h","Scribe v3 Live (realtime)","audio_hour","api_per_hour",rate="scribe_rt",assumptions="List price per hour.")],
  gotchas=[G("Add-ons: keyterm prompting $0.050 per hour, transcript editing $0.066 per hour.",U,checked=D3),
           G("Billing is per second with no minimum.",U,checked=D3)])

U = "https://www.rev.ai/pricing"
T(id="rev-ai", name="Rev AI", category="stt", subtype="stt", website="https://www.rev.ai", status="verified",
  sources=[S(U, "api", "curl", "ok", snapshot="nc_revai", checked=D3)],
  rates=[R("reverb","Reverb Transcription (English)","hour",money=0.20,src=U,model="Reverb",ev="Reverb Transcription $0.20 per hour; Languages: English; Rounded up to the nearest second, 15 second minimum",checked=D3),
         R("reverb_foreign","Reverb Foreign Language","hour",money=0.30,src=U,model="Reverb",ev="Reverb Foreign Language Transcription $0.30 per hour",checked=D3),
         R("whisper_l","Whisper Large Transcription","minute",money=0.005,src=U,model="Whisper Large",ev="Whisper Large Transcription $0.005 per minute",checked=D3),
         R("human","Human Transcription","minute",money=1.99,src=U,ev="Human Transcription $1.99 per minute",checked=D3)],
  calcs=[C("reverb_h","Reverb (English)","audio_hour","api_per_hour",rate="reverb",headline=True,assumptions="List price per hour; 15-second minimum per file."),
         C("reverb_f_h","Reverb (foreign languages)","audio_hour","api_per_hour",rate="reverb_foreign",assumptions="List price per hour."),
         C("whisper_h","Whisper Large on Rev AI","audio_hour","api_per_hour",rate="whisper_l",assumptions="$0.005 per minute x 60."),
         C("human_h","Human transcription","audio_hour","api_per_hour",rate="human",assumptions="$1.99 per minute x 60.")],
  gotchas=[G("Every file is rounded up to the nearest second with a 15-second minimum.",U,checked=D3),
           G("Free credits equal to 5 hours of Reverb ASR on Pay As You Go.",U,checked=D3)])

U = "https://otter.ai/pricing"
T(id="otter", name="Otter.ai", category="stt", subtype="stt_app", website="https://otter.ai", status="verified",
  sources=[S(U, "plans", "curl", "ok", snapshot="nc_otter", checked=D3)],
  plans=[P("basic","Basic",0,src=U,ev="Basic: 300 monthly transcription minutes; 30 minutes per meeting; 3 lifetime audio/video file imports",checked=D3),
         P("pro_m","Pro",16.99,src=U,promo_price=8.49,promo_note="offer marked with * on the page (terms not shown in page text)",
           ev="Pro $16.99 /user/month; $16.99 $8.49* /user/month save 50%; 1200 in-app recording minutes; 1,200 minutes per user transcription monthly limit (no rollover)",checked=D3),
         P("pro_a","Pro",8.33,billing="annual",src=U,promo_price=4.17,promo_note="offer marked with * on the page",ev="Pro $8.33 /user/month (annual) save 51%; $8.33 $4.17* /user/month",checked=D3),
         P("business_m","Business",30,src=U,promo_price=24,promo_note="20% off for 3 months",ev="Business $30 $24 /user/month, 20% off for 3 months; Unlimited meetings + in-app recordings",checked=D3),
         P("business_a","Business",19.99,billing="annual",src=U,ev="Business $19.99 /user/month (annual) save 33%",checked=D3)],
  calcs=[C("pro_m_h","Pro (monthly), per transcription hour","audio_hour","plan_divided",plan="pro_m",images_included=20,headline=True,
           assumptions="List price $16.99 / 20 hours (1,200 transcription minutes per user per month, no rollover). Assumes you use the whole allowance; the 50% offer is not used."),
         C("pro_a_h","Pro (annual), per transcription hour","audio_hour","plan_divided",plan="pro_a",images_included=20,assumptions="$8.33 / 20 hours (1,200 minutes).")],
  gotchas=[G("Transcription minutes are a monthly limit with no rollover: 300 (Basic), 1,200 (Pro).",U,checked=D3),
           G("Pro meetings are limited to 90 minutes each; Basic to 30 minutes.",U,checked=D3),
           G("Prices are per user; Pro monthly shows a 50% offer marked with an asterisk.",U,checked=D3)])

# ---------------- NEW AVATAR VIDEO TOOLS (category video, subtype avatar) ----------------
U = "https://elai.io/pricing"
T(id="elai", name="Elai.io", category="video", subtype="avatar", website="https://elai.io", status="verified",
  sources=[S(U, "plans", "curl", "ok", snapshot="nc_elai", checked=D3)],
  plans=[P("free","Free",0,src=U,ev="$0 No commitment; 1 User; 1 Minute",checked=D3),
         P("creator_m","Creator",29,src=U,ev="Creator $29 /Month (monthly) $1.93/minute; 15 minutes per month",checked=D3),
         P("creator_a","Creator",23,billing="annual",src=U,ev="$23 /Month, $276 Billed annually, $1.53/minute",checked=D3),
         P("team_m","Team",125,src=U,ev="Team $125 /Month $2.50/minute; 50 minutes per month",checked=D3),
         P("team_a","Team",100,billing="annual",src=U,ev="$100 /Month, $1200 Billed annually, $2.00/minute",checked=D3)],
  calcs=[C("creator_m","Creator (monthly)","video_minute","vendor_stated_minutes",plan="creator_m",minutes_included=15,headline=True,assumptions="$29 / 15 minutes of video a month (vendor also states $1.93/minute)."),
         C("creator_a","Creator (annual)","video_minute","vendor_stated_minutes",plan="creator_a",minutes_included=15,assumptions="$23 / 15 minutes."),
         C("team_m","Team (monthly)","video_minute","vendor_stated_minutes",plan="team_m",minutes_included=50,assumptions="$125 / 50 minutes.")],
  gotchas=[G("Re-rendering the same video uses minutes again; deleting a project does not restore them.",U,checked=D3),
           G("Extra minutes cost $2 each and can only be topped up on a paid subscription.",U,checked=D3)])

U = "https://www.aistudios.com/pricing"
T(id="ai-studios", short="AI Studios", name="AI Studios (DeepBrain AI)", category="video", subtype="avatar", website="https://www.aistudios.com", status="verified",
  sources=[S(U, "plans", "curl", "ok", snapshot="nc_deepbrain", checked=D3)],
  plans=[P("free","Free",0,src=U,ev="$0 /mo; 12 one-time credits",checked=D3),
         P("personal_m","Personal",29,src=U,credits=700,ev="Personal $24 /mo, $288 billed annually (or $29 monthly); 700 credits per month",checked=D3),
         P("personal_a","Personal",24,billing="annual",src=U,credits=700,ev="$24 /mo, $288 billed annually",checked=D3),
         P("team_m","Team (per seat)",69,src=U,credits=1000,ev="$55 /seat/mo, $660/seat billed annually (or $69 monthly); 1,000 shared credits per seat per month",checked=D3),
         P("team_a","Team (per seat)",55,billing="annual",src=U,credits=1000,ev="$55 /seat/mo, $660/seat billed annually",checked=D3)],
  rates=[R("avatar_min","Avatar video export","minute",credits=9,src=U,ev="Credits are used by content length: avatar video 9 credits per minute, AI dubbing 3 credits per minute",checked=D3),
         R("live_std_min","Interactive Avatar usage (Standard plan, base model)","minute",credits=0.4,src=U,ev="Interactive Avatar Standard $99 /mo, $79/mo billed annually; 100 Credits (≈ 250 min); Usage billed at 0.4 credits/min (base model; varies by model). Was 1 credit per 5 minutes on 2026-12-11.",checked=D16)],
  calcs=[C("personal_m","Personal (monthly)","video_minute","plan_credits",plan="personal_m",rate="avatar_min",headline=True,assumptions="All 700 credits spent on avatar video at 9 credits per minute (about 77 minutes)."),
         C("personal_a","Personal (annual)","video_minute","plan_credits",plan="personal_a",rate="avatar_min",assumptions="700 credits at 9 credits per minute."),
         C("team_m","Team seat (monthly)","video_minute","plan_credits",plan="team_m",rate="avatar_min",assumptions="1,000 credits per seat at 9 credits per minute.")],
  gotchas=[G("One credit balance covers video export, dubbing and voice/image/video generation, so other features reduce avatar minutes.",U,checked=D3),
           G("Team plans start at 2 seats; refunds only within 14 days if the service has not been used.",U,checked=D3),
           G("Interactive (live) avatars are a separate product: Standard $99/mo ($79/mo annual) with 100 credits (about 250 minutes), billed at 0.4 credits per minute on the base model (other models vary); this was 1 credit per 5 minutes until late December 2026. The free Interactive Avatar plan gives 4 credits.",U,checked=D16)])

U = "https://www.tavus.io/pricing"
T(id="tavus", name="Tavus", category="video", subtype="avatar", website="https://www.tavus.io", status="verified",
  sources=[S(U, "plans", "curl", "ok", snapshot="nc_tavus", checked=D3)],
  plans=[P("dev_free","Developer Basic",0,src=U,ev="Basic Free; 25 minutes of AI conversational video; 5 minutes of AI Video Generation",checked=D3),
         P("starter","Developer Starter",59,src=U,ev="Starter $59/mo Monthly access fee + pay as you go; 100 minutes of AI conversational video; 10 mins of AI Video Generation",checked=D3),
         P("growth","Developer Growth",397,src=U,ev="Growth $397/mo Monthly access fee + pay as you go; 1250 minutes of AI conversational video; 100 mins of AI Video Generation",checked=D3)],
  rates=[R("vg_over_starter","Video generation overage (Starter)","minute",money=1.0,src=U,ev="Pay-as-you-go video generation overage: Pay per additional minute of generated video, rounded to the nearest 6-second increment: $1 per minute (Starter), $0.90/min (Growth)",checked=D3),
         R("vg_over_growth","Video generation overage (Growth)","minute",money=0.90,src=U,ev="$0.90/min (Growth)",checked=D3),
         R("cvi_over","Conversational video overage (Starter)","minute",money=0.37,src=U,ev="Pay-as-you-go CVI overage $0.37/min (Starter), $0.32/min (Growth)",checked=D3)],
  calcs=[C("vg_starter","Video generation, pay-as-you-go minutes (Starter)","video_minute","api_direct",rate="vg_over_starter",headline=True,assumptions="Overage rate per generated minute on top of the $59/month Starter fee."),
         C("vg_growth","Video generation, pay-as-you-go minutes (Growth)","video_minute","api_direct",rate="vg_over_growth",assumptions="Overage rate on top of the $397/month Growth fee."),
         C("starter_incl","Starter, included minutes only","video_minute","vendor_stated_minutes",plan="starter",minutes_included=10,assumptions="$59 / 10 included video-generation minutes (ignores the conversational minutes).")],
  gotchas=[G("Video generation overage is rounded to the nearest 6-second increment.",U,checked=D3),
           G("Each conversation incurs a 30-second minimum charge.",U,checked=D3),
           G("Conversation recordings cost $0.03 per minute.",U,checked=D3)])

# ---------------- AI CODING ASSISTANTS ----------------
U = "https://github.com/features/copilot/plans"
T(id="github-copilot", name="GitHub Copilot", category="coding", subtype="coding", website="https://github.com/features/copilot", status="verified",
  sources=[S(U, "plans", "curl", "ok", snapshot="nc_copilot", checked=D3)],
  plans=[P("free","Free",0,src=U,ev="Free $0 USD; 2,000 completions per month; Access to Haiku 4.5, GPT-5 mini, and more",checked=D3),
         P("pro","Pro",10,src=U,ev="Pro $10 USD per user / month; Unlimited code completion; $15 monthly total credits for Pro",checked=D3),
         P("pro_plus","Pro+",39,src=U,ev="Pro+ $39 USD per user / month; Access to premium models, including Opus; $70 monthly total credits for Pro+",checked=D3),
         P("max","Max",100,src=U,ev="Max $100 USD per user / month; $200 monthly total credits for Max",checked=D3)],
  calcs=[C("pro","Pro","seat_month","plan_price",plan="pro",headline=True,assumptions="List price per user per month."),
         C("pro_plus","Pro+","seat_month","plan_price",plan="pro_plus",assumptions="List price per user per month."),
         C("max","Max","seat_month","plan_price",plan="max",assumptions="List price per user per month.")],
  gotchas=[G("Agent mode, code review, Copilot in the cloud and Copilot CLI consume GitHub AI Credits (1 AI credit = $0.01).",U,checked=D3),
           G("Monthly total credits: $15 (Pro), $70 (Pro+), $200 (Max), including a 'flex allotment' that 'may change over time'.",U,checked=D3),
           G("After the allowance, paid usage continues against a dollar budget you set ($10 covers 1,000 credits).",U,checked=D3)],
  notes="Business and Enterprise seat prices sit on a separate tab that our fetch did not return, so they are not listed.")

U = "https://grok.com/pricing"; UA = "https://docs.grok.com/build/agents-window/models-and-pricing"
T(id="cursor", short="Cursor", name="Cursor (Grok Build)", category="coding", subtype="coding", website="https://cursor.com", status="verified",
  sources=[S(U, "plans", "curl", "ok", "cursor.com/pricing redirects (HTTP 308) to grok.com/pricing", snapshot="nc_cursor", checked=D3),
           S(UA, "docs", "curl", "ok", "cursor.com/docs/account/pricing redirects here", snapshot="nc_grokbuild_docs_rendered", checked=D3)],
  plans=[P("free","Free",0,src=U,ev="Free $0 /month; Limited Chat requests; Limited Grok Build agent requests",checked=D3),
         P("plus","Plus",8,src=U,ev="Plus $8 /month; Shared AI usage pool; Grok Chat, Grok Build, Grok API access",checked=D3),
         P("premium","Premium",30,src=U,ev="Premium $30 /month; 4x more usage compared to Plus; Cloud agents & automations; Third-party models in Grok Build are billed separately",checked=D3),
         P("super","Super",100,src=U,ev="Super $100 /month; 15x more usage compared to Plus",checked=D3),
         P("ultra","Ultra",200,src=U,ev="Ultra $200 /month; 50x more usage compared to Plus",checked=D3)],
  calcs=[C("plus","Plus (Grok Build's own models only)","seat_month","plan_price",plan="plus",headline=True,assumptions="List price per month; Plus has no third-party models, Cloud Agents or your own API keys."),
         C("premium","Premium","seat_month","plan_price",plan="premium",assumptions="List price per month; third-party models billed at API list price from prepaid credit."),
         C("super","Super","seat_month","plan_price",plan="super",assumptions="List price per month.")],
  gotchas=[G("Cursor's pricing page now redirects to grok.com/pricing: the editor is sold as Grok Build inside one subscription for Grok, Grok Build and X.",UA,checked=D3),
           G("Pro, Pro+, Ultra, Start and Teams Standard/Premium seats are legacy plans that keep working as they are.",UA,checked=D3),
           G("Usage is a weekly pool shared across Grok and Grok Build; third-party models (Claude, Gemini) are not in the pool and cost API list price on Premium and above.",UA,checked=D3),
           G("Prices exclude taxes such as VAT.",U,checked=D3)],
  notes="Teams seat prices are on a tab our fetch did not return, so they are not listed.")

U = "https://claude.com/pricing"
T(id="claude-code", short="Claude Code", name="Claude Code (Claude plans)", category="coding", subtype="coding", website="https://claude.com/product/claude-code", status="verified",
  sources=[S(U, "plans", "curl", "ok", snapshot="nc_claude", checked=D3)],
  plans=[P("pro_m","Pro",20,src=U,ev="Pro $17 Per month with annual subscription discount ($200 billed up front). $20 if billed monthly. Includes Claude Code",checked=D3),
         P("pro_a","Pro",17,billing="annual",src=U,ev="$17 Per month with annual subscription discount ($200 billed up front)",checked=D3),
         P("max","Max",100,src=U,ev="Max $100 Per month; 5x Pro usage every 5 hours and every week; $100 a month in API credits",checked=D3),
         P("ultra","Ultra",200,src=U,ev="Ultra $200 Per month; No 5-hour limit; 10x Pro usage every week; $200 a month in API credits",checked=D3),
         P("team_std_m","Team Standard seat",25,src=U,ev="Team Standard seat $20 Per seat / month if billed annually. $25 if billed monthly. Claude Code and Claude Duet",checked=D3),
         P("team_std_a","Team Standard seat",20,billing="annual",src=U,ev="$20 Per seat / month if billed annually",checked=D3),
         P("team_prem_m","Team Premium seat",125,src=U,ev="Premium seat $100 Per seat / month if billed annually. $125 if billed monthly.",checked=D3)],
  calcs=[C("pro_m","Pro (monthly)","seat_month","plan_price",plan="pro_m",headline=True,assumptions="Cheapest plan that lists Claude Code; usage limits apply every 5 hours and every week."),
         C("max","Max","seat_month","plan_price",plan="max",assumptions="5x Pro usage."),
         C("team_std_m","Team Standard seat (monthly)","seat_month","plan_price",plan="team_std_m",assumptions="Per seat; Team is for 2 to 150 people.")],
  gotchas=[G("Claude Code is listed from the Pro plan up; the $0 Free plan does not list it.",U,checked=D3),
           G("Usage limits apply every 5 hours and every week; how fast you reach them depends on the model and the size of the task.",U,checked=D3),
           G("Enterprise: US$20/seat/month billed annually, 20-seat minimum, plus usage at API rates.",U,checked=D3)])

U = "https://devin.ai/pricing"
T(id="windsurf", short="Windsurf", name="Windsurf (Devin)", category="coding", subtype="coding", website="https://windsurf.com", status="verified",
  sources=[S(U, "plans", "curl", "ok", "windsurf.com/pricing redirects (HTTP 308) to devin.ai/pricing", snapshot="nc_windsurf", checked=D3)],
  plans=[P("free","Free",0,src=U,ev="Free $0; Light quota to code with agents; Unlimited Tab completions",checked=D3),
         P("pro","Pro",20,src=U,ev="Pro $20 per month; Full model availability and cloud agents; Purchase extra usage at API pricing",checked=D3),
         P("max","Max",200,src=U,ev="Max $200 per month; Significantly higher quotas",checked=D3),
         P("teams","Teams (flat, whole team)",80,src=U,ev="Teams $80 per month; Shared on-demand credits for up to 100 members; Teams is self-serve at a flat $80/month",checked=D3)],
  calcs=[C("pro","Pro","seat_month","plan_price",plan="pro",headline=True,assumptions="List price per month for one user."),
         C("max","Max","seat_month","plan_price",plan="max",assumptions="List price per month.")],
  gotchas=[G("windsurf.com/pricing now redirects to devin.ai/pricing.",U,checked=D3),
           G("Teams is a flat $80/month with no per-member allowance: all usage draws from the team's shared on-demand credits.",U,checked=D3),
           G("Pro and Max allowances refresh daily and weekly (Pro) or weekly (Max); cost per message depends on model and task size.",U,checked=D3)])

U = "https://replit.com/pricing"
T(id="replit", name="Replit", category="coding", subtype="coding", website="https://replit.com", status="verified",
  sources=[S(U, "plans", "curl", "ok", snapshot="nc_replit", checked=D3)],
  plans=[P("core_m","Core",20,src=U,ev="Core $20 $18 / month, billed annually; $20 towards more powerful models",checked=D3),
         P("core_a","Core",18,billing="annual",src=U,ev="$18 / month, billed annually",checked=D3),
         P("pro_m","Pro",100,src=U,ev="Pro $100 $90 / month, billed annually; $100 towards most powerful models; Up to 15 collaborators",checked=D3),
         P("pro_a","Pro",90,billing="annual",src=U,ev="$90 / month, billed annually",checked=D3)],
  calcs=[C("core_m","Core (monthly)","seat_month","plan_price",plan="core_m",headline=True,assumptions="List price per month; includes $20 of usage towards more powerful models."),
         C("pro_m","Pro (monthly)","seat_month","plan_price",plan="pro_m",assumptions="List price per month; includes $100 of usage.")],
  gotchas=[G("Core includes up to 30 hours of chat and up to 60 projects on Free Mode; stronger models draw on the included dollar credit.",U,checked=D3)])

U = "https://bolt.new/pricing"
T(id="bolt", name="Bolt.new", category="coding", subtype="coding", website="https://bolt.new", status="verified",
  sources=[S(U, "plans", "curl", "ok", snapshot="nc_bolt", checked=D3)],
  plans=[P("free","Free",0,credits=1000000,credit_unit="tokens",src=U,ev="Free $0 /month; 300K tokens daily limit; 1M tokens per month",checked=D3),
         P("pro","Pro",25,credits=10000000,credit_unit="tokens",src=U,ev="Pro $25 /month Billed monthly; Start at 10M tokens per month; Unused tokens roll over to next month",checked=D3),
         P("teams","Teams (per seat)",30,src=U,ev="$30 /month Per paid seat, billed monthly",checked=D3)],
  calcs=[C("pro","Pro","seat_month","plan_price",plan="pro",headline=True,assumptions="List price per month, 10M tokens."),
         C("teams","Teams seat","seat_month","plan_price",plan="teams",assumptions="Per paid seat per month.")],
  gotchas=[G("On paid plans unused tokens stay in your balance for up to two months while the subscription is active; Free tokens do not roll over.",U,checked=D3),
           G("Team tokens are not shared between members; each paid seat gets its own monthly allowance.",U,checked=D3)])

# ---------------- 3D GENERATION ----------------
U = "https://www.tripo3d.ai/pricing"; UA = "https://developers.tripo3d.ai/en/pricing"
T(id="tripo", name="Tripo AI", category="3d", subtype="3d", website="https://www.tripo3d.ai", status="partial",
  sources=[S(U, "plans", "curl", "ok", snapshot="nc_tripo", checked=D3), S(UA, "api", "curl", "ok", snapshot="nc_tripo_apip", checked=D3)],
  plans=[P("free","Free",0,credits=200,src=U,ev="Free $0.00 / Month; 200 Monthly Credits ≈ 13 Models; Public Models · Non-Commercial Use",checked=D3),
         P("pro","Pro",20,billing="unclear",credits=3000,src=U,ev="Pro $20.00 / Month, billed annually as: $240.00 / year; 3000 Monthly Credits ≈ 200 Models ($0.16 Per Model); compare table: $20.00 / monthly",checked=D3),
         P("max","Max",90,billing="unclear",credits=25000,src=U,ev="Max $90.00 / Month, billed annually as: $1080.00 / year; 25000 Monthly Credits ≈ 1660 Models ($0.09 Per Model)",checked=D3)],
  rates=[R("t3d_h31","Text to 3D, H3.1, no texture","model",money=0.10,src=UA,model="H3.1",ev="Text to 3D H3.1 $0.10 (No Texture) $0.20 (Standard Texture)",checked=D3),
         R("t3d_h31_tex","Text to 3D, H3.1, standard texture","model",money=0.20,src=UA,model="H3.1",ev="Text to 3D H3.1 Standard Texture $0.20",checked=D3),
         R("i3d_h31_tex","Image to 3D, H3.1, standard texture","model",money=0.30,src=UA,model="H3.1",ev="Image to 3D H3.1 $0.20 (No Texture) $0.30 (Standard Texture)",checked=D3),
         R("i3d_h35_tex","Image to 3D, H3.5 (preview pricing), standard texture","model",money=0.40,src=UA,model="H3.5",ev="Image to 3D H3.5 $0.30 (No Texture) $0.40 (Standard Texture); H3.5 uses preview pricing",checked=D3)],
  calcs=[C("api_t3d_tex","API: Text to 3D, H3.1, textured","model_3d","api_direct",rate="t3d_h31_tex",headline=True,assumptions="Pay-as-you-go API price per generated model with standard texture; add-ons (HD texture, quad mesh, parts) cost extra."),
         C("api_t3d","API: Text to 3D, H3.1, no texture","model_3d","api_direct",rate="t3d_h31",assumptions="Untextured mesh."),
         C("api_i3d_tex","API: Image to 3D, H3.1, textured","model_3d","api_direct",rate="i3d_h31_tex",assumptions="Standard texture."),
         C("api_i3d_h35","API: Image to 3D, H3.5, textured (preview pricing)","model_3d","api_direct",rate="i3d_h35_tex",assumptions="H3.5 is on preview pricing.")],
  gotchas=[G("The 'Christmas Creator Sale' (up to 60% off, ended Dec 26, 06:00 UTC) is over: on 2026-12-27 the page shows Pro at $20.00 and Max at $90.00 a month (unchanged), the Team plan at $55.00 per seat a month billed annually ($1,980/year; it was $49.50 during the sale) or $110.00 per seat monthly, and a 'New User 50% Off First Month' coupon.",U,checked=D14),
           G("API add-ons stack on the base price: HD texture +$0.10, 8K texture +$0.20, HD geometry +$0.20, quad mesh +$0.05.",UA,checked=D3),
           G("Free plan models are public and non-commercial.",U,checked=D3)])

U = "https://hyper3d.ai/pricing"
T(id="rodin", name="Hyper3D Rodin", category="3d", subtype="3d", website="https://hyper3d.ai", status="verified",
  sources=[S(U, "plans", "curl", "ok", snapshot="nc_rodin", checked=D3)],
  plans=[P("free","Free",0,src=U,ev="Free $0 / mo; Free previews for some models; Direct credits cost $1.5 per credit",checked=D3),
         P("creator_m","Creator",30,src=U,ev="Creator $30 $24 / mo; Billed monthly - $30 / month. Billed yearly - $288 today. Estimated output About 60 models",checked=D3),
         P("creator_a","Creator",24,billing="annual",src=U,ev="Billed yearly - $288 today ($24 / mo)",checked=D3),
         P("business_m","Business",120,src=U,ev="Business $120 $96 / mo; Billed monthly - $120 / month. Billed yearly - $1,152 today. Estimated output About 416 models; Full API access",checked=D3),
         P("business_a","Business",96,billing="annual",src=U,ev="Billed yearly - $1,152 today ($96 / mo)",checked=D3)],
  calcs=[C("creator_m","Creator (monthly)","model_3d","plan_divided",plan="creator_m",images_included=60,headline=True,approx=True,assumptions="$30 / 'about 60 models' a month (vendor's own estimate at the entry tier)."),
         C("creator_a","Creator (annual)","model_3d","plan_divided",plan="creator_a",images_included=60,approx=True,assumptions="$24 / about 60 models."),
         C("business_m","Business (monthly)","model_3d","plan_divided",plan="business_m",images_included=416,approx=True,assumptions="$120 / about 416 models.")],
  gotchas=[G("Generation is pay by result: you can preview results before confirming credit spend.",U,checked=D3),
           G("Direct (non-subscription) credits cost $1.5 per credit; subscription credits renew each billing cycle.",U,checked=D3),
           G("Creator and Business have higher tiers (the page lists $30 to $240 and $120 to $1,200 a month); figures here use the entry tier.",U,checked=D3)])

U = "https://www.meshy.ai/pricing"; UA = "https://docs.meshy.ai/en/api/pricing"
T(id="meshy", name="Meshy", category="3d", subtype="3d", website="https://www.meshy.ai", status="verified",
  sources=[S(U, "plans", "webfetch", "ok_rendered", "plain fetch returns HTTP 403; the rendered page 2026-12-15 shows plan names with prices, credits and the compare table", checked=D5),
           S(UA, "api", "curl", "ok", snapshot="nc_meshy_api", checked=D5)],
  plans=[P("free","Free",0,credits=100,src=U,checked=D5,ev="Free $0 / month; 100 monthly credits up to 10 assets; 1 concurrent task; CC BY 4.0 license"),
         P("pro_m","Pro",20,credits=1000,src=U,checked=D5,ev="Pro $ 20 per month billed yearly $ 20 billed monthly; 1,000 monthly credits up to 100 assets",
           note="Yearly billing is $240 a year at list price. A Christmas Sale showed 40% off the first year on yearly billing ($12 a month, $144 today); the page shows a countdown but no end date."),
         P("premium_m","Premium",40,credits=3000,src=U,checked=D5,ev="Premium $ 40 per month billed yearly $ 40 billed monthly; 3,000 monthly credits up to 300 assets",
           note="Yearly billing is $480 a year at list price. A Christmas Sale showed 50% off the first year on yearly billing ($20 a month, $240 today); the page shows a countdown but no end date."),
         P("ultra_m","Ultra",100,credits=8000,src=U,checked=D5,ev="Ultra $ 100 per month billed yearly $ 100 billed monthly; 8,000 monthly credits up to 800 assets",
           note="Yearly billing is $1,200 a year at list price. A Christmas Sale showed 20% off the first year on yearly billing ($80 a month, $960 today); the page shows a countdown but no end date."),
         P("studio_m","Studio",70,credits=5500,src=U,checked=D5,ev="Studio $ 70 per month billed yearly $ 70 billed monthly; 5,500 shared monthly credits up to 550 assets; Seats $ 10/mo per seat",
           note="Team plan with shared credits; extra seats cost $10 a month each. Yearly billing is $840 a year at list price; the Christmas Sale showed 20% off the first year ($672).")],
  rates=[R("gen_2k_latest","Text to 3D or Image to 3D, latest Meshy models, mesh with 2K textures","model",credits=30,src=UA,checked=D5,model="meshy-7.5 / meshy-7.1 / meshy-6",ev="Text to 3D | Mesh with 2K textures | 30 (meshy-7.5 latest or meshy-7.1) | 30 (meshy-6); Image to 3D | Mesh with 2K textures | 30 | 30. Prices are in credits per request."),
         R("gen_mesh_latest","Text to 3D or Image to 3D, latest Meshy models, mesh only","model",credits=20,src=UA,checked=D5,model="meshy-7.5 / meshy-7.1 / meshy-6",ev="Text to 3D | Mesh only | 20 (meshy-7.5 latest or meshy-7.1) | 20 (meshy-6); Image to 3D | Mesh only | 20 | 20. Prices are in credits per request."),
         R("gen_2k_lite","Text to 3D or Image to 3D, meshy-6-lite, mesh with 2K textures","model",credits=15,src=UA,checked=D5,model="meshy-6-lite",ev="Text to 3D | Mesh with 2K textures | meshy-6-lite 15; Image to 3D | Mesh with 2K textures | meshy-6-lite 15. Prices are in credits per request.")],
  calcs=[C("gen_2k_latest_pro_m","3D model with 2K textures (latest models), Pro","model_3d","plan_credits",plan="pro_m",rate="gen_2k_latest",headline=True,
           assumptions="All plan credits spent on Text/Image to 3D requests at 30 credits each (mesh with 2K textures, latest models), the credit price in Meshy's API pricing docs. The plan's monthly credits pay for API requests (API needs Pro or higher). Plan credits only; credit packs are not used."),
         C("gen_2k_latest_premium_m","3D model with 2K textures (latest models), Premium","model_3d","plan_credits",plan="premium_m",rate="gen_2k_latest",assumptions="30 credits per Text/Image to 3D request with 2K textures; plan credits only."),
         C("gen_2k_latest_ultra_m","3D model with 2K textures (latest models), Ultra","model_3d","plan_credits",plan="ultra_m",rate="gen_2k_latest",assumptions="30 credits per Text/Image to 3D request with 2K textures; plan credits only."),
         C("gen_2k_latest_studio_m","3D model with 2K textures (latest models), Studio","model_3d","plan_credits",plan="studio_m",rate="gen_2k_latest",assumptions="30 credits per request; plan credits are shared by the team; base price without extra seats."),
         C("gen_2k_lite_pro_m","3D model with 2K textures (meshy-6-lite), Pro","model_3d","plan_credits",plan="pro_m",rate="gen_2k_lite",assumptions="15 credits per request with the meshy-6-lite model; plan credits only."),
         C("gen_2k_lite_premium_m","3D model with 2K textures (meshy-6-lite), Premium","model_3d","plan_credits",plan="premium_m",rate="gen_2k_lite",assumptions="15 credits per request with the meshy-6-lite model; plan credits only."),
         C("gen_2k_lite_ultra_m","3D model with 2K textures (meshy-6-lite), Ultra","model_3d","plan_credits",plan="ultra_m",rate="gen_2k_lite",assumptions="15 credits per request with the meshy-6-lite model; plan credits only."),
         C("gen_2k_lite_studio_m","3D model with 2K textures (meshy-6-lite), Studio","model_3d","plan_credits",plan="studio_m",rate="gen_2k_lite",assumptions="15 credits per request with the meshy-6-lite model; shared team credits; base price without extra seats.")],
  gotchas=[G("The Meshy API needs a Pro plan or higher; your plan's monthly credits pay for API requests (prices are in credits per request).",UA,checked=D5),
           G("The pricing page says each plan's credits make 'up to' 100 (Pro), 300 (Premium), 800 (Ultra) or 550 (Studio) assets a month. That is a best-case figure, so costs here use the per-request credit prices in the API docs instead.",U,checked=D5),
           G("Free users get 100 credits every month, reset at 00:00 UTC on the first day of the month; free-plan outputs are licensed CC BY 4.0.",U,checked=D5),
           G("Monthly credits reset every month; purchased or earned 'permanent' credits do not expire.",U,checked=D5),
           G("A Christmas Sale (up to 50% off the first year of yearly billing) was running on 2026-12-15; list prices are used here.",U,checked=D5)])

# ---------------- ADDED 2026-12-14 (collector findings approved by the owner) ----------------
U = "https://ai.google.dev/gemini-api/docs/pricing"
T(id="gemini-transcribe", short="Gemini Transcribe", name="Google Gemini Transcribe (Gemini API)", category="stt", subtype="stt", website="https://ai.google.dev", status="verified",
  sources=[S("https://ai.google.dev/gemini-api/docs/pricing.md.txt", "api", "curl", "ok", "markdown copy of the pricing page (same source the LLM collector watches)", snapshot="gemini_transcribe_md", checked=D4)],
  rates=[R("tr1","Gemini Transcribe 1 (pre-recorded audio)","hour",money=0.19,approx=True,src=U,model="gemini-transcribe-1",
           ev="Gemini Transcribe 1: Input $1.25 or $0.0019/min (audio); Output $7.50 or $0.0013/min (text); effective blended rate of approximately $0.0032 per min ($0.19 per hour)",checked=D4),
         R("tr1_live","Gemini Transcribe Live 1 (streaming)","hour",money=0.38,approx=True,src=U,model="gemini-transcribe-live-1",
           ev="Gemini Transcribe Live 1: Input $2.50 or $0.0038/min (audio); Output $15.00 or $0.0026/min (text); effective blended rate of approximately $0.0064 per min ($0.38 per hour)",checked=D4)],
  calcs=[C("tr1_h","Gemini Transcribe 1, pre-recorded audio","audio_hour","api_per_hour",rate="tr1",headline=True,approx=True,
           assumptions="Google's own blended estimate: approximately $0.19 per hour (about $0.0032 per minute). Google bills tokens: $1.25 per 1M audio input tokens and $7.50 per 1M text output tokens, estimated at 25 audio tokens per second and 175 text tokens per minute."),
         C("tr1_live_h","Gemini Transcribe Live 1, streaming","audio_hour","api_per_hour",rate="tr1_live",approx=True,
           assumptions="Google's own blended estimate: approximately $0.38 per hour (about $0.0064 per minute). Token prices: $2.50 per 1M audio input tokens, $15.00 per 1M text output tokens.")],
  gotchas=[G("The per-minute figures are Google's estimates from token usage (25 audio tokens per second input, 175 text tokens per minute output); the bill depends on actual tokens.",U,checked=D4),
           G("Free tier: free of charge for both input and output; on the free tier content is used to improve Google's products.",U,checked=D4),
           G("Gemini Transcribe 1 handles pre-recorded audio up to 8 hours, with word-level timestamps and diarization for up to 8 speakers.",U,checked=D4)])

U = "https://bfl.ai/pricing"
T(id="flux-video", short="FLUX 3.1 Video", name="FLUX 3.1 Video (Black Forest Labs)", category="video", subtype="generator", website="https://bfl.ai", status="verified",
  sources=[S(U, "api", "curl", "ok", snapshot="bfl_2026-12-14", checked=D11)],
  rates=[R("q_t2v_hd","FLUX 3.1 Video Quality, Text/Image to Video, HD","second",money=0.12,src=U,model="FLUX 3.1 Video Quality",resolution="HD",ev="FLUX 3.1 Video Quality 25% off until 6 Jan | Text / Image -> Video, HD $0.12 $0.09 /s",checked=D11),
         R("q_t2v_fhd","FLUX 3.1 Video Quality, Text/Image to Video, FHD","second",money=0.22,src=U,model="FLUX 3.1 Video Quality",resolution="FHD",ev="Text / Image -> Video, FHD $0.22 $0.165 /s",checked=D11),
         R("q_t2v_qhd","FLUX 3.1 Video Quality, Text/Image to Video, QHD (2K)","second",money=0.28,src=U,model="FLUX 3.1 Video Quality",resolution="QHD",ev="Text / Image -> Video, QHD (2K) $0.28 $0.21 /s",checked=D11),
         R("q_t2v_uhd","FLUX 3.1 Video Quality, Text/Image to Video, UHD (4K)","second",money=0.41,src=U,model="FLUX 3.1 Video Quality",resolution="UHD",ev="Text / Image -> Video, UHD (4K) $0.41 $0.3075 /s",checked=D11),
         R("q_ref_hd","FLUX 3.1 Video Quality, Reference to Video, HD","second",money=0.13,src=U,model="FLUX 3.1 Video Quality",resolution="HD",ev="Reference -> Video, HD $0.13 $0.0975 /s",checked=D11),
         R("q_ref_fhd","FLUX 3.1 Video Quality, Reference to Video, FHD","second",money=0.23,src=U,model="FLUX 3.1 Video Quality",resolution="FHD",ev="Reference -> Video, FHD $0.23 $0.1725 /s",checked=D11),
         R("q_ref_qhd","FLUX 3.1 Video Quality, Reference to Video, QHD (2K)","second",money=0.30,src=U,model="FLUX 3.1 Video Quality",resolution="QHD",ev="Reference -> Video, QHD (2K) $0.30 $0.225 /s",checked=D11),
         R("q_ref_uhd","FLUX 3.1 Video Quality, Reference to Video, UHD (4K)","second",money=0.44,src=U,model="FLUX 3.1 Video Quality",resolution="UHD",ev="Reference -> Video, UHD (4K) $0.44 $0.33 /s",checked=D11),
         R("f_t2v_hd","FLUX 3.1 Video Fast, Text/Image to Video, HD","second",money=0.10,src=U,model="FLUX 3.1 Video Fast",resolution="HD",ev="FLUX 3.1 Video Fast 25% off until 6 Jan | Text / Image -> Video, HD $0.10 $0.075 /s",checked=D11),
         R("f_t2v_fhd","FLUX 3.1 Video Fast, Text/Image to Video, FHD","second",money=0.20,src=U,model="FLUX 3.1 Video Fast",resolution="FHD",ev="Text / Image -> Video, FHD $0.20 $0.15 /s",checked=D11),
         R("f_t2v_qhd","FLUX 3.1 Video Fast, Text/Image to Video, QHD (2K)","second",money=0.26,src=U,model="FLUX 3.1 Video Fast",resolution="QHD",ev="Text / Image -> Video, QHD (2K) $0.26 $0.195 /s",checked=D11),
         R("f_t2v_uhd","FLUX 3.1 Video Fast, Text/Image to Video, UHD (4K)","second",money=0.39,src=U,model="FLUX 3.1 Video Fast",resolution="UHD",ev="Text / Image -> Video, UHD (4K) $0.39 $0.2925 /s",checked=D11),
         R("f_ref_hd","FLUX 3.1 Video Fast, Reference to Video, HD","second",money=0.11,src=U,model="FLUX 3.1 Video Fast",resolution="HD",ev="Reference -> Video, HD $0.11 $0.0825 /s",checked=D11),
         R("f_ref_fhd","FLUX 3.1 Video Fast, Reference to Video, FHD","second",money=0.21,src=U,model="FLUX 3.1 Video Fast",resolution="FHD",ev="Reference -> Video, FHD $0.21 $0.1575 /s",checked=D11),
         R("f_ref_qhd","FLUX 3.1 Video Fast, Reference to Video, QHD (2K)","second",money=0.28,src=U,model="FLUX 3.1 Video Fast",resolution="QHD",ev="Reference -> Video, QHD (2K) $0.28 $0.21 /s",checked=D11),
         R("f_ref_uhd","FLUX 3.1 Video Fast, Reference to Video, UHD (4K)","second",money=0.42,src=U,model="FLUX 3.1 Video Fast",resolution="UHD",ev="Reference -> Video, UHD (4K) $0.42 $0.315 /s",checked=D11)],
  calcs=[C("q_t2v_hd","FLUX 3.1 Video Quality, Text/Image to Video, HD (list price)","video_second","api_direct",rate="q_t2v_hd",headline=True,
           assumptions="List price $0.12 per second of output; 25% off promo ($0.09/s) until Jan 6, 2027 stored separately. Quality is the default variant."),
         C("f_t2v_hd","FLUX 3.1 Video Fast, Text/Image to Video, HD (list price)","video_second","api_direct",rate="f_t2v_hd",
           assumptions="List price $0.10 per second of output; 25% off promo ($0.075/s) until Jan 6, 2027 stored separately."),
         C("q_t2v_fhd","FLUX 3.1 Video Quality, Text/Image to Video, FHD (list price)","video_second","api_direct",rate="q_t2v_fhd",
           assumptions="List price $0.22 per second; 25% off promo ($0.165/s) until Jan 6, 2027."),
         C("q_ref_hd","FLUX 3.1 Video Quality, Reference to Video, HD (list price)","video_second","api_direct",rate="q_ref_hd",
           assumptions="List price $0.13 per second; 25% off promo ($0.0975/s) until Jan 6, 2027.")],
  promos=[dict(rate="q_t2v_hd", promo_money=0.09, ends="2027-01-06", source_url=U),
          dict(rate="f_t2v_hd", promo_money=0.075, ends="2027-01-06", source_url=U),
          dict(rate="q_t2v_fhd", promo_money=0.165, ends="2027-01-06", source_url=U),
          dict(rate="q_ref_hd", promo_money=0.0975, ends="2027-01-06", source_url=U)],
  gotchas=[G("Both FLUX 3.1 Video models are listed at 25% off until January 6, 2027 (down from 50% off until December 23, 2026); the table shows the list price next to the discounted price.",U,checked=D11),
           G("Prices are per second of video output; partial seconds are rounded up to the next whole second.",U,checked=D4),
           G("Audio is included at no extra charge; clips can be up to 20 seconds. References are not billed, only the seconds of output.",U,checked=D4),
           G("Resolution bands by pixels per frame: HD above 0.5 up to 1.0 MP, Full HD above 1.0 up to 2.0 MP, QHD (2K) above 2.0 up to 4.0 MP, UHD (4K) above 4.0 up to 8.0 MP.",U,checked=D4),
           G("Pay-as-you-go, no subscription.",U,checked=D4)])


# ---------------- ADDED 2026-12-15 (fill data gaps: more unit costs, strictly from vendor-stated allowances / conversions) ----------------
def _tool(tid): return next(t for t in TOOLS if t["id"] == tid)
def add_calcs(tid, *cs): _tool(tid)["calcs"].extend(cs)
def add_rates(tid, *rs): _tool(tid)["rates"].extend(rs)
def upd_plan(tid, pid, **kw):
    p = next(p for p in _tool(tid)["plans"] if p["id"] == pid); p.update(kw)

# Runway: Gen-4.5 (12 credits per second) and Gen-4 Image 1080p (8 credits per image) on every paid plan
_rw = "All plan credits spent on Gen-4.5; failed/re-rolled generations not counted."
add_calcs("runway",
  C("gen45_std_a","Gen-4.5, Standard plan (annual)","video_second","plan_credits",plan="standard_a",rate="gen45",assumptions=_rw),
  C("gen45_pro_m","Gen-4.5, Pro plan (monthly)","video_second","plan_credits",plan="pro_m",rate="gen45",assumptions=_rw),
  C("gen45_pro_a","Gen-4.5, Pro plan (annual)","video_second","plan_credits",plan="pro_a",rate="gen45",assumptions=_rw),
  C("gen45_max_m","Gen-4.5, Max plan (monthly)","video_second","plan_credits",plan="max_m",rate="gen45",assumptions=_rw),
  C("img_std_a","Gen-4 Image 1080p, Standard (annual)","image","plan_credits",plan="standard_a",rate="img_gen4"),
  C("img_pro_m","Gen-4 Image 1080p, Pro (monthly)","image","plan_credits",plan="pro_m",rate="img_gen4"),
  C("img_pro_a","Gen-4 Image 1080p, Pro (annual)","image","plan_credits",plan="pro_a",rate="img_gen4"),
  C("img_max_m","Gen-4 Image 1080p, Max (monthly)","image","plan_credits",plan="max_m",rate="img_gen4"),
  C("img_max_a","Gen-4 Image 1080p, Max (annual)","image","plan_credits",plan="max_a",rate="img_gen4"))

# Luma: Ray3.2 credit prices on the Pro and Ultra plans (same credit table), 1080p on Plus annual
add_calcs("luma",
  C("ray32_720_pro_m","Ray3.2 720p, Pro (monthly)","video_second","plan_credits",plan="pro_m",rate="ray32_720"),
  C("ray32_1080_pro_m","Ray3.2 1080p, Pro (monthly)","video_second","plan_credits",plan="pro_m",rate="ray32_1080"),
  C("ray32_720_ultra_m","Ray3.2 720p, Ultra (monthly)","video_second","plan_credits",plan="ultra_m",rate="ray32_720"),
  C("ray32_1080_ultra_m","Ray3.2 1080p, Ultra (monthly)","video_second","plan_credits",plan="ultra_m",rate="ray32_1080"),
  C("ray32_1080_plus_a","Ray3.2 1080p, Plus (annual)","video_second","plan_credits",plan="plus_a",rate="ray32_1080"))

# Pika: Pika 2.5 720p (20 credits per 5 s) on the other paid plans
add_calcs("pika",
  C("pika25_720_starter_a","Pika 2.5 720p, Starter (annual)","video_second","plan_credits",plan="starter_a",rate="pika25_720"),
  C("pika25_720_creator_m","Pika 2.5 720p, Creator (monthly)","video_second","plan_credits",plan="creator_m",rate="pika25_720"),
  C("pika25_720_fancy_m","Pika 2.5 720p, Fancy (monthly)","video_second","plan_credits",plan="fancy_m",rate="pika25_720"))

# Google Flow: Omni Flash 1.2 720p is 3 credits per second for all users; Veo 3.1 Lite is 10 credits (5 for Ultra) per 4/6/8 s clip
add_rates("google-flow",
  R("veo31lite_8s_ultra","Veo 3.1 Lite 8s 720p (Ultra)","8s",credits=5,src=_tool("google-flow")["rates"][1]["source_url"],checked=D5,
    ev="Veo 3.1 Lite credit costs | Generate 4s, 6s, or 8s videos | Google AI Ultra subscribers | 720p | 5 credits; All other users 10 credits"))
add_calcs("google-flow",
  C("omni12_plus","Omni Flash 1.2 720p in Flow, Google AI Plus","video_second","plan_credits",plan="plus",rate="omni12_720",assumptions="All Flow credits spent on 720p Omni Flash 1.2 at 3 credits per second."),
  C("omni12_ultra100","Omni Flash 1.2 720p in Flow, Google AI Ultra ($99.99)","video_second","plan_credits",plan="ultra100",rate="omni12_720",assumptions="All Flow credits spent on 720p Omni Flash 1.2 at 3 credits per second."),
  C("omni12_ultra200","Omni Flash 1.2 720p in Flow, Google AI Ultra ($199.99)","video_second","plan_credits",plan="ultra200",rate="omni12_720",assumptions="All Flow credits spent on 720p Omni Flash 1.2 at 3 credits per second."),
  C("veo31lite_plus","Veo 3.1 Lite 8s 720p in Flow, Google AI Plus","video_second","plan_credits",plan="plus",rate="veo31lite_8s",assumptions="Non-Ultra price: 10 credits per 8-second clip."),
  C("veo31lite_ultra100","Veo 3.1 Lite 8s 720p in Flow, Google AI Ultra ($99.99)","video_second","plan_credits",plan="ultra100",rate="veo31lite_8s_ultra",assumptions="Ultra price: 5 credits per 8-second clip."),
  C("veo31lite_ultra200","Veo 3.1 Lite 8s 720p in Flow, Google AI Ultra ($199.99)","video_second","plan_credits",plan="ultra200",rate="veo31lite_8s_ultra",assumptions="Ultra price: 5 credits per 8-second clip."))

# InVideo: Seedance 2.5 720p (about 56 credits per 5 s) on the other paid plans (per seat)
_iv = "Vendor rate is marked '~' (approximate). Price per seat."
add_calcs("invideo",
  C("seed26_plus_a","Seedance 2.6 720p, Plus (annual)","video_second","plan_credits",plan="plus_a",rate="seed26_720",assumptions=_iv),
  C("seed26_max_m","Seedance 2.6 720p, Max (monthly)","video_second","plan_credits",plan="max_m",rate="seed26_720",assumptions=_iv),
  C("seed26_max_a","Seedance 2.6 720p, Max (annual)","video_second","plan_credits",plan="max_a",rate="seed26_720",assumptions=_iv))

# AI Studios: 9 credits per avatar-video minute on the Team annual plan
add_calcs("ai-studios",
  C("team_a","Team (annual, per seat)","video_minute","plan_credits",plan="team_a",rate="avatar_min",assumptions="1,000 credits per seat at 9 credits per minute."))

# Krea: the pricing FAQ gives about 856 compute units for a 5-second 720p Seedance 2.5 video; the plan cards give '~N Nano Banana 2.1 generations'
_KU = "https://www.krea.ai/pricing"
add_rates("krea",
  R("seed25_720","Seedance 2.5, 5-second 720p video, no video reference","5s",credits=856,approx=True,src=_KU,checked=D5,model="Seedance 2.5",resolution="720p",
    ev="How much does a Seedance 2.5 video cost on Krea? A 5-second 720p Seedance 2.5 video with no video reference uses about 856 compute units."))
upd_plan("krea","pro_m",checked_at=D5,evidence="Pro 20,000 units/month ~803 Nano Banana 2.1 generations ~65 Seedance 2.5 videos $35 $21/month")
upd_plan("krea","max_m",checked_at=D5,evidence="Max 60,000 units/month ~2,410 Nano Banana 2.1 generations ~196 Seedance 2.5 videos $105 $63/month")
upd_plan("krea","basic_m",checked_at=D5)
upd_plan("krea","basic_a",checked_at=D5,evidence="Basic 5,000 units / month ~200 Nano Banana 2.1 generations ~16 Seedance 2.5 videos $9 $5/month (yearly)")
_ks = "Vendor-stated approximate figure ('about 856 compute units for a 5-second 720p video with no video reference'); all plan units spent on such videos."
add_calcs("krea",
  C("seed25_basic_m","Seedance 2.5 720p, Basic (monthly)","video_second","plan_credits",plan="basic_m",rate="seed25_720",approx=True,assumptions=_ks),
  C("seed25_basic_a","Seedance 2.5 720p, Basic (annual)","video_second","plan_credits",plan="basic_a",rate="seed25_720",approx=True,assumptions=_ks),
  C("seed25_pro_m","Seedance 2.5 720p, Pro (monthly)","video_second","plan_credits",plan="pro_m",rate="seed25_720",approx=True,assumptions=_ks),
  C("seed25_max_m","Seedance 2.5 720p, Max (monthly)","video_second","plan_credits",plan="max_m",rate="seed25_720",approx=True,assumptions=_ks),
  C("nb21_basic_a","Nano Banana 2.1 image, Basic (annual)","image","vendor_stated_count",plan="basic_a",images_included=200,assumptions="Uses the vendor's own '~200 Nano Banana 2.1 generations' estimate (approximate)."),
  C("nb21_pro_m","Nano Banana 2.1 image, Pro (monthly)","image","vendor_stated_count",plan="pro_m",images_included=803,assumptions="Uses the vendor's own '~803 Nano Banana 2.1 generations' estimate (approximate)."),
  C("nb21_max_m","Nano Banana 2.1 image, Max (monthly)","image","vendor_stated_count",plan="max_m",images_included=2410,assumptions="Uses the vendor's own '~2,410 Nano Banana 2.1 generations' estimate (approximate)."))

# Adobe Firefly: each plan card says how many images and 5-second videos its credits make
_AF = "https://www.adobe.com/products/firefly/plans.html"
upd_plan("adobe-firefly","pro",checked_at=D5,evidence="US$ 19.99/mo; Get 4,000 credits to generate up to 800 images and 40 five-second videos")
upd_plan("adobe-firefly","proplus",checked_at=D5,evidence="US$ 49.99/mo; Get 10,000 credits to generate up to 2,000 images and 100 five-second videos")
upd_plan("adobe-firefly","premium",checked_at=D5,evidence="US$ 199.99/mo per license; Get 50,000 credits to generate up to 10,000 images and 500 five-second videos")
add_calcs("adobe-firefly",
  C("pro_img","Credit-based image, Firefly Pro","image","vendor_stated_count",plan="pro",images_included=800,assumptions="Vendor: 4,000 credits = up to 800 images. Standard Firefly image generations are unlimited on paid plans; this covers credit-based (premium/partner) generations."),
  C("pro_vid","5-second video, Firefly Pro","video_second","vendor_stated_seconds",plan="pro",seconds_per=200,assumptions="Vendor: up to 40 five-second videos = 200 s."),
  C("proplus_img","Credit-based image, Firefly Pro Plus","image","vendor_stated_count",plan="proplus",images_included=2000,assumptions="Vendor: 10,000 credits = up to 2,000 images."),
  C("proplus_vid","5-second video, Firefly Pro Plus","video_second","vendor_stated_seconds",plan="proplus",seconds_per=500,assumptions="Vendor: up to 100 five-second videos = 500 s."),
  C("premium_img","Credit-based image, Firefly Premium","image","vendor_stated_count",plan="premium",images_included=10000,assumptions="Vendor: 50,000 credits = up to 10,000 images (per license)."),
  C("premium_vid","5-second video, Firefly Premium","video_second","vendor_stated_seconds",plan="premium",seconds_per=2500,assumptions="Vendor: up to 500 five-second videos = 2,500 s (per license)."))

# D-ID: minutes per month are stated on each plan card
add_calcs("d-id",
  C("lite_a_min","Lite (annual)","video_minute","vendor_stated_minutes",plan="lite_a",minutes_included=10,assumptions="Annual-billing price / 10 minutes a month. D-ID rounds each video up to the next 15 seconds."),
  C("pro_a_min","Pro (annual)","video_minute","vendor_stated_minutes",plan="pro_a",minutes_included=15,assumptions="Annual-billing price / 15 minutes a month. D-ID rounds each video up to the next 15 seconds."),
  C("advanced_a_min","Advanced (annual)","video_minute","vendor_stated_minutes",plan="advanced_a",minutes_included=100,assumptions="Annual-billing price / 100 minutes a month. D-ID rounds each video up to the next 15 seconds."))

# CapCut: seconds of Seedance 2.0 Mini video stated on each plan card
_cc = "Vendor: 'Generate up to %s at 720p' with Seedance 2.0 Mini (USD list price as shown to a US visitor; page says the displayed price is for reference only)."
add_calcs("capcut",
  C("pro_a_720","Seedance 2.0 Mini 720p, Pro (annual)","video_second","vendor_stated_seconds",plan="pro_usd_a",seconds_per=240,assumptions=_cc % "240s"),
  C("ultra_m_720","Seedance 2.0 Mini 720p, Ultra (monthly)","video_second","vendor_stated_seconds",plan="ultra_usd_m",seconds_per=1700,assumptions=_cc % "1,700s"),
  C("ultra_a_720","Seedance 2.0 Mini 720p, Ultra (annual)","video_second","vendor_stated_seconds",plan="ultra_usd_a",seconds_per=1700,assumptions=_cc % "1,700s"))

# Cartesia, Elai, Tavus, ElevenLabs: minutes stated on the plan card
add_calcs("cartesia", C("startup_min","TTS on Startup","audio_minute","vendor_stated_minutes",plan="startup",minutes_included=1667,assumptions="Vendor: 1.25M credits is about 1,667 minutes of Text to Speech a month."))
add_calcs("elai", C("team_a","Team (annual)","video_minute","vendor_stated_minutes",plan="team_a",minutes_included=50,assumptions="$100 / 50 minutes a month (vendor also states $2.00/minute)."))
add_calcs("tavus", C("growth_incl","Growth, included minutes only","video_minute","vendor_stated_minutes",plan="growth",minutes_included=100,assumptions="$397 / 100 included video-generation minutes (ignores the conversational minutes)."))
add_calcs("elevenlabs",
  C("starter_a_min","TTS on Starter (annual)","audio_minute","vendor_stated_minutes",plan="starter_a",minutes_included=30,assumptions="Vendor: about 30 TTS minutes a month on Starter (30k credits; 1 credit per character)."),
  C("pro_m_min","TTS on Pro (monthly)","audio_minute","vendor_stated_minutes",plan="pro_m",minutes_included=600,assumptions="Vendor: about 600 TTS minutes a month on Pro (600k credits; 1 credit per character)."))

# Music: the same recipes as the monthly plans, for the annual plans
add_calcs("suno",
  C("premier_a_dl","Premier (annual), per song download","song","plan_divided",plan="premier_a",images_included=60,assumptions="Plan price / 60 song downloads per month."),
  C("platinum_a_dl","Platinum (annual), per song download","song","plan_divided",plan="platinum_a",images_included=120,assumptions="Plan price / 120 song downloads per month."))
add_calcs("stable-audio",
  C("producer_mix","Producer, per full-mix generation","song","plan_divided",plan="producer",images_included=1500,approx=True,assumptions="Plan price / about 1,500 full-mix generations (vendor's own estimate). Multi-track generations cost more credits."))
add_calcs("mubert",
  C("creator_a_tr","Creator (annual), per track generation","song","plan_divided",plan="creator_a",images_included=100,assumptions="Annual-billing price / 100 track generations a month. Creator is non-commercial and allows 50 downloads a month."),
  C("pro_a_tr","Pro (annual), per track generation","song","plan_divided",plan="pro_a",images_included=500,assumptions="Annual-billing price / 500 track generations a month (unlimited downloads, monetization rights)."),
  C("ultra_a_tr","Ultra (annual), per track generation","song","plan_divided",plan="ultra_a",images_included=1000,assumptions="Annual-billing price / 1,000 track generations a month."))
add_calcs("rodin", C("business_a","Business (annual)","model_3d","plan_divided",plan="business_a",images_included=416,approx=True,assumptions="$96 / about 416 models a month (vendor's own estimate at the entry tier)."))

# Coding tools: list price per seat per month, as for the other plans of these tools
add_calcs("cursor", C("ultra","Ultra, list price per month","seat_month","plan_price",plan="ultra",assumptions="List price per month; 50x more usage than Plus."))
add_calcs("claude-code",
  C("pro_a","Pro (annual billing)","seat_month","plan_price",plan="pro_a",assumptions="Price per month with the annual discount ($200 billed up front)."),
  C("ultra","Ultra, list price per month","seat_month","plan_price",plan="ultra",assumptions="List price per month; 10x Pro usage every week."),
  C("team_std_a","Team Standard seat (annual billing)","seat_month","plan_price",plan="team_std_a",assumptions="Per seat per month if billed annually."),
  C("team_prem_m","Team Premium seat (monthly)","seat_month","plan_price",plan="team_prem_m",assumptions="Per seat per month if billed monthly."))
add_calcs("replit",
  C("core_a","Core (annual billing)","seat_month","plan_price",plan="core_a",assumptions="Per month, billed annually."),
  C("pro_a","Pro (annual billing)","seat_month","plan_price",plan="pro_a",assumptions="Per month, billed annually."))

# ============================ META MUSE VIDEO (added 2026-12-17, owner-approved) ============================
U = "https://dev.meta.ai/docs/pricing-rate-limits"; UM = "https://dev.meta.ai/docs/models"
T(id="meta-muse-video", short="Muse Video 2", name="Meta Muse Video 2 (Meta Model API)", category="video", subtype="generator", website="https://dev.meta.ai", status="verified",
  sources=[S(U, "api", "curl", "ok", "Meta Model API pricing page (same page the LLM collector watches as llm-meta__1)", checked=D7)],
  rates=[R("api_mv2","API Muse Video 2 (muse-video-2.0), generated video","second",money=0.08,src=U,model="Muse Video 2",audio=True,checked=D7,
           ev="Muse Video | Model: muse-video-2.0 | Generated video $0.08 per second | Input video $0.08 per second"),
         R("api_mv2_in","API Muse Video 2, input video (edit or continue)","second",money=0.08,src=U,model="Muse Video 2",checked=D7,
           ev="Input video $0.08 per second. A request that sends input video, whether a clip to edit (reference_videos) or one to continue (previous_video), is also billed for each second of it.")],
  calcs=[C("api_mv2","Muse Video 2 API, generated video (with audio)","video_second","api_direct",rate="api_mv2",headline=True,
           assumptions="List price per second of generated video; the audio track and reference images are included. The page does not split the price by resolution.")],
  gotchas=[G("Billed per second of video generated (the request's duration). The audio track and reference images are included in the price.",U,checked=D7),
           G("Input video is billed too: a clip sent to edit (reference_videos) or to continue (previous_video) costs $0.08 for each second of it, on top of the output.",U,checked=D7),
           G("Muse Video 2 takes text, up to 20 reference images, up to 5 reference videos and voice clips, and returns video with audio (MP4). Generation is asynchronous on /v1/videos.",UM,checked=D7)])

# ============================ META MUSE IMAGE (added 2026-12-18, owner-approved) ============================
U = "https://dev.meta.ai/docs/pricing-rate-limits"; UP = "https://dev.meta.ai/products/meta-model-api"
T(id="meta-muse-image", short="Muse Image", name="Meta Muse Image (Meta Model API)", category="image", subtype="image", website="https://dev.meta.ai", status="verified",
  sources=[S(U, "api", "curl", "ok", "Meta Model API pricing page (same page the LLM collector watches as llm-meta__1)", checked=D8),
           S(UP, "api", "curl", "ok", "Meta Model API product page with the model and pricing tables (watched as llm-meta__0)", checked=D8)],
  rates=[R("mi2","API Muse Image 2.0 (muse-image-2.0)","image",money=0.01,src=U,model="Muse Image 2.0",checked=D8,
           ev="Muse Image | muse-image-2.0 | Generated image | $0.01 per image"),
         R("mi1","API Muse Image 1.0 (muse-image-1.0)","image",money=0.01,src=U,model="Muse Image 1.0",checked=D8,
           ev="Muse Image | muse-image-1.0 | Generated image | $0.01 per image")],
  calcs=[C("mi2","Muse Image 2.0 API","image","api_direct",rate="mi2",headline=True,
           assumptions="List price per image returned; the same rate as Muse Image 1.0. The page does not split the price by size or quality."),
         C("mi1","Muse Image 1.0 API","image","api_direct",rate="mi1",
           assumptions="Flat list price per generated image, the same regardless of prompt length, reasoning_strength or the tools the model uses.")],
  gotchas=[G("Muse Image 2.0 is billed per image returned, at the same rate as Muse Image 1.0: $0.01 per image.",U,checked=D8),
           G("Muse Image 1.0 is billed at a flat rate per generated image. The price is the same regardless of prompt length, reasoning_strength, or the tools the model uses during generation, including its built-in web and image search, which is not charged separately.",U,checked=D8),
           G("A request that returns n images is billed for n images. Only images the model successfully generates and returns are billed; images that fail to generate, or that are removed by safety filtering before they are returned, are not counted.",U,checked=D8)])

# ============================ 2026-12-17 owner-approved additions to tracked tools ============================
UA = "https://platform.minimax.io/docs/guides/pricing"
add_rates("hailuo",
  R("api_h3max_1080","API MiniMax-H3-Max 1080P (provider: fal)","second",money=0.16,src=UA,model="MiniMax-H3-Max",resolution="1080p",checked=D7,
    ev="H3 Series Extended Models | MiniMax-H3-Max | Provider: fal | 1080P | All | Output video $0.16 per second | Input video $0.143 per second | Input image $0.074 (first 2 free)"),
  R("api_h3maxt_1080","API MiniMax-H3-Max-Turbo 1080P, t2v / i2v (provider: fal)","second",money=0.08,src=UA,model="MiniMax-H3-Max-Turbo",resolution="1080p",checked=D7,
    ev="MiniMax-H3-Max-Turbo | Provider: fal | 1080P | t2v / i2v | Output video $0.08 per second | Input image $0.06 (first 2 free); reference $0.08 output, $0.12 input video per second"))
add_calcs("hailuo",
  C("api_h3max_1080","MiniMax-H3-Max API, 1080p (provider: fal)","video_second","api_direct",rate="api_h3max_1080",
    assumptions="Output video price per second, listed by MiniMax under 'H3 Series Extended Models' with fal as the provider. Input video $0.143/s and input images $0.074 each (first 2 free) are extra."),
  C("api_h3maxt_1080","MiniMax-H3-Max-Turbo API, 1080p text/image to video (provider: fal)","video_second","api_direct",rate="api_h3maxt_1080",
    assumptions="Output video price per second for t2v / i2v, listed by MiniMax with fal as the provider. Input images $0.06 each (first 2 free); reference-to-video is $0.08/s output plus $0.12/s input video."))
_tool("hailuo")["gotchas"].append(G("Since 2026-12-17 the API page lists 1080P for the fal-provided extended models: MiniMax-H3-Max $0.16/s (768P $0.08/s, 480P $0.05/s) and MiniMax-H3-Max-Turbo $0.08/s for text/image to video (768P $0.04/s, 480P $0.025/s).",UA,checked=D7))

UQ = "https://www.alibabacloud.com/help/en/model-studio/model-pricing"
_tool("wan")["sources"].append(S(UQ, "api", "curl", "ok", "Alibaba Cloud Model Studio model pricing page (HappyWan video rows; same page the LLM collector watches as llm-qwen__0)", checked=D7))
add_rates("wan",
  R("api_hw_prime_1080","API HappyWan Prime (happywan-prime) 1080P (Singapore, international)","second",money=0.28,src=UQ,model="HappyWan Prime",resolution="1080p",checked=D7,
    ev="HappyWan-Video Generation | Singapore | happywan-prime | International | 1080P | Input $0.168/s | Output $0.28/s"),
  R("api_hw_prime_4k","API HappyWan Prime (happywan-prime) 4K SDR (Singapore, international)","second",money=0.51,src=UQ,model="HappyWan Prime",resolution="4K",checked=D7,
    ev="HappyWan-Video Generation | Singapore | happywan-prime | International | 4K | Input unit price $0.31/s | Output unit price $0.51/s"),
  R("api_hw_prime_4khdr","API HappyWan Prime (happywan-prime) 4K HDR (Singapore, international)","second",money=0.59,src=UQ,model="HappyWan Prime",resolution="4K HDR",checked=D7,
    ev="HappyWan-Video Generation | Singapore | happywan-prime | International | 4K HDR | Input unit price $0.31/s | Output unit price $0.59/s"))
add_calcs("wan",
  C("api_hw_prime_4k","HappyWan Prime API, 4K SDR (Singapore region)","video_second","api_direct",rate="api_hw_prime_4k",
    assumptions="Output video price per second. Input video, if any, is billed separately at $0.31/s."),
  C("api_hw_prime_4khdr","HappyWan Prime API, 4K HDR (Singapore region)","video_second","api_direct",rate="api_hw_prime_4khdr",
    assumptions="Output video price per second for high dynamic range (HDR) video. Input video, if any, is billed separately at $0.31/s."))
_tool("wan")["gotchas"].append(G("HappyWan on Model Studio: happywan-prime now lists 4K ($0.51/s output) and 4K HDR ($0.59/s output), both with $0.31/s for input video (Singapore, 2026-12-17). 1080P is $0.28/s output. In Beijing, Tokyo and Frankfurt 4K is $0.466398/s and 4K HDR $0.537065/s. The cheaper happywan model stops at 1080P ($0.20/s in Singapore).",UQ,checked=D7))

U = "https://www.assemblyai.com/pricing"
_tool("assemblyai")["gotchas"].extend([
  G("LLM Gateway (apply language models to transcripts through one API): 67 models from AssemblyAI, AWS Bedrock, Digital Ocean, Fireworks, Vertex and OpenAI, priced per 1M input and output tokens (Inception Labs Mercury models were removed in late December 2026). 39 models list a Fast tier and 2 an Ultrafast tier; you pick one with the service_tier parameter.",U,checked=D17),
  G("LLM Gateway changes seen 2026-12-31: GLM-5.3 went from $0.95 / $3.40 to $1.40 / $4.40 per 1M input / output tokens. New rows: DeepSeek V4.1 Flash 1214 $0.15 / $0.60 ($0.19 / $0.75 Fast tier) and AssemblyAI Gemma 4 31b $0.35 / $1.00.",U,checked=D17),
  G("LLM Gateway tier examples (input / output per 1M tokens): GPT-6 Astra $10 / $50 standard, $20 / $100 Fast, $60 / $300 Ultrafast; DeepSeek V4.1 Flash 1017 $0.30 / $1.20 standard, $0.38 / $1.50 Fast, $1.20 / $4.80 Ultrafast; GPT-6.2 Astra Fast $16 / $80; Gemini 3.8 Flash Fast $1.35 / $6.75; cheapest Fast row: Nemotron Lightning 3.5 30B A3B $0.06 / $0.25.",U,checked=D7)])

# ============================ ELEVENLABS ELEVEN LIPSYNC (added 2026-12-18, owner-approved) ============================
# Separate tool for the ElevenLabs lipsync API. Category video with its own subtype "lipsync": it is not a text/image-to-video
# generator (video index and per-second rankings use subtype generator) and not an avatar tool, so it is not mixed into those rankings.
UA = "https://elevenlabs.io/pricing/api"
T(id="eleven-lipsync", short="Eleven Lipsync", name="ElevenLabs Eleven Lipsync", category="video", subtype="lipsync", website="https://elevenlabs.io", status="verified",
  sources=[S(UA, "api", "curl", "ok", "ElevenAPI pricing page (same page the collector watches for ElevenLabs API prices)", checked=D8)],
  rates=[R("api_1080", "Eleven Lipsync API, up to 1080p (videos up to 60 min)", "minute", money=3.30, src=UA, model="Eleven Lipsync", resolution="up to 1080p", checked=D8,
           ev="Eleven Lipsync | Dubbing | New | $3.30 | Price per minute, up to 1080p ... 4K starting at $4.95 /min; table: Price per minute (up to 1080p, videos up to 60 min) $3.30"),
         R("api_4k", "Eleven Lipsync API, 4K (videos up to 15 min)", "minute", money=4.95, src=UA, model="Eleven Lipsync", resolution="4K", checked=D8,
           ev="4K starting at $4.95 /min; table: Price per minute (4K, videos up to 15 min) $4.95")],
  calcs=[C("api_1080", "Eleven Lipsync API, up to 1080p", "video_minute", "api_direct", rate="api_1080", headline=True,
           assumptions="List price per minute of video, up to 1080p, for videos up to 60 minutes. Prices exclude taxes."),
         C("api_4k", "Eleven Lipsync API, 4K", "video_minute", "api_direct", rate="api_4k",
           assumptions="List price per minute of 4K video, for videos up to 15 minutes. The page says '4K starting at $4.95 /min'. Prices exclude taxes.")],
  gotchas=[G("ElevenLabs lists Eleven Lipsync under Dubbing on its API pricing page: 'Match every speaker's lips to the dubbed audio', 'Supports multi-speaker scenes'.", UA, checked=D8),
           G("Up to 1080p: $3.30 per minute, for videos up to 60 minutes. 4K: $4.95 per minute, for videos up to 15 minutes.", UA, checked=D8),
           G("For comparison, the same page lists dubbing without lipsync: Dubbing v2.5 / v2 $2.20 per minute, Dubbing v1 $0.33 per minute with a watermark and $0.50 without. The Dubbing API is billed per source minute per target language.", UA, checked=D8),
           G("Prices exclude all taxes, levies and duties. Dollar prices are the same on every plan.", UA, checked=D8)],
  notes="ElevenLabs Eleven Lipsync is an API that matches each speaker's lips to dubbed audio. It is priced per minute of video and listed separately from ElevenLabs text to speech.")

_tool("elevenlabs")["gotchas"].append(G("On the ElevenAPI pricing page, the dubbing model previously listed as 'Dubbing v2' is now listed as 'Dubbing v2.5 / v2', still $2.20 per minute. The same page now lists Eleven Lipsync separately at $3.30 per minute up to 1080p and $4.95 per minute in 4K (see the ElevenLabs Eleven Lipsync pricing page).", UA, checked=D8))

# ============================ HYPER3D RODIN CHRISTMAS OFFER (added 2026-12-18, owner-approved after browser check) ============================
# Standard prices stay the regular renewal prices; the Christmas prices are recorded as offers on the annual plans.
UR = "https://hyper3d.ai/pricing"
upd_plan("rodin", "creator_a", promo_price=12, promo_note="Christmas offer, 50% off annual billing, gift included ($144 a year)", promo_ends="2027-01-07", checked=D8)
upd_plan("rodin", "business_a", promo_price=48, promo_note="Christmas offer, 50% off annual billing, gift included ($576 a year)", promo_ends="2027-01-07", checked=D8)
_tool("rodin")["gotchas"].append(G("Christmas offer, Dec 15, 2026 to Jan 7, 2027 (UTC+0): 'Merry Christmas: 50% off, gift included'. The 50% applies to annual billing only: Creator annual $12/mo ($144 a year) instead of $24/mo ($288 a year), Business annual $48/mo ($576 a year) instead of $96/mo ($1,152 a year). Monthly billing stays $30 Creator and $120 Business. The gift is described as 'Subscribe and get bonus time or credits'. Standard prices above are the regular prices.", UR, checked=D8))


# ============================ CONTENT QUALITY PASS 2026-12-30: facts re-read on the official pricing pages (no price changes) ============================
# Every line below was read on the vendor's own pricing page on 2026-12-30 (rendered in a browser). Plan prices were compared
# with the stored rows: no stored USD price differed. Pages shown in EUR (Dreamina, LTX Studio, Fliki, VEED, CapCut) are localised for this region.
def add_gotchas(tid, *gs): _tool(tid)["gotchas"].extend(gs)
add_gotchas("dreamina",
  G("The paid plan cards (Basic, Standard, Advanced, Ultra) list 'Remove the Dreamina watermark in downloads' among the included benefits. The page refers commercial-use questions to the Dreamina Terms of Service.", "https://dreamina.capcut.com/pricing/dreamina-price", checked=D16),
  G("The FAQ on the pricing page still lists the regular US web monthly reference prices: Basic USD 15 (1,575 credits), Standard USD 36 (3,885), Advanced USD 79 (8,645), Advanced higher credit tier USD 159 (17,600), Ultra USD 520 (59,000), 'Reviewed November 17, 2026'. The plan cards themselves are shown in the visitor's local currency.", "https://dreamina.capcut.com/pricing/dreamina-price", checked=D16))
add_gotchas("pixverse",
  G("PixVerse's official information page: the free Basic plan lists 60 initial credits and 30 daily credits; Standard lists watermark-free output and resolution up to 720p; Pro, Premium, Ultra and Team Ultra list up to 4K. The page says its prices were checked October 15, 2026 and match the plan prices recorded here.", "https://pixverse.ai/en/ai-info-page", checked=D16))
add_gotchas("ltx-studio",
  G("The Lite plan card lists 'No watermarking'. The Free plan is marked 'Personal use license'; the Standard card lists 'Commercial use license'.", "https://ltx.io/studio/pricing", checked=D16))
add_gotchas("vidu",
  G("On 2026-12-30 the Standard, Premium and Ultimate cards all show 'Q4 model usage: 540P 2 credits/sec', the same rate as the Free card. The Ultimate card and the compare table both show $95.83/month billed yearly as $1150, but the Ultimate credits still read 20,000 on the card and 10,000 in the compare table, so Ultimate stays unpriced.", "https://www.vidu.com/pricing", checked=D16))
add_gotchas("leonardo",
  G("Leonardo's pricing FAQ answers 'Can I use my generated images for commercial projects?' with 'Yes, on every plan.'", "https://leonardo.ai/pricing/", checked=D16))
add_gotchas("opusclip",
  G("The Starter card lists 'Remove Watermark'; the Free plan is listed as 'Has watermark'.", "https://www.opus.pro/pricing", checked=D16))
add_gotchas("fliki",
  G("Fliki's pricing FAQ: 'The base prices are US$28 a month for Standard and US$88 a month for Premium, with a discount on yearly billing.' On 2026-12-30 the page banner advertised a Christmas sale, 40% off annual Standard and Premium with a code applied at checkout.", "https://fliki.ai/pricing", checked=D16))
add_gotchas("hailuo",
  G("Re-read 2026-12-30: the yearly view still shows Standard $8.40/month ($100.80 billed yearly, list $14.99), Pro $30.40 ($364.80, list $54.99), Master $71.20 ($854.40, list $119.99) and Max $184.00 ($2208.00 billed yearly), with 1,000 / 4,500 / 10,500 / 27,000 credits monthly.", "https://hailuoai.video/subscribe", checked=D16))

# ============================ QWEN IMAGE + QWEN ASR (added 2027-01-01, owner-approved) ============================
U = "https://www.alibabacloud.com/help/en/model-studio/model-pricing"
_qi_rates, _qi_calcs = [], []
# model, output price for 1K, output price for 2K, input price per image
for _m, _o1, _o2, _in in [("qwen-image-3.5","$0.012","$0.024","$0.008"),
                          ("qwen-image-3.0-pro","$0.04","$0.075","$0.003"),
                          ("qwen-image-3.0","$0.03","$0.03","$0.003")]:
    _k = _m.replace("qwen-image-", "qi_").replace(".", "_").replace("-", "_")
    for _res, _out in [("1K",_o1),("2K",_o2)]:
        _rid = f"{_k}_{_res.lower()}"
        _vendor_res = _res if _m == "qwen-image-3.5" else _res.lower()
        _qi_rates.append(R(_rid, f"API {_m}, {_res} output image (Singapore, international)", "image",
                           money=float(_out[1:]), src=U, model=_m, resolution=_res, checked=D18,
                           ev=f"Qwen Image Generation and Editing | Singapore | Model ID | Service Deployment Scope | Output image resolution | Input unit price | Output unit price ... {_m} | International | {_vendor_res} | {_in}/image | {_out}/image"))
        _qi_calcs.append(C(_rid, f"{_m} API, {_res} output (Singapore, international)", "image", "api_direct", rate=_rid,
                           headline=(_m == "qwen-image-3.5" and _res == "1K"),
                           assumptions=f"Output price per successfully generated image. Input images are billed separately at {_in} each; free quota not deducted."))
    _qi_rates.append(R(f"{_k}_input", f"API {_m}, input image (Singapore, international)", "image",
                       money=float(_in[1:]), src=U, model=_m, checked=D18,
                       ev=f"Qwen Image Generation and Editing | Singapore | Input unit price | {_m} | International | {'1K' if _m == 'qwen-image-3.5' else '1k'} | {_in}/image | {_o1}/image"))

T(id="qwen-image", short="Qwen Image", name="Qwen Image (Alibaba Cloud Model Studio)", category="image", subtype="image",
  website="https://www.alibabacloud.com/product/modelstudio", status="verified",
  affiliate={"allowed": False, "url": None, "note": "No affiliate link"},
  sources=[S(U, "api", "curl", "ok", "Alibaba Cloud Model Studio model pricing page (same page the LLM collector watches as llm-qwen__0)", checked=D18)],
  rates=_qi_rates, calcs=_qi_calcs,
  gotchas=[
    G("Alibaba bills input images and successfully generated output images: fee = input image unit price x number of input images + output image unit price x number of output images. In Singapore (International), each input image costs $0.008 on qwen-image-3.5 and $0.003 on qwen-image-3.0-pro and qwen-image-3.0.", U, checked=D18),
    G("Failed requests incur no fees and do not consume the free quota.", U, checked=D18),
    G("Free tier: 10 images total across input and output are listed as the free quota in Singapore only, for the International deployment of all three models and for the Global deployment of qwen-image-3.5; the Global rows for qwen-image-3.0-pro and qwen-image-3.0 list none. The quota is valid within 90 days from the date of Bailian activation, model release or application approval (whichever is later). Other regions have no free quota.", U, checked=D18),
    G("Other prices, per input image / 1K output image / 2K output image: Singapore with the Global deployment scope, China (Beijing), Hong Kong (Global), Germany (Frankfurt, Global), United States (Virginia, Global) and Japan (Tokyo, Global) list $0.007067 / $0.011307 / $0.022613 for qwen-image-3.5; $0.002750 / $0.034380 / $0.068761 for qwen-image-3.0-pro; and $0.002750 / $0.024754 / $0.024754 for qwen-image-3.0. The headline price is Singapore (International).", U, checked=D18),
  ])

T(id="qwen-audio-asr", short="Qwen Audio ASR", name="Qwen Audio ASR (Alibaba Cloud Model Studio)", category="stt", subtype="stt",
  website="https://www.alibabacloud.com/product/modelstudio", status="verified",
  affiliate={"allowed": False, "url": None, "note": "No affiliate link"},
  sources=[S(U, "api", "curl", "ok", "Alibaba Cloud Model Studio model pricing page (same page the LLM collector watches as llm-qwen__0)", checked=D18)],
  rates=[
    R("asr4","qwen-audio-4-asr (Singapore, international)","second",money=0.00003,src=U,model="qwen-audio-4-asr",checked=D18,
      ev="Speech recognition | Qwen-Audio-ASR | Singapore | Model ID | Service Deployment Scope | Input unit price | Output unit price ... qwen-audio-4-asr | International | $0.00003/second | Not billed | 36,000 seconds"),
    R("asr4_stream","qwen-audio-4-asr-streaming (Singapore, international)","second",money=0.00005,src=U,model="qwen-audio-4-asr-streaming",checked=D18,
      ev="Speech recognition | Qwen-Audio-ASR-Streaming | Singapore | Model ID | Service Deployment Scope | Input unit price | Output unit price ... qwen-audio-4-asr-streaming | International | $0.00005/second | Not billed | 36,000 seconds"),
  ],
  calcs=[
    C("asr4_h","qwen-audio-4-asr (Singapore, international)","audio_hour","api_per_hour",rate="asr4",headline=True,
      assumptions="$0.00003 per second x 60 = $0.0018 per minute; x 3,600 = $0.108 per hour of billed input audio. Output is not billed; free quota not deducted."),
    C("asr4_stream_h","qwen-audio-4-asr-streaming (Singapore, international)","audio_hour","api_per_hour",rate="asr4_stream",
      assumptions="$0.00005 per second x 60 = $0.003 per minute; x 3,600 = $0.18 per hour of billed input audio. Output is not billed; free quota not deducted."),
  ],
  gotchas=[
    G("qwen-audio-4-asr: you pay only for the full duration of the input audio, including silence.",U,checked=D18),
    G("qwen-audio-4-asr-streaming: only input audio duration is billed, from the start of the audio to the end of the last detected sentence, rounded to the nearest second. This includes leading silence and pauses between sentences and excludes trailing silence.",U,checked=D18),
    G("Free tier: the Singapore (International) table lists 36,000 seconds as the free quota for each of qwen-audio-4-asr and qwen-audio-4-asr-streaming, valid within 90 days from the date of Bailian activation, model release or application approval (whichever is later). Other regions have no free quota.",U,checked=D18),
    G("Other regions: in China (Beijing), qwen-audio-4-asr costs $0.000028 per second ($0.1008 per hour) and qwen-audio-4-asr-streaming costs $0.000035 per second ($0.126 per hour). In Germany (Frankfurt, European Union deployment scope), qwen-audio-4-asr costs $0.00003 per second, the same as Singapore (International). Output is not billed in any of these regions.",U,checked=D18),
  ])
