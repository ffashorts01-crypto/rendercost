import { isAvatarApiOnly } from './data';
import { costs, toolById, toolUrl, money, CHECKED, type Cost } from './data';

/** Task calculators: "what does <job> cost?" answered from verified rows only (public, USD, non-promo, not under review). */
export type TaskInput = { id: string; label: string; min: number; max: number; step: number; value: number; hint?: string };
export type Task = {
  slug: string; unit: 'video_second' | 'audio_minute' | 'image'; subtype?: string;
  title: string; h1: string; desc: string; lead: string; kicker: string;
  inputs: TaskInput[]; mult: number; volumeNoun: string; unitNoun: string; perUnitDigits: number;
  assumptions: string[]; excludes: string[]; hub: { href: string; name: string }; related: { href: string; name: string }[];
  faqExtra: { q: string; a: string }[];
};

export const TASKS: Task[] = [
  {
    slug: '30-shorts-per-month', unit: 'video_second', subtype: 'generator',
    title: 'Cost of 30 AI-generated Shorts a month (2026): cheapest video generator',
    h1: 'What do 30 AI-generated Shorts a month cost?',
    desc: 'Estimate the monthly cost of making 30 short AI videos with each video generator that publishes a verified cost per second. Official prices, check dates, sources.',
    lead: 'Thirty Shorts of 30 seconds each is 900 seconds of finished footage. With a re-roll or two per keeper, that is the volume most solo creators actually pay for. Move the sliders to match your own routine.',
    kicker: 'Shorts · Reels · TikTok',
    inputs: [
      { id: 'n', label: 'Shorts per month', min: 1, max: 120, step: 1, value: 30 },
      { id: 'len', label: 'Seconds per Short', min: 5, max: 60, step: 5, value: 30 },
      { id: 'tries', label: 'Attempts per keeper (re-rolls)', min: 1, max: 6, step: 0.5, value: 2, hint: '1 = every clip is a keeper' },
    ],
    mult: 1, volumeNoun: 'seconds generated', unitNoun: 'sec', perUnitDigits: 3,
    assumptions: ['Only AI video generators with a verified cost per second are listed. Editors and avatar tools bill differently and are not mixed in.', 'Every attempt costs the same as a keeper; failed or re-rolled clips are paid for.', 'Footage only: voiceover, music and editing tools are not included.'],
    excludes: ['Free tiers and one-time credits', 'Promotional first-month prices', 'Taxes and currency conversion'],
    hub: { href: '/ai-video/cheapest/', name: 'Cheapest AI video generators' },
    related: [{ href: '/calculators/video-cost/', name: 'Full video cost calculator' }, { href: '/calculators/10-minutes-of-ai-video/', name: 'Cost of 10 minutes of AI video' }, { href: '/ai-video/cost-per-second/', name: 'AI video cost per second' }],
    faqExtra: [
      { q: 'How many seconds of video is 30 Shorts?', a: 'At 30 seconds each, 30 Shorts is 900 seconds of finished video. With two attempts per keeper you generate about 1,800 seconds, and you pay for all of them.' },
      { q: 'Are subscription plans or APIs cheaper for Shorts?', a: 'It depends on volume. A plan has a fixed monthly price and a credit allowance; an API charges per second with no minimum. The table shows both, and marks plan rows where the estimate exceeds one plan.' },
    ],
  },
  {
    slug: '10-minutes-of-ai-video', unit: 'video_second', subtype: 'generator',
    title: 'Cost of 10 minutes of AI video (2026): per-second prices compared',
    h1: 'What do 10 minutes of AI video cost?',
    desc: 'How much does it cost to generate 10 minutes of AI video footage? Verified per-second prices from official pages, with plan and API rows and check dates.',
    lead: 'Ten minutes is 600 seconds of usable footage. Because most clips are re-generated a few times before they work, the number you pay for is usually two to four times higher. Adjust the sliders to your own hit rate.',
    kicker: 'Explainers · ads · trailers',
    inputs: [
      { id: 'min', label: 'Minutes of finished footage', min: 1, max: 60, step: 1, value: 10 },
      { id: 'tries', label: 'Attempts per keeper (re-rolls)', min: 1, max: 8, step: 0.5, value: 3, hint: 'Long-form work usually needs more re-rolls' },
    ],
    mult: 60, volumeNoun: 'seconds generated', unitNoun: 'sec', perUnitDigits: 3,
    assumptions: ['Only AI video generators with a verified cost per second are listed.', 'The estimate assumes you can buy credits at the plan’s rate; a very large job may need a bigger plan or top-ups priced differently.', 'Footage only: no voiceover, music or editing.'],
    excludes: ['Free tiers and one-time credits', 'Promotional first-month prices', 'Taxes and currency conversion'],
    hub: { href: '/ai-video/cost-per-second/', name: 'AI video cost per second' },
    related: [{ href: '/calculators/30-shorts-per-month/', name: 'Cost of 30 Shorts a month' }, { href: '/calculators/video-cost/', name: 'Full video cost calculator' }, { href: '/ai-video/api-price-per-second/', name: 'AI video API price per second' }],
    faqExtra: [
      { q: 'Why is 10 minutes of AI video so expensive?', a: 'Each second is billed separately and re-generated clips cost the same as the first try. Ten finished minutes at three attempts per keeper means paying for about 1,800 seconds.' },
      { q: 'Is it cheaper to generate through an API?', a: 'Sometimes. APIs charge per second with no plan minimum, so they win for one-off jobs, while a subscription wins if you would use most of its credits anyway.' },
    ],
  },
  {
    slug: '1-hour-voiceover', unit: 'audio_minute',
    title: 'Cost of 1 hour of AI voiceover (2026): text-to-speech compared',
    h1: 'What does 1 hour of AI voiceover cost?',
    desc: 'The cost of one hour of text-to-speech narration across tools that publish a verified price per minute of audio. Official prices, check dates, sources.',
    lead: 'An hour of narration is 60 minutes of audio, roughly 9,000 words. Tools that publish a price per minute (or state how many minutes a plan includes) can be compared directly; tools that only price by characters are on the API page.',
    kicker: 'Narration · courses · podcasts',
    inputs: [
      { id: 'hours', label: 'Hours of narration', min: 0.5, max: 20, step: 0.5, value: 1 },
      { id: 'takes', label: 'Takes per final minute (re-records)', min: 1, max: 3, step: 0.5, value: 1, hint: '1 = no regenerations' },
    ],
    mult: 60, volumeNoun: 'minutes generated', unitNoun: 'min', perUnitDigits: 4,
    assumptions: ['Only rows priced per minute of audio are listed, either by the vendor or from a plan’s stated minutes. Rows marked ~ rely on a vendor-stated conversion.', 'Characters are only treated as minutes where the vendor itself says so.', 'Studio plans bill by the month, so a short job still costs at least one plan price.'],
    excludes: ['Free tiers and one-time credits', 'Voice cloning surcharges', 'Taxes and currency conversion'],
    hub: { href: '/ai-voice/cheapest/', name: 'Cheapest text to speech' },
    related: [{ href: '/calculators/voice-cost/', name: 'Full voice cost calculator' }, { href: '/ai-voice/cost-per-minute/', name: 'AI voice cost per minute' }, { href: '/ai-voice/api-price-per-1k-characters/', name: 'TTS API price per 1,000 characters' }],
    faqExtra: [
      { q: 'How many words is one hour of voiceover?', a: 'Narration usually runs at 130 to 160 words per minute, so an hour is roughly 8,000 to 9,500 words. Vendors that price by character count roughly 1,000 characters per minute only when they say so; we do not assume it.' },
      { q: 'Why does a plan cost more than the per-minute rate suggests?', a: 'A subscription charges its monthly price even if you use a fraction of it. The table shows the larger of the unit-rate cost and the plan price for plan rows.' },
    ],
  },
  {
    slug: '100-product-images', unit: 'image',
    title: 'Cost of 100 AI product images (2026): per-image prices compared',
    h1: 'What do 100 AI product images cost?',
    desc: 'Estimate what 100 AI-generated product images cost across image generators with a verified price per image. Official prices, check dates and sources.',
    lead: 'A catalogue refresh of 100 images sounds cheap until you count the rejects. Set how many variants you generate per keeper and see which tool is cheapest at your volume.',
    kicker: 'E-commerce · listings · ads',
    inputs: [
      { id: 'n', label: 'Product images needed', min: 10, max: 2000, step: 10, value: 100 },
      { id: 'tries', label: 'Variants per keeper', min: 1, max: 8, step: 1, value: 2, hint: '1 = every image is a keeper' },
    ],
    mult: 1, volumeNoun: 'images generated', unitNoun: 'image', perUnitDigits: 4,
    assumptions: ['Only image generators with a verified price per image are listed (API rates and plan-credit rates).', 'Quality, size and style change prices; each row is a specific official rate and model, so quality is not equal across rows.', 'No background removal, editing or upscaling steps are included.'],
    excludes: ['Free tiers and one-time credits', 'Promotional prices', 'Taxes and currency conversion'],
    hub: { href: '/ai-image/cheapest/', name: 'Cheapest AI image generators' },
    related: [{ href: '/calculators/image-cost/', name: 'Full image cost calculator' }, { href: '/ai-image/cost-per-image/', name: 'AI image cost per image' }, { href: '/ai-image/cheapest-api/', name: 'Cheapest image APIs' }],
    faqExtra: [
      { q: 'Does the cheapest option make good product photos?', a: 'We do not rank quality. The cheapest rate is often a fast or small model. Test a few product shots before you commit to a bulk job.' },
      { q: 'Do image prices depend on size?', a: 'Yes. Many vendors price by resolution or quality tier, so each row names the exact model and size it applies to.' },
    ],
  },
];

export type TaskRow = { id: string; tool: string; url: string; label: string; rate: number; approx: boolean; api: boolean; planPrice: number | null; billing: string | null; src: string; checked: string };

/** Verified rows for a task: public, USD, not promotional, not under review. */
export function taskRows(task: Task): TaskRow[] {
  return costs.filter((c: Cost) => c.unit === task.unit && c.currency === 'USD' && !c.promo).map((c) => {
    const t = toolById(c.tool_id); if (!t) return null as any;
    if (task.subtype && t.subtype !== task.subtype) return null as any;
    if (task.unit === 'video_second' && isAvatarApiOnly(t.id)) return null as any;
    const p = t.plans.find((p) => p.name === c.plan_name && p.billing === c.plan_billing && !p.under_review && p.currency === 'USD');
    return { id: c.id, tool: t.name, url: toolUrl(t), label: c.label, rate: c.value, approx: c.approx, api: c.method.startsWith('api'), planPrice: c.method.startsWith('api') ? null : (p?.price ?? null), billing: c.plan_billing ?? null, src: c.source_url, checked: c.checked_at };
  }).filter(Boolean);
}

/** Self-contained so the very same source runs at build time and in the browser (no drift between prerender and script). */
export const TASK_CALC_SRC = `function(rows, vol, digits, noun, unitNoun) {
  var esc = function (s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;'); };
  var usd = function (v) { return '$' + (v >= 100 ? v.toFixed(0) : v >= 1 ? v.toFixed(2) : v.toFixed(2)); };
  var list = rows.map(function (x) {
    var unitCost = x.rate * vol;
    var fits = !x.api && x.planPrice !== null && unitCost <= x.planPrice;
    var bill = x.api || x.planPrice === null ? unitCost : Math.max(unitCost, x.planPrice);
    var note = x.api ? 'Pay as you go, no minimum' : x.planPrice === null ? 'Plan price not captured' : fits ? 'Fits in one plan: you pay the plan price' : 'Above one plan at this rate: needs a bigger plan or top-ups';
    return { x: x, unitCost: unitCost, bill: bill, note: note };
  }).sort(function (a, b) { return a.bill - b.bill || a.x.tool.localeCompare(b.x.tool); });
  var top = list[0];
  var topApi = list.filter(function (r) { return r.x.api; })[0];
  var topPlan = list.filter(function (r) { return !r.x.api; })[0];
  var card = function (k, r) { return r ? '<div class="stat"><span class="k">' + k + '</span><span class="v">' + usd(r.bill) + ' <small>/ month</small></span><span class="s">' + esc(r.x.tool) + ' · ' + esc(r.x.label) + '</span></div>' : ''; };
  var result = top ? card('Cheapest overall', top) + (topApi && topApi !== top ? card('Cheapest pay-as-you-go API', topApi) : '') + (topPlan && topPlan !== top ? card('Cheapest subscription', topPlan) : '') : '';
  var body = list.map(function (r) {
    var x = r.x;
    return '<tr class="' + (r === top ? 'best' : '') + '"><td><a href="' + x.url + '">' + esc(x.tool) + '</a></td><td>' + esc(x.label) + '<br><span class="badge ' + (x.api ? 'b-api' : 'b-plan') + '">' + (x.api ? 'API' : 'Plan') + '</span>' + (x.approx ? '<span class="badge b-promo">~ vendor-stated</span>' : '') + (r === top ? '<span class="badge b-best">Cheapest</span>' : '') + '</td><td class="num">' + (x.approx ? '~' : '') + '$' + x.rate.toFixed(digits) + '<span class="sub">per ' + unitNoun + '</span></td><td class="num"><span class="val">' + usd(r.bill) + '</span></td><td class="mut">' + r.note + '</td><td><a class="chip" href="' + x.src + '" rel="nofollow noopener" target="_blank">Vendor page</a></td></tr>';
  }).join('');
  return { result: result, body: body, top: top ? { tool: x_tool(top), label: top.x.label, bill: top.bill, api: top.x.api } : null, topApi: topApi ? { tool: topApi.x.tool, label: topApi.x.label, bill: topApi.bill } : null, topPlan: topPlan ? { tool: topPlan.x.tool, label: topPlan.x.label, bill: topPlan.bill } : null, volume: Math.round(vol * 100) / 100 };
  function x_tool(r) { return r.x.tool; }
}`;
export const taskCalc: (rows: TaskRow[], vol: number, digits: number, noun: string, unitNoun: string) => any = new Function('return ' + TASK_CALC_SRC)();
export const taskVolume = (t: Task, vals: Record<string, number>) => t.inputs.reduce((a, i) => a * (vals[i.id] ?? i.value), 1) * t.mult;
export const taskDefaults = (t: Task) => Object.fromEntries(t.inputs.map((i) => [i.id, i.value]));
export const usd = (v: number) => '$' + (v >= 100 ? v.toFixed(0) : v.toFixed(2));
export { money, CHECKED };
