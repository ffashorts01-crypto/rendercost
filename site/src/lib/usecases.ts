import { costs, isAvatarApiOnly, toolById, toolUrl, tools, CAT, type CatKey, type Cost, type Tool } from './data';
import { llmModels, modelUrl, type LlmModel } from './llm';

/** "Cheapest AI for <use case>" pages. Every figure = an official unit rate from data/*.json × a stated volume.
 *  Volumes are our stated assumptions (shown on the page), never vendor claims. */
export type UseCase = {
  slug: string; kind: 'unit' | 'llm'; cat: CatKey | 'llm'; unit: string; subtypes?: string[]; apiOnly?: boolean; labelRe?: RegExp;
  volume: number; volumeText: string; unitNoun: string; digits: number;
  title: string; h1: string; desc: string; kicker: string; intro: string;
  assumptions: string[]; excludes: string[]; related: { href: string; name: string }[]; faqExtra: { q: string; a: string }[];
};
export type UcRow = { key: string; tool: string; toolId: string; url: string; label: string; rate: number; approx: boolean; api: boolean; promo: boolean; planPrice: number | null; bill: number; fits: boolean; note: string; src: string; checked: string };

export const USE_CASES: UseCase[] = [
  {
    slug: 'youtube-voiceover', kind: 'unit', cat: 'voice', unit: 'audio_minute', subtypes: ['tts'],
    volume: 40, volumeText: '40 minutes of narration a month (four 10-minute videos)', unitNoun: 'min', digits: 4,
    title: 'Cheapest AI Voice for YouTube Voiceover', h1: 'Cheapest AI voice for YouTube voiceover',
    desc: 'Monthly cost of 40 minutes of AI voiceover for YouTube, computed from official per-minute TTS prices.', kicker: 'YouTube · faceless channels',
    intro: 'A faceless YouTube channel that posts four 10-minute videos a month needs about 40 minutes of finished narration. We multiply that by each tool’s official cost per minute of speech and, for subscriptions, never go below the plan price.',
    assumptions: ['40 minutes of generated speech per month; re-generated takes count as extra minutes.', 'Only text-to-speech tools with a verified cost per minute of audio are ranked. APIs that bill per 1,000 characters are listed on the per-character page instead, because converting characters to minutes needs a speaking-rate guess.', 'Subscription rows: the bill is the plan price or volume × rate, whichever is higher (above the plan allowance you need a bigger plan or top-ups).'],
    excludes: ['Voice cloning add-ons and commercial-licence upgrades', 'Free tiers and trial credits', 'Promotional first-month prices (listed separately, not ranked)', 'Taxes and currency conversion'],
    related: [{ href: '/ai-voice/cost-per-minute/', name: 'AI voice cost per minute' }, { href: '/ai-voice/api-price-per-1k-characters/', name: 'TTS API price per 1,000 characters' }, { href: '/calculators/1-hour-voiceover/', name: 'Cost of a 1-hour voiceover' }, { href: '/ai-voice/free/', name: 'Free text-to-speech tools' }],
    faqExtra: [{ q: 'Can I monetize AI voiceover on YouTube?', a: 'This page compares price only. Commercial-use terms differ by plan and vendor; check the licence section on each tool’s pricing page before you publish.' }],
  },
  {
    slug: 'audiobook-narration', kind: 'unit', cat: 'voice', unit: 'audio_minute', subtypes: ['tts'],
    volume: 600, volumeText: '600 minutes of narration (one 10-hour audiobook) in a month', unitNoun: 'min', digits: 4,
    title: 'Cheapest AI Voice for Audiobook Narration', h1: 'Cheapest AI voice for audiobook narration',
    desc: 'What does it cost to narrate a 10-hour audiobook with AI voices? 600 minutes priced from official per-minute TTS rates.', kicker: 'Audiobooks · long-form',
    intro: 'A 10-hour audiobook is 600 minutes of finished speech. At this volume a subscription’s allowance usually runs out, so the per-minute rate matters more than the plan price.',
    assumptions: ['600 minutes of generated speech in one month; retakes and corrections add minutes.', 'Only tools with a verified cost per minute of audio are ranked.', 'Subscription rows: plan price or volume × rate, whichever is higher.'],
    excludes: ['Audiobook distributor rules on AI narration', 'Mastering, editing and proofing', 'Free tiers and promotional prices (not ranked)', 'Taxes and currency conversion'],
    related: [{ href: '/articles/ai-audiobook-narration-cost/', name: 'AI audiobook narration cost (article)' }, { href: '/ai-voice/cost-per-minute/', name: 'AI voice cost per minute' }, { href: '/calculators/voice-cost/', name: 'Voice cost calculator' }],
    faqExtra: [],
  },
  {
    slug: 'podcast-transcription', kind: 'unit', cat: 'stt', unit: 'audio_hour', subtypes: ['stt', 'stt_app'], labelRe: /^(?!.*(live|stream|realtime|human)).*$/i,
    volume: 4, volumeText: '4 hours of recorded audio a month (four 1-hour episodes)', unitNoun: 'hour', digits: 3,
    title: 'Cheapest AI for Podcast Transcription', h1: 'Cheapest AI for podcast transcription',
    desc: 'Monthly cost of transcribing four 1-hour podcast episodes with speech-to-text APIs and apps, from official per-hour prices.', kicker: 'Podcasts · recorded audio',
    intro: 'A weekly 1-hour podcast means about 4 hours of recorded audio a month. Recorded files can use batch (pre-recorded) rates, which are usually the cheapest tier a vendor sells.',
    assumptions: ['4 hours of pre-recorded audio per month.', 'Batch / pre-recorded rates only: live, streaming and human transcription rows are left out.', 'App rows (subscriptions) are billed at least the plan price.'],
    excludes: ['Speaker labels, summaries and other add-on features priced separately', 'Free tiers and promotional rates (listed separately, not ranked)', 'Taxes'],
    related: [{ href: '/speech-to-text/cheapest/', name: 'Cheapest speech-to-text API' }, { href: '/speech-to-text/', name: 'Speech-to-text pricing' }, { href: '/cheapest-ai-for/live-meeting-transcription/', name: 'Cheapest AI for live meeting transcription' }],
    faqExtra: [],
  },
  {
    slug: 'live-meeting-transcription', kind: 'unit', cat: 'stt', unit: 'audio_hour', subtypes: ['stt', 'stt_app'], labelRe: /(live|stream|realtime|per transcription hour)/i,
    volume: 20, volumeText: '20 hours of live meetings a month (about 5 hours a week)', unitNoun: 'hour', digits: 3,
    title: 'Cheapest AI for Live Meeting Transcription', h1: 'Cheapest AI for live meeting transcription',
    desc: 'Monthly cost of 20 hours of real-time meeting transcription: streaming STT APIs and transcription apps, from official prices.', kicker: 'Meetings · real time',
    intro: 'Live captions and meeting notes need real-time (streaming) transcription, which most APIs price above batch files. We price 20 hours a month, about one hour of meetings per working day.',
    assumptions: ['20 hours of live audio per month.', 'Only streaming / real-time API rows and transcription-app plans are included; batch-only rates are on the podcast page.', 'App rows are billed at least the plan price; above the plan’s allowance you would need a bigger plan.'],
    excludes: ['Meeting-bot or calendar integrations priced separately', 'Free tiers and promotional rates (listed separately, not ranked)', 'Taxes'],
    related: [{ href: '/speech-to-text/', name: 'Speech-to-text pricing' }, { href: '/cheapest-ai-for/podcast-transcription/', name: 'Cheapest AI for podcast transcription' }],
    faqExtra: [],
  },
  {
    slug: 'youtube-thumbnails', kind: 'unit', cat: 'image', unit: 'image',
    volume: 30, volumeText: '30 images a month (one thumbnail per video, daily uploads)', unitNoun: 'image', digits: 3,
    title: 'Cheapest AI Image Generator for YouTube Thumbnails', h1: 'Cheapest AI image generator for YouTube thumbnails',
    desc: 'Monthly cost of 30 AI-generated thumbnails, from official per-image prices of plans and APIs. At low volume plan minimums decide the winner.', kicker: 'Thumbnails · low volume',
    intro: 'Thirty images a month is a small volume, so for subscriptions the plan price, not the per-image rate, usually sets the bill. Pay-as-you-go APIs have no minimum, which changes the ranking compared with a simple cost-per-image list.',
    assumptions: ['30 generated images per month; extra attempts count as extra images.', 'Every verified per-image row (plans and APIs) is included; resolution and quality tiers differ, see the row label.', 'Subscription rows are billed at least the plan price.'],
    excludes: ['Text-in-image quality and editing features', 'Free tiers and promotional prices (not ranked)', 'Taxes'],
    related: [{ href: '/ai-image/cost-per-image/', name: 'AI image cost per image' }, { href: '/calculators/100-product-images/', name: 'Cost of 100 product images' }, { href: '/ai-image/free/', name: 'Free AI image generators' }],
    faqExtra: [],
  },
  {
    slug: 'image-generation-api', kind: 'unit', cat: 'image', unit: 'image', apiOnly: true,
    volume: 10000, volumeText: '10,000 images a month through an API', unitNoun: 'image', digits: 4,
    title: 'Cheapest AI Image API for Apps (10,000 Images a Month)', h1: 'Cheapest image generation API for an app',
    desc: 'Monthly API cost of generating 10,000 images for an app or website, from official per-image API prices.', kicker: 'Apps · API volume',
    intro: 'An app that generates about 330 images a day uses roughly 10,000 a month. Only pay-as-you-go API prices are compared here, since subscription plans are not built for programmatic use.',
    assumptions: ['10,000 images per month via API.', 'API rows only (no subscription plans).', 'List prices; volume or enterprise discounts are not assumed.'],
    excludes: ['Storage, bandwidth and moderation costs', 'Promotional rates (not ranked)', 'Taxes'],
    related: [{ href: '/ai-image/cheapest-api/', name: 'Cheapest AI image API' }, { href: '/ai-image/cost-per-image/', name: 'AI image cost per image' }],
    faqExtra: [],
  },
  {
    slug: 'short-ad-videos', kind: 'unit', cat: 'video', unit: 'video_second', subtypes: ['generator'],
    volume: 360, volumeText: '8 ads of 15 seconds a month, 3 attempts each (360 seconds generated)', unitNoun: 'sec', digits: 3,
    title: 'Cheapest AI Video Generator for Short Ad Videos', h1: 'Cheapest AI video generator for short ad videos',
    desc: 'Monthly cost of eight 15-second AI video ads with three attempts each, from official per-second prices of plans and APIs.', kicker: 'Ads · 15-second spots',
    intro: 'A small business testing eight 15-second ads a month, with three generations per ad to get a usable take, pays for 360 seconds of video. We price that volume on every generator with a verified cost per second.',
    assumptions: ['360 generated seconds per month (8 × 15 s × 3 attempts).', 'AI video generators only; editors and avatar tools bill differently.', 'Resolution, audio and model differ by row; see the label. Subscription rows are billed at least the plan price.'],
    excludes: ['Voiceover, music and editing', 'Free tiers and promotional prices (not ranked)', 'Taxes'],
    related: [{ href: '/ai-video/cheapest/', name: 'Cheapest AI video generator' }, { href: '/ai-video/cost-per-second/', name: 'AI video cost per second' }, { href: '/calculators/30-shorts-per-month/', name: 'Cost of 30 Shorts a month' }, { href: '/ai-video/cheapest-api/', name: 'Cheapest AI video API' }],
    faqExtra: [],
  },
  {
    slug: 'training-videos', kind: 'unit', cat: 'video', unit: 'video_minute', subtypes: ['avatar'],
    volume: 20, volumeText: '20 minutes of finished avatar video a month (four 5-minute modules)', unitNoun: 'min', digits: 3,
    title: 'Cheapest AI Avatar Tool for Training Videos', h1: 'Cheapest AI avatar video tool for training videos',
    desc: 'Monthly cost of 20 minutes of AI avatar training video, from official per-minute prices and plan allowances.', kicker: 'Training · onboarding',
    intro: 'Four 5-minute training modules a month is 20 minutes of finished avatar video. Avatar tools sell minutes inside plans or per minute through an API; we put both on one monthly figure.',
    assumptions: ['20 minutes of finished avatar video per month.', 'Only avatar tools with a verified cost per minute are ranked.', 'Subscription rows are billed at least the plan price.'],
    excludes: ['Custom avatar creation fees', 'Translation and dubbing add-ons', 'Free tiers and promotional prices (not ranked)', 'Taxes'],
    related: [{ href: '/ai-video/cheapest-avatar/', name: 'Cheapest AI avatar video' }, { href: '/ai-video/avatars/', name: 'AI avatar video pricing' }, { href: '/ai-video/free-avatar-video/', name: 'Free AI avatar video' }],
    faqExtra: [],
  },
  {
    slug: 'background-music', kind: 'unit', cat: 'music', unit: 'song',
    volume: 20, volumeText: '20 tracks a month (background music for videos)', unitNoun: 'track', digits: 3,
    title: 'Cheapest AI Music Generator for Background Music', h1: 'Cheapest AI music generator for video background music',
    desc: 'Monthly cost of 20 AI-generated background tracks, from official per-track prices of AI music plans.', kicker: 'Background music · creators',
    intro: 'A creator who needs a fresh background track for each of 20 videos a month generates at least 20 songs. We price that on every music tool with a verified cost per song or track.',
    assumptions: ['20 generated tracks per month.', 'Per-song / per-track rows only; per-minute API pricing is listed on the music hub.', 'Subscription rows are billed at least the plan price.'],
    excludes: ['Licensing differences between plans (check each pricing page)', 'Free tiers and promotional prices (not ranked)', 'Taxes'],
    related: [{ href: '/ai-music/cheapest/', name: 'Cheapest AI music generator' }, { href: '/ai-music/', name: 'AI music pricing' }],
    faqExtra: [],
  },
  {
    slug: 'coding-team', kind: 'unit', cat: 'coding', unit: 'seat_month',
    volume: 5, volumeText: '5 developer seats for one month', unitNoun: 'seat', digits: 2,
    title: 'Cheapest AI Coding Assistant for a 5-Person Team', h1: 'Cheapest AI coding assistant for a team of five',
    desc: 'Monthly cost of 5 seats on each AI coding assistant, from official per-seat prices.', kicker: 'Dev teams · 5 seats',
    intro: 'For a five-developer team the bill is simply five times the seat price, so the ranking follows the per-seat price. Usage limits and team features differ by tier; read the label before choosing.',
    assumptions: ['5 seats on the same tier for one month.', 'Every verified per-seat price is included, individual and team tiers alike.', 'Usage-based overages are not included.'],
    excludes: ['Usage overages and premium-request fees', 'Annual-commitment discounts not shown as a monthly price', 'Taxes'],
    related: [{ href: '/ai-coding/cheapest/', name: 'Cheapest AI coding assistant' }, { href: '/ai-coding/', name: 'AI coding assistant pricing' }],
    faqExtra: [{ q: 'Can I buy individual plans for a team?', a: 'Vendors set their own rules for team use of individual plans. Team and business tiers are labeled in the table; check the vendor’s terms before buying seats.' }],
  },
  {
    slug: 'customer-support-chatbot', kind: 'llm', cat: 'llm', unit: 'chatbot_10k',
    volume: 10000, volumeText: '10,000 messages a month, 1,500 input + 300 output tokens each', unitNoun: 'month', digits: 2,
    title: 'Cheapest LLM API for a Customer Support Chatbot', h1: 'Cheapest LLM API for a customer support chatbot',
    desc: 'Monthly API cost of a support chatbot handling 10,000 messages, computed for every public LLM from official per-token prices.', kicker: 'Support bots · LLM API',
    intro: 'A support chatbot sends the conversation context with every message, so input tokens dominate. We price 10,000 messages a month at 1,500 input and 300 output tokens each on every public model.',
    assumptions: ['10,000 messages per month, 1,500 input + 300 output tokens per message (15M input + 3M output tokens).', 'Standard list prices per 1M tokens; prompt caching and batch discounts are not applied.', 'Models under review are not ranked.'],
    excludes: ['Prompt-cache savings (they can cut input cost a lot)', 'Embeddings, retrieval and hosting', 'Taxes'],
    related: [{ href: '/articles/support-chatbot-cost-per-month-gpt-claude-gemini/', name: 'AI support chatbot cost per month (article)' }, { href: '/llm/cheapest-api/', name: 'Cheapest LLM API' }, { href: '/calculators/llm-cost/', name: 'LLM cost calculator' }],
    faqExtra: [],
  },
];

export const ucUrl = (u: UseCase) => '/cheapest-ai-for/' + u.slug + '/';

function planFor(t: Tool, c: Cost) {
  return t.plans.find((p) => p.name === c.plan_name && p.billing === c.plan_billing && !p.under_review && p.currency === 'USD');
}

function unitRows(u: UseCase, promo: boolean): UcRow[] {
  const out: UcRow[] = [];
  for (const c of costs) {
    if (c.unit !== u.unit || c.currency !== 'USD' || c.promo !== promo) continue;
    const t = toolById(c.tool_id); if (!t || t.status === 'missing') continue;
    if (u.cat !== 'llm' && !t.categories.includes(u.cat)) continue;
    if (u.subtypes && !u.subtypes.includes(t.subtype)) continue;
    if (u.unit === 'video_second' && isAvatarApiOnly(t.id)) continue;
    const api = c.method.startsWith('api');
    if (u.apiOnly && !api) continue;
    if (u.labelRe && !u.labelRe.test(c.label)) continue;
    const planPrice = api ? null : (planFor(t, c)?.price ?? null);
    const vol = c.value * u.volume;
    const fits = !api && planPrice !== null && vol <= planPrice;
    const bill = api || planPrice === null ? vol : Math.max(vol, planPrice);
    const note = api ? 'Pay as you go, no minimum' : planPrice === null ? 'Plan price not captured' : fits ? 'Fits in one plan: you pay the plan price' : 'Above one plan at this rate: bigger plan or top-ups';
    out.push({ key: c.id, tool: t.name, toolId: t.id, url: toolUrl(t), label: c.label, rate: c.value, approx: c.approx, api, promo: c.promo, planPrice, bill, fits, note, src: c.source_url, checked: c.checked_at });
  }
  return out.sort((a, b) => a.bill - b.bill || a.rate - b.rate || a.tool.localeCompare(b.tool));
}

function llmRows(u: UseCase): UcRow[] {
  return llmModels.filter((m: LlmModel) => m.currency === 'USD').map((m) => {
    const bill = m.cost_chatbot_10k; // precomputed in scripts/build_llm.py with the formula in llm.json meta.tasks.chatbot_10k
    return { key: m.id, tool: m.name, toolId: m.id, url: modelUrl(m), label: m.provider_name + ' · $' + m.input + ' in / $' + m.output + ' out per 1M tokens', rate: bill, approx: false, api: true, promo: false, planPrice: null, bill, fits: false, note: 'Pay as you go, no minimum', src: m.source_url, checked: m.checked_at };
  }).sort((a, b) => a.bill - b.bill || a.tool.localeCompare(b.tool));
}

export const ucRows = (u: UseCase) => (u.kind === 'llm' ? llmRows(u) : unitRows(u, false));
export const ucPromoRows = (u: UseCase) => (u.kind === 'llm' ? [] : unitRows(u, true));
/** Indexable only with at least three different tools/models ranked. */
export const ucThin = (u: UseCase) => new Set(ucRows(u).map((r) => r.toolId)).size < 3;
export const ucChecked = (u: UseCase) => ucRows(u).map((r) => r.checked).sort().pop() || '';
export const ucForCat = (cat: string) => USE_CASES.filter((u) => u.cat === cat && !ucThin(u));
/** Best row per tool (the table keeps all rows; summaries count tools). */
export function ucBestPerTool(u: UseCase) {
  const seen = new Set<string>(); return ucRows(u).filter((r) => (seen.has(r.toolId) ? false : (seen.add(r.toolId), true)));
}
export const usd2 = (v: number) => '$' + (v >= 1000 ? Math.round(v).toLocaleString('en-US') : v >= 100 ? v.toFixed(0) : v >= 1 ? v.toFixed(2) : v.toFixed(3).replace(/0$/, ''));
