"""Cutback / shutdown / acquisition events. Facts only from official pages (or a clearly labeled press report).
Never invent dates. If an end date is only in third-party guides, list it under unverified."""
CHECKED = "2026-12-05"

EVENT_TYPES = {
    "service_shutdown": "Service shutdown",
    "acquisition_merger": "Acquisition or merger",
    "free_tier_removed": "Free tier removed",
    "feature_removed": "Feature or model removed",
    "sharp_price_increase": "Sharp price increase",
}

SORA = "https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation"
PLAY_WB = "https://web.archive.org/web/20260310162301/https://play.ht/"
TC = "https://techcrunch.com/2025/07/13/meta-acquires-voice-startup-play-ai/"
FLOW = "https://support.google.com/flow/answer/16526234?hl=en"

EVENTS = [
    {
        "id": "sora-shutdown",
        "slug": "sora-shutdown",
        "types": ["service_shutdown"],
        "tool_id": "sora",
        "tool_name": "OpenAI Sora",
        "category": "video",
        "subtype": "generator",
        "title": "OpenAI discontinued the Sora web app and the Sora API",
        "date_published": "2026-04-26",
        "date_modified": CHECKED,
        "alert": {"tools": ["sora"], "categories": ["video"], "email": True, "note": "Future alerts: notify subscribers who follow Sora or AI video."},
        "dates": [
            {
                "date": "2026-04-26",
                "label": "Sora web and app experiences discontinued",
                "source_url": SORA,
                "evidence": "The Sora web and app experiences were discontinued on April 26, 2026.",
                "checked_at": CHECKED,
            },
            {
                "date": "2026-09-24",
                "label": "Sora API discontinued",
                "source_url": SORA,
                "evidence": "The Sora API was discontinued on September 24, 2026.",
                "checked_at": CHECKED,
            },
        ],
        "what_happened": [
            {
                "text": "OpenAI's help article “What to know about the Sora discontinuation” states that the Sora web and app experiences were discontinued on April 26, 2026, and that the Sora API was discontinued on September 24, 2026.",
                "source_url": SORA,
                "checked_at": CHECKED,
            },
            {
                "text": "The same article says that after Sora is discontinued, and after any final export window passes (if OpenAI is able to offer one), OpenAI will permanently delete any data associated with use of Sora.",
                "source_url": SORA,
                "checked_at": CHECKED,
            },
            {
                "text": "For refund questions, OpenAI points to its ChatGPT subscription refund help page. It also notes that any purchased ChatGPT/Sora credits can still be used for Codex.",
                "source_url": SORA,
                "checked_at": CHECKED,
            },
        ],
        "export": {
            "status": "official",
            "source_url": SORA,
            "checked_at": CHECKED,
            "evidence": "You can export content you created in Sora by going to sora.chatgpt.com/sunset and clicking on Export. You'll get an email when it's ready.",
            "steps": [
                "Go to sora.chatgpt.com/sunset (the address given in OpenAI's help article).",
                "Click Export.",
                "Wait for an email from OpenAI saying the export is ready.",
            ],
            "notes": [
                "OpenAI recommends exporting Sora content as soon as possible.",
                "If a final export window is offered, OpenAI says it will notify users by email before it begins. No calendar end date for that window is stated in the article we read.",
                "On 2026-12-05 a direct request to https://sora.chatgpt.com/sunset returned HTTP 403 without a login, so we could not re-read the export page itself. The steps above are only from the official help article.",
            ],
        },
        "replacement_tool_ids": ["runway", "luma", "pika", "kling", "google-flow", "hailuo", "pixverse", "wan"],
        "replacement_intro": "OpenAI does not name a replacement for Sora. Below are other AI video generators in our data with a verified cost per second, calculated from each vendor's own pricing page. They are not official substitutes: models, resolution, audio, watermarks and licenses differ. We do not rank quality.",
        "unverified": [],
        "sources": [
            {"url": SORA, "kind": "official_help", "fetch_method": "curl", "status": "ok", "checked_at": CHECKED, "snapshot": "events/sora_disc"},
        ],
    },
    {
        "id": "playht-shutdown",
        "slug": "playht-shutdown",
        "types": ["acquisition_merger", "service_shutdown"],
        "tool_id": "playht",
        "tool_name": "PlayHT (PlayAI)",
        "category": "voice",
        "subtype": "tts",
        "title": "PlayHT’s site says the service has shut down; Meta acquired Play AI",
        "date_published": "2025-07-13",
        "date_modified": CHECKED,
        "alert": {"tools": ["playht"], "categories": ["voice"], "email": True, "note": "Future alerts: notify subscribers who follow PlayHT or AI voice."},
        "dates": [
            {
                "date": "2025-07-13",
                "label": "TechCrunch reports Meta acquired Play AI, citing a Meta spokesperson via Bloomberg",
                "source_url": TC,
                "evidence": "A Meta spokesperson has confirmed the acquisition, according to Bloomberg, which also reports that an internal memo stated that the “entire PlayAI team” will be joining the company next week.",
                "checked_at": CHECKED,
                "note": "This is a press report, not a post on PlayHT's or Meta's own site. Financial terms were not disclosed.",
            },
            {
                "date": None,
                "label": "Official homepage banner: service shut down (no date on the page)",
                "source_url": PLAY_WB,
                "evidence": "We have shut down the service. Thank you for being part of our journey.",
                "checked_at": CHECKED,
                "note": "Read from the Internet Archive snapshot of https://play.ht/ captured 2026-03-10 16:23:01 UTC. The banner itself does not give a shutdown day.",
            },
        ],
        "what_happened": [
            {
                "text": "An Internet Archive snapshot of PlayHT's homepage (play.ht), captured on 10 March 2026, shows this official line at the top of the page: “We have shut down the service. Thank you for being part of our journey.”",
                "source_url": PLAY_WB,
                "checked_at": CHECKED,
            },
            {
                "text": "On 13 July 2025 TechCrunch published “Meta acquires voice startup Play AI.” It reports that a Meta spokesperson confirmed the acquisition, according to Bloomberg, and that an internal memo said the entire PlayAI team would join Meta the following week. Terms were not disclosed. We did not find a matching announcement on a Meta or PlayHT official newsroom page.",
                "source_url": TC,
                "checked_at": CHECKED,
            },
            {
                "text": "On 5 December 2026 a direct HTTPS request to https://play.ht/ and https://play.ht/pricing/ failed with a TLS connection error (no HTTP status). The API documentation host docs.play.ht still responded with HTTP 200 and served API reference pages; we found no shutdown notice and no data-export instructions on the pages we read there.",
                "source_url": "https://docs.play.ht/reference/api-getting-started",
                "checked_at": CHECKED,
            },
        ],
        "export": {
            "status": "not_found",
            "source_url": "https://docs.play.ht/reference/api-getting-started",
            "checked_at": CHECKED,
            "evidence": None,
            "steps": [],
            "notes": [
                "We did not find official PlayHT documentation that explains how to export audio, cloned voices or account data. We will not invent steps.",
                "docs.play.ht was still serving API reference pages on 2026-12-05, without a shutdown or export notice in the text we captured.",
            ],
        },
        "replacement_tool_ids": ["elevenlabs", "cartesia", "murf", "google-tts", "amazon-polly"],
        "replacement_intro": "PlayHT did not name an official successor product on the pages we could read. Below are other text-to-speech tools in our data with a verified cost per minute or per 1,000 characters, from each vendor's own pricing page. They are not official substitutes. We do not rank voice quality.",
        "unverified": [
            "A complete shutdown date of 31 December 2025 appears in third-party migration guides and in earlier research notes. We have not found that date on a PlayHT or Meta official page, so we do not treat it as verified.",
            "We have not confirmed whether customers were offered refunds or an export window.",
        ],
        "sources": [
            {"url": PLAY_WB, "kind": "official_homepage_archive", "fetch_method": "webfetch", "status": "ok_rendered", "checked_at": CHECKED, "note": "Internet Archive snapshot of play.ht, 2026-03-10 16:23:01 UTC", "snapshot": "events/playht_wayback_20260310_note"},
            {"url": TC, "kind": "press_report", "fetch_method": "curl", "status": "ok", "checked_at": CHECKED, "snapshot": "events/techcrunch_playai"},
            {"url": "https://play.ht/", "kind": "live_site", "fetch_method": "curl", "status": "connection_failed", "checked_at": CHECKED, "note": "TLS unexpected EOF, no HTTP status"},
            {"url": "https://docs.play.ht/reference/api-getting-started", "kind": "docs", "fetch_method": "curl", "status": "ok", "checked_at": CHECKED, "snapshot": "events/playht_docs"},
        ],
    },
    {
        "id": "veo-3-1-fast-quality-retired",
        "slug": "veo-3-1-fast-quality-retired-in-flow",
        "types": ["feature_removed"],
        "tool_id": "google-flow",
        "tool_name": "Google Flow / Veo",
        "category": "video",
        "subtype": "generator",
        "title": "Google retired Veo 3.1 Fast and Quality in Flow",
        "date_published": "2026-12-05",
        "date_modified": CHECKED,
        "alert": {"tools": ["google-flow"], "categories": ["video"], "email": True, "note": "Future alerts: notify subscribers who follow Google Flow or AI video."},
        "dates": [
            {
                "date": "2026-12-05",
                "label": "Veo 3.1 Fast, Veo 3.1 Quality and Omni Flash 1.1 retired in Google Flow",
                "source_url": FLOW,
                "evidence": "On December 5, 2026, Veo 3.1 Fast, Veo 3.1 Quality, and Omni Flash 1.1 will be retired. Until then, you can generate with these models at standard credit rates while transitioning your workflows to Omni Flash 1.2 or Veo 3.1 Lite.",
                "checked_at": CHECKED,
            },
        ],
        "what_happened": [
            {
                "text": "Google's Flow help article “Manage your Google Flow credits” states that on December 5, 2026, Veo 3.1 Fast, Veo 3.1 Quality, and Omni Flash 1.1 will be retired. It tells users to move workflows to Omni Flash 1.2 or Veo 3.1 Lite.",
                "source_url": FLOW,
                "checked_at": CHECKED,
            },
            {
                "text": "The same article says Veo Extend was already retired on November 5, 2026, and that extending a video in Flow requires a Google AI Plus, Pro or Ultra subscription and Omni Flash 1.2.",
                "source_url": FLOW,
                "checked_at": CHECKED,
            },
        ],
        "export": {
            "status": "not_applicable",
            "source_url": FLOW,
            "checked_at": CHECKED,
            "evidence": None,
            "steps": [],
            "notes": ["This is a model retirement inside Google Flow, not a shutdown of the Flow product. Google's help page we read does not describe a special export step for these models."],
        },
        "replacement_tool_ids": ["google-flow"],
        "replacement_same_vendor": True,
        "replacement_intro": "Google's own help page names Omni Flash 1.2 and Veo 3.1 Lite as the models to move to. Their Flow credit rates and the Gemini API price we verified are listed below. Other video generators are included only as independent options, not as Google-endorsed substitutes.",
        "replacement_extra_tool_ids": ["runway", "luma", "pika", "kling"],
        "unverified": [],
        "sources": [
            {"url": FLOW, "kind": "official_help", "fetch_method": "curl", "status": "ok", "checked_at": CHECKED, "snapshot": "flow_credits"},
        ],
    },
]
