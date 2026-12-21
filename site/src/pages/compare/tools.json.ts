// Static JSON for the compare builder (/compare/). Built from the same data files as the rest of the site; nothing is added here.
import { tools, CAT, CAT_UNITS, rankRows, publicPlans, minPlanPrice, lastChecked, toolUrl, STATUS_LABEL, UNIT_LABEL, CHECKED, type Tool } from '../../lib/data';
import { hasFreePlan } from '../../lib/free';
import { llmModels, modelUrl, LLM_CHECKED, KIND_LABEL } from '../../lib/llm';

const SUB_LABEL: Record<string, string> = { generator: 'generators', avatar: 'avatar video', editor: 'video editors', tts: 'text to speech', stt: 'speech to text (API)', stt_app: 'transcription apps', coding: 'coding assistants', music: 'music', image: 'image generators', '3d': '3D generation', lipsync: 'lipsync & dubbing video' };
const ALL_UNITS = [...new Set(Object.values(CAT_UNITS).flat())];

function toolItem(t: Tool) {
  const noPublic = t.sources.some((s) => s.status === 'no_public_prices');
  const plans = publicPlans(t).filter((p) => p.price !== null).map((p) => ({ name: p.name, billing: p.billing, price: p.price, currency: p.currency, credits: p.credits_per_month, credit_unit: p.credit_unit, promo_price: p.promo_price, promo_ends: p.promo_ends }));
  const units: Record<string, any> = {};
  for (const u of ALL_UNITS) {
    const rows = rankRows(t.id, u).sort((a, b) => a.value - b.value);
    if (rows.length) { const c = rows[0]; units[u] = { value: c.value, label: c.label, approx: !!c.approx, api: c.method.startsWith('api'), per_minute: c.per_minute ?? null, source_url: c.source_url, checked_at: c.checked_at, n: rows.length }; }
  }
  return {
    id: t.id, kind: 'tool', name: t.name, cat: t.category, catName: CAT[t.category].name, sub: SUB_LABEL[t.subtype] || t.subtype,
    page: toolUrl(t), status: t.status, statusLabel: STATUS_LABEL[t.status] || t.status,
    miss: noPublic ? 'Not published by vendor' : 'No data on file yet',
    free: hasFreePlan(t) ? true : t.plans.length ? false : null,
    plans, minPaid: minPlanPrice(t), units, unitCats: CAT_UNITS[t.category],
    limits: t.gotchas.slice(0, 3).map((g) => ({ text: g.text, url: g.source_url })),
    checked: lastChecked(t), source: t.sources[0]?.url || t.website, underReview: !!t.under_review,
  };
}
function modelItem(m: any) {
  return { id: 'm.' + m.id, kind: 'llm', name: m.name, cat: 'llm', catName: 'LLM API', sub: m.provider_name + ' · ' + (KIND_LABEL[m.kind] || m.kind), page: modelUrl(m), input: m.input, output: m.output, cached: m.cached_input ?? null, context: m.context ?? null, checked: m.checked_at, source: m.source_url, tier: m.tier || null };
}

export function GET() {
  const items = [...tools.map(toolItem), ...llmModels.map(modelItem)];
  const body = { checked: CHECKED, llm_checked: LLM_CHECKED, unitLabels: UNIT_LABEL, units: ALL_UNITS, items };
  return new Response(JSON.stringify(body), { headers: { 'content-type': 'application/json; charset=utf-8' } });
}
