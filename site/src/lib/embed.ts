import { tools, costsFor, rowsForUnit, videoRows, toolById, toolUrl, CAT, money, CHECKED, publicPlans, minPlanPrice, type Tool, type Cost } from './data';
import { llmModels, LLM_CHECKED } from './llm';

export type EmbedRow = { name: string; href: string; label: string; value: string; per_min: string | null; unit: string; checked: string; approx: boolean };
const UNIT: Record<string, string> = { video_second: 'per sec', video_minute: 'per min', image: 'per image', audio_minute: 'per min', per_1k_chars: 'per 1K chars', song: 'per song', audio_hour: 'per hour', seat_month: 'per seat / mo', model_3d: 'per 3D model', music_minute: 'per min' };
const toRow = (c: Cost): EmbedRow => {
  const t = toolById(c.tool_id)!;
  return { name: t.name, href: toolUrl(t), label: c.label, value: money(c.value, c.currency), per_min: c.unit === 'video_second' ? money(c.value * 60, c.currency) : null, unit: UNIT[c.unit] || c.unit, checked: c.checked_at, approx: c.approx };
};
/** Public rows only: promos and under-review rows never reach an embed. */
const paidPlan = (t: Tool) => { const m = minPlanPrice(t); return m ? publicPlans(t).find((p) => p.price === m && p.currency === 'USD') || null : null; };
export const embedTools: Tool[] = tools.filter((t) => costsFor(t.id).some((c) => !c.promo && c.currency === 'USD') || paidPlan(t));
export function toolEmbed(t: Tool) {
  const pp = paidPlan(t);
  const planRow: EmbedRow[] = pp ? [{ name: t.name, href: toolUrl(t), label: 'Cheapest paid plan: ' + pp.name + (pp.billing === 'annual' ? ' (billed annually)' : ''), value: money(pp.price!, pp.currency), per_min: null, unit: 'per month', checked: pp.checked_at, approx: false }] : [];
  const unitRows = costsFor(t.id).filter((c) => !c.promo && c.currency === 'USD').sort((a, b) => a.value - b.value).slice(0, planRow.length ? 3 : 4).map(toRow);
  return { title: t.name + (unitRows.length ? ' price per unit' : ' pricing'), href: toolUrl(t), rows: [...planRow, ...unitRows], checked: CHECKED };
}
export const embedCats = (['video', 'voice', 'image', 'music', 'stt', 'coding', '3d', 'llm'] as const);
export type EmbedCat = (typeof embedCats)[number];
/** Name, link target and anchor text for a category embed. Hubs without a /cheapest/ page link to the hub itself. */
export function embedCatInfo(cat: EmbedCat) {
  if (cat === 'llm') return { name: 'LLM API', href: '/llm/cheapest-api/', anchor: 'Cheapest LLM APIs' };
  const c = CAT[cat];
  const hasCheapest = cat === 'video' || cat === 'voice' || cat === 'image';
  return { name: c.name, href: hasCheapest ? '/' + c.slug + '/cheapest/' : '/' + c.slug + '/', anchor: hasCheapest ? 'Cheapest ' + c.name.toLowerCase() + ' tools' : c.name + ' pricing' };
}
export function catEmbed(cat: EmbedCat) {
  const info = embedCatInfo(cat);
  if (cat === 'llm') {
    const rows: EmbedRow[] = [...llmModels].sort((a, b) => a.blended_1m - b.blended_1m).slice(0, 5).map((m) => ({ name: m.name, href: '/llm/' + m.id + '-api-pricing/', label: m.provider_name + ', input / output per 1M tokens', value: money(m.input) + ' / ' + money(m.output), per_min: null, unit: '', checked: m.checked_at, approx: false }));
    return { title: 'Cheapest LLM APIs per 1M tokens', href: info.href, rows, checked: LLM_CHECKED };
  }
  const c = CAT[cat];
  const best = new Map<string, Cost>();
  for (const r of (cat === 'video' ? videoRows((t) => t.subtype === 'generator') : rowsForUnit(c.unit)).filter((r) => !r.promo && r.currency === 'USD').sort((a, b) => a.value - b.value)) if (!best.has(r.tool_id)) best.set(r.tool_id, r);
  const rows = [...best.values()].slice(0, 5).map(toRow);
  return { title: 'Cheapest ' + c.name + ' tools ' + c.unitLabel, href: info.href, rows, checked: CHECKED };
}

/** Copy-paste snippets for the "Embed this" boxes. Both carry a normal followed text link back to the matching page. */
export function embedSnippets(kind: 'tool' | 'category', id: string, href: string, anchor: string, origin: string) {
  const o = origin.replace(/\/$/, '');
  const esc = (x: string) => x.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
  const link = `<p style="font:12px system-ui">Data: <a href="${o}${href}">${esc(anchor)} via rendercost.com</a></p>`;
  const path = `/embed/w/${kind}/${id}/`;
  return {
    script: `<script async src="${o}/embed/widget.js" data-${kind}="${id}"></script>\n${link}`,
    iframe: `<iframe src="${o}${path}" width="100%" height="${kind === 'tool' ? 330 : 390}" style="border:0;max-width:520px" loading="lazy" title="AI price data from RenderCost"></iframe>\n${link}`,
  };
}
