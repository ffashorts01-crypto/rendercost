import llmJson from '../../../data/llm.json';

export type LlmPlan = { id: string; name: string; price: number | null; billing: string; currency: string; source_url: string; evidence: string; note: string | null; under_review: boolean; review_reason: string | null; region: string | null; checked_at: string; price_from?: boolean; per?: string | null; segment?: string; promo?: string | null; promo_ends?: string | null; price_label?: string | null; verified_by?: string };
export type LlmSource = { url: string; kind: string; fetch_method: string; status: string; note: string | null; checked_at: string };
export type LlmProvider = { id: string; name: string; website: string; consumer: string | null; sources: LlmSource[]; plans: LlmPlan[]; notes: string[]; notes_src?: string; words_per_token: { value: number; source_url: string; evidence: string } | null; browser_needed: string[]; model_ids: string[] };
export type LlmModel = {
  id: string; name: string; provider: string; provider_name: string; api_id: string | null; input: number; output: number; cached_input: number | null;
  batch_input: number | null; batch_output: number | null; batch_discount_pct: number | null; context: number | null; context_evidence: string | null; context_source: string | null;
  tier: string | null; kind: 'flagship' | 'mid' | 'small'; currency: string; source_url: string; evidence: string; checked_at: string; under_review: boolean; review_reason: string | null; notes: string[];
  words_per_token: number; words_per_token_source: string; blended_1m: number; cost_1k_words: number; cost_chatbot_10k: number;
};
const L = llmJson as any;
export const LLM_CHECKED: string = L.meta.checked_at;
export const LLM_TASKS = L.meta.tasks;
export const WPT_DEFAULT = L.meta.words_per_token_default as { value: number; source_url: string; evidence: string };
export const llmProviders: LlmProvider[] = L.providers;
/** all models, including under-review ones (shown with their reason, never ranked) */
export const llmAllModels: LlmModel[] = L.models;
/** public models: under-review rows are never ranked, headlined, exported or put into schema */
export const llmModels: LlmModel[] = L.models.filter((m: LlmModel) => !m.under_review);
export const providerById = (id: string) => llmProviders.find((p) => p.id === id);
export const modelById = (id: string) => llmAllModels.find((m) => m.id === id);
export const modelUrl = (m: { id: string }) => `/llm/${m.id}-api-pricing/`;
export const providerUrl = (p: { id: string }) => `/llm/${p.id}/pricing/`;
export const modelsOf = (pid: string, withReview = false) => (withReview ? llmAllModels : llmModels).filter((m) => m.provider === pid);
export const KIND_LABEL: Record<string, string> = { flagship: 'Flagship', mid: 'Mid-range', small: 'Small / fast' };

export function usdTok(v: number | null | undefined) {
  if (v === null || v === undefined) return '—';
  return '$' + (v >= 1 ? v.toFixed(2) : v >= 0.1 ? v.toFixed(3).replace(/0$/, '') : v.toFixed(4).replace(/0+$/, '').replace(/\.$/, '.0'));
}
export function usdAmt(v: number) {
  return '$' + (v >= 100 ? v.toFixed(0) : v >= 1 ? v.toFixed(2) : v >= 0.01 ? v.toFixed(3) : v.toFixed(4));
}
export const ctxLabel = (n: number | null) => (n === null ? '—' : n >= 1_000_000 ? `${+(n / 1_000_000).toFixed(2)}M` : `${Math.round(n / 1000)}K`);

/** Provider has real numbers (not thin): a public model or a priced, non-review plan */
export const providerThin = (p: LlmProvider) => modelsOf(p.id).length === 0 && !p.plans.some((pl) => pl.price !== null && !pl.under_review && pl.price > 0);

/** Model-level comparisons with real search demand. Both sides must be public (not under review). */
export const LLM_VS: [string, string][] = [
  ['gpt-6-2-sol', 'claude-sonnet-5-5'],
  ['gpt-6-2-astra', 'claude-fable-5-2'],
  ['gemini-4-neon', 'gpt-6-2-sol'],
  ['claude-sonnet-5-5', 'gemini-4-neon'],
  ['deepseek-v4-pro', 'gpt-6-2-sol'],
  ['deepseek-flash', 'gpt-6-luna'],
  ['grok-4-7', 'gpt-6-2-sol'],
  ['claude-opus-5-5', 'gemini-4-carbon'],
  ['gemini-3-8-flash', 'gpt-6-1-terra'],
  ['claude-haiku-5-5', 'gemini-3-5-flash-lite'],
];
export const llmVsSlug = (a: string, b: string) => `${a}-vs-${b}`;
export const llmVsThin = (a: LlmModel, b: LlmModel) => a.under_review || b.under_review;

/** Same source string runs at build time (prerender) and in the browser, so the first paint equals the script output. */
export const LLM_CALC_SRC = `function(rows, inTok, outTok, n, cachedShare, filt) {
  var esc = function (s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;'); };
  var tp = function (p) { var t = String(p), d = t.split('.')[1]; return '$' + (!d || d.length < 2 ? p.toFixed(2) : t); };
  var usd = function (v) { return '$' + (v >= 100 ? v.toFixed(0) : v >= 1 ? v.toFixed(2) : v >= 0.01 ? v.toFixed(3) : v.toFixed(4)); };
  var r = rows.filter(function (x) { return !filt || x.kind === filt; }).map(function (x) {
    var cin = x.cached === null ? x.input : x.cached;
    var perReq = (inTok * (1 - cachedShare) * x.input + inTok * cachedShare * cin + outTok * x.output) / 1e6;
    return { x: x, req: perReq, month: perReq * n, cacheUsed: cachedShare > 0 && x.cached !== null };
  }).sort(function (a, b) { return a.month - b.month; });
  var top = r[0];
  var result = top ? '<div class="stat"><span class="k">Cheapest for this workload</span><span class="v">' + usd(top.month) + ' <small>/ month</small></span><span class="s">' + esc(top.x.provider) + ' · ' + esc(top.x.name) + '</span></div>'
    + '<div class="stat"><span class="k">Per request</span><span class="v">' + usd(top.req) + '</span><span class="s">' + inTok.toLocaleString('en-US') + ' in + ' + outTok.toLocaleString('en-US') + ' out tokens</span></div>'
    + '<div class="stat"><span class="k">Most expensive in the list</span><span class="v">' + usd(r[r.length - 1].month) + ' <small>/ month</small></span><span class="s">' + esc(r[r.length - 1].x.name) + '</span></div>' : '<p>No models match.</p>';
  var body = r.map(function (o, i) { var x = o.x; return '<tr' + (i === 0 ? ' class="best"' : '') + '><td><a href="' + x.url + '">' + esc(x.name) + '</a><span class="sub">' + esc(x.provider) + '</span></td><td class="num">' + tp(x.input) + ' / ' + tp(x.output) + (x.cached !== null ? '<span class="sub">cached ' + tp(x.cached) + '</span>' : '<span class="sub">no cached price</span>') + '</td><td class="num">' + usd(o.req) + '</td><td class="num"><span class="val">' + usd(o.month) + '</span></td></tr>'; }).join('');
  return { result: result, body: body };
}`;
export const llmCalc: (rows: any[], i: number, o: number, n: number, c: number, f: string) => { result: string; body: string } = new Function('return ' + LLM_CALC_SRC)();
export const llmCalcRows = () => llmModels.map((m) => ({ id: m.id, name: m.name, provider: m.provider_name, url: modelUrl(m), kind: m.kind, input: m.input, output: m.output, cached: m.cached_input }));

/** Plan price as shown on the official page: "Free", "$20", "From $100", "$25 / seat", "Custom pricing". */
export const planPrice = (pl: LlmPlan) => pl.under_review ? '—' : pl.price === null ? (pl.price_label || '—') : pl.price === 0 ? 'Free' :
  `${pl.price_from ? 'From ' : ''}${pl.currency === 'USD' ? '$' : pl.currency + ' '}${pl.price}${pl.per ? ` / ${pl.per}` : ''}`;
export const planBilling = (pl: LlmPlan) => !pl.price ? '—' : pl.billing === 'annual' ? 'per month, billed annually' : 'per month, billed monthly';
export const isBusiness = (pl: LlmPlan) => pl.segment === 'business';
/** Plans with a fixed published number that can be ranked or put in schema Offers. */
export const planRankable = (pl: LlmPlan) => !pl.under_review && pl.price !== null && pl.price > 0 && !pl.price_from;
