import toolsJson from '../../../data/tools.json';
import costsJson from '../../../data/costs.json';
import historyJson from '../../../data/history.json';
import eventsJson from '../../../data/events.json';
import indexHistoryJson from '../../../data/index_history.json';
import indexCurrentJson from '../../../data/index_current.json';

export type Plan = { under_review?: boolean; review_reason?: string; id: string; name: string; billing: string; price: number | null; currency: string; list_price: number | null; promo_price: number | null; promo_note: string | null; promo_ends: string | null; credits_per_month: number | null; credit_unit: string; source_url: string; evidence: string; checked_at: string; note: string | null };
export type Rate = { id: string; label: string; per: string; credits: number | null; money: number | null; currency: string; approx: boolean; source_url: string; evidence: string; checked_at: string; model?: string; resolution?: string };
export type Source = { url: string; kind: string; fetch_method: string; status: string; note: string | null; checked_at: string };
export type Tool = { short?: string; under_review?: boolean; review_reason?: string; id: string; name: string; category: CatKey; categories: string[]; subtype: string; website: string; status: string; sources: Source[]; plans: Plan[]; rates: Rate[]; gotchas: { text: string; source_url: string }[]; affiliate: { allowed: boolean; url: string | null; note: string }; notes?: string; review_flags?: string[] };
export type Cost = { under_review?: boolean; review_reason?: string; id: string; tool_id: string; label: string; unit: string; method: string; value: number; currency: string; formula: string; approx: boolean; per_minute: number | null; per_second: number | null; plan_name: string | null; plan_billing: string | null; headline: boolean; assumptions: string; promo: boolean; source_url: string; checked_at: string };
export type EventDate = { date: string | null; label: string; source_url: string; evidence: string; checked_at: string; note?: string };
export type SiteEvent = {
  id: string; slug: string; types: string[]; type_labels: string[]; tool_id: string; tool_name: string;
  category: 'video' | 'voice' | 'image'; subtype: string; title: string; date_published: string; date_modified: string;
  url: string; alert: { tools: string[]; categories: string[]; email: boolean; note?: string };
  dates: EventDate[]; what_happened: { text: string; source_url: string; checked_at: string }[];
  export: { status: string; source_url: string; checked_at: string; evidence: string | null; steps: string[]; notes: string[] };
  replacement_tool_ids: string[]; replacement_extra_tool_ids?: string[]; replacement_intro: string; replacement_same_vendor?: boolean;
  unverified: string[]; sources: Source[];
};

export const tools: Tool[] = (toolsJson as any).tools;
export const discontinued: any[] = (toolsJson as any).discontinued;
export const allCosts: Cost[] = (costsJson as any).costs;
/** Public costs: rows flagged under_review (ambiguous vendor figures) are NEVER ranked, headlined or exported. Use costsFor(id, true) to list them with their reason. */
export const costs: Cost[] = allCosts.filter((c) => !c.under_review);
export const history: any[] = (historyJson as any).entries;
export const events: SiteEvent[] = (eventsJson as any).events;
export const CHECKED: string = (toolsJson as any).checked_at;

export const CAT = {
  video: { slug: 'ai-video', name: 'AI Video', unit: 'video_second', unitLabel: 'per second of video' },
  voice: { slug: 'ai-voice', name: 'AI Voice', unit: 'audio_minute', unitLabel: 'per minute of speech' },
  image: { slug: 'ai-image', name: 'AI Image', unit: 'image', unitLabel: 'per image' },
  music: { slug: 'ai-music', name: 'AI Music', unit: 'song', unitLabel: 'per song' },
  stt: { slug: 'speech-to-text', name: 'Speech to Text', unit: 'audio_hour', unitLabel: 'per hour of audio transcribed' },
  coding: { slug: 'ai-coding', name: 'AI Coding Assistants', unit: 'seat_month', unitLabel: 'per seat per month' },
  '3d': { slug: 'ai-3d', name: 'AI 3D Generation', unit: 'model_3d', unitLabel: 'per 3D model' },
} as const;
export type CatKey = 'video' | 'voice' | 'image' | 'music' | 'stt' | 'coding' | '3d';
/** Categories added on 2026-12-11 (music, speech to text, coding, 3D). */
export const NEW_CATS = ['music', 'stt', 'coding', '3d'] as const;
/** Units per category, in display order (first = main unit). */
export const CAT_UNITS: Record<CatKey, string[]> = { video: ['video_second', 'video_minute'], voice: ['audio_minute', 'per_1k_chars'], image: ['image'], music: ['song', 'music_minute'], stt: ['audio_hour'], coding: ['seat_month'], '3d': ['model_3d'] };
/** 'second of video' etc., for sentences like "cost per {word}" */
export const UNIT_WORD: Record<CatKey, string> = { video: 'second of video', voice: 'minute of audio', image: 'image', music: 'song', stt: 'hour of audio transcribed', coding: 'seat per month', '3d': '3D model' };
export const ONE_UNIT: Record<CatKey, string> = { video: 'one second of video', voice: 'one minute of speech', image: 'one image', music: 'one song', stt: 'one hour of transcription', coding: 'one seat per month', '3d': 'one 3D model' };
/** Newest check date among a category's tools (new categories were checked later than the site-wide date). */
export const catChecked = (cat: CatKey) => tools.filter((t) => t.categories.includes(cat)).map((t) => t.sources[0]?.checked_at || CHECKED).sort().pop() || CHECKED;
export const SUB: Record<string, string> = { generator: 'AI video generators', avatar: 'AI avatar video', editor: 'AI video editors', tts: 'Text to speech', image: 'Image generators', music: 'AI music generators', stt: 'Speech-to-text APIs', stt_app: 'Transcription apps', coding: 'AI coding assistants', '3d': '3D model generators', lipsync: 'AI lipsync & dubbing video' };

export const toolById = (id: string) => tools.find((t) => t.id === id);
/** Short display name for titles (falls back to the full name). */
/** Group label for mid-sentence use: lowercase, but keep the acronym 'AI' capitalised ('AI video generators'). */
export const groupPhrase = (g: string) => g.toLowerCase().replace(/\bai\b/g, 'AI').replace(/\bapis\b/g, 'APIs');
export const shortName = (t: Tool) => t.short || t.name;
export const toolUrl = (t: Tool) => `/${CAT[t.category].slug}/${t.id}/pricing/`;
export const altUrl = (t: Tool) => `/${CAT[t.category].slug}/${t.id}-alternatives/`;
export const eventUrl = (e: SiteEvent) => `/shutdowns/${e.slug}/`;
export const eventsForTool = (id: string) => events.filter((e) => e.tool_id === id);
export const costsFor = (id: string, withReview = false) => (withReview ? allCosts : costs).filter((c) => c.tool_id === id);
export const headline = (id: string) => costsFor(id).find((c) => c.headline) || costsFor(id)[0];
export const reviewedPlans = (t: Tool) => t.plans.filter((p) => p.under_review);
export const publicPlans = (t: Tool) => t.plans.filter((p) => !p.under_review);
export const lastChecked = (t: Tool) => t.sources[0]?.checked_at || CHECKED;

export function money(v: number | null | undefined, cur = 'USD') {
  if (v === null || v === undefined) return '—';
  const sym = cur === 'USD' ? '$' : cur === 'GBP' ? '£' : cur === 'EUR' ? '€' : cur + ' ';
  const digits = v >= 10 ? 2 : v >= 1 ? 2 : v >= 0.1 ? 3 : 4;
  return sym + v.toFixed(digits).replace(/(\.\d*?[1-9])0+$/, '$1').replace(/\.0+$/, '');
}
export const UNIT_LABEL: Record<string, string> = { video_second: '/ sec of video', video_minute: '/ min of video', image: '/ image', audio_minute: '/ min of audio', per_1k_chars: '/ 1K characters', song: '/ song', music_minute: '/ min of music', audio_hour: '/ hour of audio', seat_month: '/ seat / month', model_3d: '/ 3D model' };
export function minPlanPrice(t: Tool) {
  const p = t.plans.filter((p) => !p.under_review && p.price && p.price > 0 && p.currency === 'USD');
  return p.length ? Math.min(...p.map((x) => x.price as number)) : null;
}
export const hasFree = (t: Tool) => t.plans.some((p) => p.price === 0 && p.billing !== 'trial');
export const STATUS_LABEL: Record<string, string> = { verified: 'Verified', partial: 'Partly verified', missing: 'Prices not public / not captured' };

export function rowsForUnit(unit: string, filter: (t: Tool) => boolean = () => true) {
  return costs.filter((c) => c.unit === unit && toolById(c.tool_id) && filter(toolById(c.tool_id)!));
}
/**
 * Hedra only publishes avatar-API rates (talking avatar from an image and audio), so it is kept out of the
 * general text-to-video rankings and shown with the avatar tools instead (per minute, from the stored per_minute value).
 */
export const AVATAR_API_ONLY = new Set(['hedra']);
export const isAvatarApiOnly = (toolId: string) => AVATAR_API_ONLY.has(toolId);
/** General text-to-video rows: like rowsForUnit but without avatar-API-only tools. */
export function videoRows(filter: (t: Tool) => boolean = () => true) {
  return rowsForUnit('video_second', (t) => !isAvatarApiOnly(t.id) && filter(t));
}
/** Hedra's avatar-API rows expressed per finished minute (stored per_minute), for the avatar-video tables. */
export function avatarApiRows(): Cost[] {
  return costs.filter((c) => isAvatarApiOnly(c.tool_id) && c.unit === 'video_second' && c.per_minute != null)
    .map((c) => ({ ...c, unit: 'video_minute', value: c.per_minute as number, per_minute: null }));
}

/** Pairs only inside one subtype, and only when both tools have plans or a unit cost (no thin pages). */
export const VS_PAIRS: [string, string][] = [
  ['kling', 'runway'], ['kling', 'luma'], ['luma', 'runway'], ['pika', 'runway'], ['hailuo', 'kling'],
  ['pika', 'luma'], ['google-flow', 'runway'], ['pixverse', 'kling'], ['wan', 'kling'],
  ['heygen', 'synthesia'], ['colossyan', 'synthesia'],
  ['invideo', 'pictory'],
  ['elevenlabs', 'murf'], ['cartesia', 'elevenlabs'], ['elevenlabs', 'openai-tts'],
  ['flux-bfl', 'midjourney'], ['ideogram', 'midjourney'], ['adobe-firefly', 'midjourney'], ['ideogram', 'leonardo'], ['leonardo', 'midjourney'],
  // wave 2 (SEO growth): only pairs inside one subtype; vsThin() keeps pairs without comparable data out of the index
  ['dreamina', 'kling'], ['higgsfield', 'runway'], ['google-flow', 'kling'], ['hailuo', 'runway'],
  ['colossyan', 'heygen'], ['invideo', 'opusclip'],
  ['elevenlabs', 'speechify'], ['amazon-polly', 'google-tts'], ['cartesia', 'openai-tts'],
  ['flux-bfl', 'ideogram'], ['gemini-image', 'ideogram'],
  // wave 3 (new categories, 2026-12-11)
  ['suno', 'udio'], ['stable-audio', 'suno'], ['mubert', 'suno'],
  ['assemblyai', 'deepgram'], ['deepgram', 'openai-whisper'], ['assemblyai', 'openai-whisper'], ['elevenlabs-scribe', 'openai-whisper'], ['deepgram', 'google-stt'],
  ['cursor', 'github-copilot'], ['claude-code', 'cursor'], ['github-copilot', 'windsurf'], ['claude-code', 'github-copilot'], ['cursor', 'windsurf'],
  ['meshy', 'tripo'], ['rodin', 'tripo'],
  ['elai', 'synthesia'], ['ai-studios', 'heygen'], ['heygen', 'tavus'],
  // wave 4 (2026-12-15, long-tail SEO): obvious missing pairs inside one subtype; vsThin() still keeps pairs without public numbers out of the index
  ['flux-video', 'runway'], ['flux-video', 'kling'], ['flux-video', 'google-flow'], ['kling', 'pika'], ['hailuo', 'pika'], ['google-flow', 'luma'],
  ['hailuo', 'luma'], ['pixverse', 'runway'], ['google-flow', 'pika'], ['hailuo', 'pixverse'], ['runway', 'wan'], ['higgsfield', 'kling'], ['flux-video', 'luma'],
  ['elai', 'heygen'], ['synthesia', 'tavus'], ['ai-studios', 'synthesia'], ['colossyan', 'elai'], ['d-id', 'heygen'], ['d-id', 'synthesia'], ['captions', 'heygen'], ['ai-studios', 'colossyan'], ['elai', 'tavus'], ['ai-studios', 'tavus'],
  ['invideo', 'veed'], ['fliki', 'invideo'], 
  ['elevenlabs', 'google-tts'], ['amazon-polly', 'elevenlabs'], ['cartesia', 'murf'], ['murf', 'speechify'], ['google-tts', 'openai-tts'], ['amazon-polly', 'openai-tts'], ['cartesia', 'google-tts'], ['murf', 'openai-tts'],
  ['gemini-image', 'midjourney'], ['flux-bfl', 'gemini-image'], ['midjourney', 'recraft'], ['ideogram', 'recraft'], ['adobe-firefly', 'ideogram'], ['flux-bfl', 'recraft'], ['adobe-firefly', 'flux-bfl'], ['gemini-image', 'recraft'], ['adobe-firefly', 'gemini-image'],
  ['eleven-music', 'suno'], ['mubert', 'stable-audio'],
  ['deepgram', 'rev-ai'], ['assemblyai', 'rev-ai'], ['gemini-transcribe', 'openai-whisper'], ['deepgram', 'elevenlabs-scribe'], ['assemblyai', 'google-stt'], ['assemblyai', 'elevenlabs-scribe'], ['google-stt', 'openai-whisper'], ['assemblyai', 'gemini-transcribe'], ['deepgram', 'gemini-transcribe'],
  ['bolt', 'replit'], ['claude-code', 'windsurf'], ['cursor', 'replit'],
  // wave 5 (2026-12-15): remaining same-subtype pairs where both tools have a rankable cost in the same unit and currency (Hedra excluded: its priced rows are avatar-API rates, not comparable with video generators) (vsThin() still guards the index)
  ['adobe-firefly', 'recraft'], ['ai-studios', 'd-id'], ['ai-studios', 'elai'], ['amazon-polly', 'murf'], ['bolt', 'claude-code'], ['bolt', 'cursor'], ['bolt', 'github-copilot'], ['bolt', 'windsurf'], ['capcut', 'invideo'], ['claude-code', 'replit'], ['colossyan', 'd-id'], ['colossyan', 'tavus'], ['d-id', 'elai'], ['d-id', 'tavus'], ['elevenlabs-scribe', 'gemini-transcribe'], ['elevenlabs-scribe', 'google-stt'], ['elevenlabs-scribe', 'rev-ai'], ['flux-video', 'hailuo'], ['flux-video', 'pika'], ['flux-video', 'pixverse'], ['gemini-transcribe', 'google-stt'], ['gemini-transcribe', 'rev-ai'], ['github-copilot', 'replit'], ['google-flow', 'hailuo'], ['google-flow', 'pixverse'], ['google-stt', 'rev-ai'], ['google-tts', 'murf'], ['luma', 'pixverse'], ['meshy', 'rodin'], ['mubert', 'udio'], ['openai-whisper', 'rev-ai'], ['pika', 'pixverse'], ['replit', 'windsurf'], ['stable-audio', 'udio'],
];
export const vsSlug = (a: string, b: string) => [a, b].sort().join('-vs-');
export function vsThin(a: Tool, b: Tool) {
  // both sides need real, public numbers (priced plans that are not under review, or computed unit costs)
  const priced = (t: Tool) => publicPlans(t).some((p) => p.price !== null && p.price > 0);
  const numbers = (t: Tool) => t.status !== 'missing' && (priced(t) || costsFor(t.id).length > 0);
  return !(numbers(a) && numbers(b));
}

/** Alternatives pages that existed before 2026-12-15 (kept live even when the tool itself is under review). */
export const LEGACY_ALT_IDS = ['runway', 'kling', 'luma', 'pixverse', 'dreamina', 'heygen', 'synthesia', 'invideo', 'capcut', 'elevenlabs', 'midjourney', 'leonardo', 'pika', 'hailuo', 'google-flow', 'colossyan', 'murf', 'ideogram'];
/** A tool has real public numbers: a priced, non-review plan or a public cost row. */
export const hasNumbers = (t: Tool) => t.status !== 'missing' && (publicPlans(t).some((p) => p.price !== null && p.price > 0) || costsFor(t.id).length > 0);
/** Peer groups for alternatives. Transcription apps and STT APIs share one unit (hour of audio), so they are compared with each other. */
const ALT_GROUP: Record<string, string[]> = { stt_app: ['stt_app', 'stt'], stt: ['stt', 'stt_app'] };
export function peers(t: Tool) {
  return tools.filter((x) => x.id !== t.id && x.subtype === t.subtype && x.status !== 'missing' && (x.plans.length > 0 || costsFor(x.id).length > 0));
}
/** Peers used on alternatives pages: same subtype group, with public numbers. */
export function altPeers(t: Tool) {
  const g = ALT_GROUP[t.subtype] || [t.subtype];
  return tools.filter((x) => x.id !== t.id && g.includes(x.subtype) && hasNumbers(x) && !(t.subtype === 'generator' && isAvatarApiOnly(x.id)));
}
/** Every published tool with public numbers gets an alternatives page; tools under review only if the page already existed. */
export const ALT_IDS = tools.filter((t) => !['qwen-image', 'qwen-audio-asr'].includes(t.id)).filter((t) => LEGACY_ALT_IDS.includes(t.id) || (t.status !== 'missing' && !t.under_review && hasNumbers(t) && altPeers(t).length >= 3)).map((t) => t.id);
export const hasAltPage = (t: Tool) => ALT_IDS.includes(t.id);
export function altThin(t: Tool) {
  return t.status === 'missing' || altPeers(t).length < 3;
}
/** Rankable rows: public, USD, not promotional. */
export const rankRows = (id: string, unit: string) => costs.filter((c) => c.tool_id === id && c.unit === unit && c.currency === 'USD' && !c.promo);
export const lowestRow = (id: string, unit: string) => rankRows(id, unit).sort((a, b) => a.value - b.value)[0] || null;
/** The unit most of a tool's alternatives publish (ties: category order). Null when nobody has a unit cost. */
export function altUnit(t: Tool): string | null {
  const group = [t, ...altPeers(t)];
  const units = [...new Set([...CAT_UNITS[t.category], ...costs.filter((c) => group.some((g) => g.id === c.tool_id)).map((c) => c.unit)])].filter((u) => CAT_UNITS[t.category].includes(u as any));
  let best: string | null = null, n = 0;
  for (const u of units) { const k = group.filter((g) => rankRows(g.id, u).length > 0).length; if (k > n) { best = u; n = k; } }
  return best;
}
export type AltEntry = { t: Tool; best: Cost | null; minPlan: number | null; free: boolean };
/** Alternatives ranked by lowest verified cost per unit (then by lowest paid plan for tools without a unit cost). Data order only, no quality scores, no commission weighting. */
export function altRanking(t: Tool): { unit: string | null; self: AltEntry; list: AltEntry[] } {
  const unit = altUnit(t);
  const entry = (x: Tool): AltEntry => ({ t: x, best: unit ? lowestRow(x.id, unit) : null, minPlan: minPlanPrice(x), free: hasFree(x) });
  const list = altPeers(t).map(entry).sort((a, b) => {
    if (a.best && b.best) return a.best.value - b.best.value || a.t.name.localeCompare(b.t.name);
    if (a.best || b.best) return a.best ? -1 : 1;
    if (a.minPlan !== null && b.minPlan !== null) return a.minPlan - b.minPlan || a.t.name.localeCompare(b.t.name);
    if (a.minPlan !== null || b.minPlan !== null) return a.minPlan !== null ? -1 : 1;
    return a.t.name.localeCompare(b.t.name);
  });
  return { unit, self: entry(t), list };
}
/** VS pair page for two tools, if it exists and is indexable. */
export function vsHref(a: Tool, b: Tool): string | null {
  const p = VS_PAIRS.find(([x, y]) => (x === a.id && y === b.id) || (x === b.id && y === a.id));
  return p && !vsThin(a, b) ? `/${CAT[a.category].slug}/${vsSlug(a.id, b.id)}/` : null;
}

export function offerPriceValidUntil(p: Plan): string | undefined {
  if (p.promo_ends) return p.promo_ends;
  return undefined; // never invent a validity date
}

/** Link a history/change row to a live pricing page or a shutdown event. Never invent a tool. */
export function historyLink(h: { tool_id?: string; event_id?: string; kind?: string }): { href: string; name: string } | null {
  const ev = events.find((e) => e.id === h.event_id) || (h.kind === 'event' ? events.find((e) => e.tool_id === h.tool_id) : undefined);
  const t = h.tool_id ? toolById(h.tool_id) : undefined;
  if (ev) return { href: ev.url, name: ev.tool_name };
  if (t) return { href: toolUrl(t), name: t.name };
  const disc = discontinued.find((d: any) => d.id === h.tool_id);
  if (disc) return { href: ev ? ev.url : '/shutdowns/', name: disc.name };
  return null;
}


// ---- RenderCost AI Price Index (computed in scripts/build_data.py from public, non-promo, non-review USD rows) ----
export type IndexSeries = { label?: string; median: number | null; n: number; min: number | null; max: number | null; n_approx?: number; published?: boolean; api_median: number | null; api_n: number; plan_median: number | null; plan_n: number; cheapest?: { tool: string; value: number; label: string; source_url: string }[] };
export type IndexPoint = { date: string; series: Record<string, IndexSeries> };
export const indexPoints: IndexPoint[] = (indexHistoryJson as any).points;
export const indexCurrent: { date: string; series: Record<string, IndexSeries>; tools: Record<string, { tool_id: string; tool: string; api: boolean; approx: boolean; value: number; label: string; cost_id: string; source_url: string }[]> } = indexCurrentJson as any;

/** ISO 8601 week key like 2026-W49 for a YYYY-MM-DD date (UTC math, no locale). */
export function isoWeek(d: string): { key: string; year: number; week: number; start: string; end: string } {
  const [y, m, day] = d.split('-').map(Number);
  const dt = new Date(Date.UTC(y, m - 1, day));
  const dow = (dt.getUTCDay() + 6) % 7; // Mon=0
  const thu = new Date(dt); thu.setUTCDate(dt.getUTCDate() - dow + 3);
  const year = thu.getUTCFullYear();
  const jan1 = new Date(Date.UTC(year, 0, 1));
  const week = 1 + Math.floor((thu.getTime() - jan1.getTime()) / 86400000 / 7);
  const start = new Date(dt); start.setUTCDate(dt.getUTCDate() - dow);
  const end = new Date(start); end.setUTCDate(start.getUTCDate() + 6);
  const iso = (x: Date) => x.toISOString().slice(0, 10);
  return { key: `${year}-W${String(week).padStart(2, '0')}`, year, week, start: iso(start), end: iso(end) };
}
