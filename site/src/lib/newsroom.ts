import newsJson from '../../../data/news.json';
import { rowsForUnit, isAvatarApiOnly, toolById, toolUrl, money as moneyRaw, UNIT_LABEL, VS_PAIRS, CAT, vsSlug, vsThin, altUrl, hasAltPage, altThin } from './data';
import { llmModels, llmProviders, providerById, providerUrl, modelById, modelUrl, planPrice, planRankable, isBusiness, LLM_VS, llmVsSlug, llmVsThin } from './llm';

/** RenderCost News: short posts about verified price changes. Source of truth: data/news.json (see docs/news.md).
 *  Posts never contain a number that is not in the site data or on the vendor page named in `sources` (checked on `checked_at`). */
export type NewsCategory = 'price_increase' | 'price_decrease' | 'new_model' | 'new_plan' | 'promo' | 'plan_removed' | 'upcoming_change' | 'shutdown';
export type NewsAlt = { type: 'unit' | 'llm' | 'chat_plan'; label: string; exclude?: string[]; unit?: string; subtype?: string; api?: boolean; kind?: string; segment?: 'consumer' | 'business' };
export type NewsItem = {
  slug: string; date: string; checked_at: string; tools: string[]; category: NewsCategory; headline: string; summary: string; body: string[]; impact: string;
  changes: { item: string; old: string; new: string }[]; alt: NewsAlt[]; sources: { url: string; label: string }[]; related: { href: string; name: string }[];
};
export const CATEGORY_LABEL: Record<NewsCategory, string> = { price_increase: 'Price increase', price_decrease: 'Price decrease', new_model: 'New model', new_plan: 'New plan', promo: 'Promo', plan_removed: 'Plan removed', upcoming_change: 'Upcoming change', shutdown: 'Shutdown' };
export const newsItems: NewsItem[] = ((newsJson as any).posts as NewsItem[]).slice().sort((a, b) => b.date.localeCompare(a.date) || a.slug.localeCompare(b.slug));
import { HIGGS_MERGED_NEWS, HIGGS_HISTORY_SLUG, newsNoindexed } from './seoKeep';
/** Public URL of a post; the five merged Higgsfield Ultra 9,000 posts 301 to the consolidated price-history post, so links go straight there. */
export const newsItemUrl = (p: { slug: string }) => `/news/${HIGGS_MERGED_NEWS.includes(p.slug) ? HIGGS_HISTORY_SLUG : p.slug}/`;
/** URL of the post's own page (used by the page itself for canonical/JSON-LD). */
export const newsSelfUrl = (p: { slug: string }) => `/news/${p.slug}/`;
export const newsUpdated = () => newsItems.map((p) => p.checked_at).sort().pop() || '';
/** latest posts that mention any of these ids (tool ids from tools.json, LLM provider ids, LLM model ids) */
/** Posts shown in listings (news index, home, feeds, tool pages): merged Higgsfield posts once, noindexed minor posts not at all. */
export const newsListed: NewsItem[] = (() => { const seen = new Set<string>(); return newsItems.filter((p) => { if (newsNoindexed(p.slug)) return false; const u = newsItemUrl(p); if (seen.has(u)) return false; seen.add(u); return true; }); })();
export const newsFor = (ids: string[], limit = 3) => newsListed.filter((p) => p.tools.some((t) => ids.includes(t))).slice(0, limit);
/** our own pricing pages for the tools a post is about */
export function pricingLinks(p: NewsItem) {
  const out: { href: string; name: string }[] = [];
  for (const id of p.tools) {
    const t = toolById(id); const pr = providerById(id); const m = modelById(id);
    if (t) out.push({ href: toolUrl(t), name: `${t.name} pricing` });
    else if (pr) out.push({ href: providerUrl(pr), name: `${pr.name} pricing` });
    else if (m) out.push({ href: modelUrl(m), name: `${m.name} API pricing` });
  }
  return out;
}
export type AltItem = { name: string; href: string; value: string; note: string };
const money = (v: number, cur = 'USD') => (v >= 0.1 ? (cur === 'USD' ? '$' : cur + ' ') + v.toFixed(2) : moneyRaw(v, cur));
/** Cheapest alternatives, computed at build time from the current site data (same cost rows as the cheapest pages). */
export function altBlocks(p: NewsItem): { label: string; items: AltItem[] }[] {
  return p.alt.map((a) => {
    let items: AltItem[] = [];
    if (a.type === 'unit') {
      const seen = new Set<string>();
      const rows = rowsForUnit(a.unit!, (t) => (!a.subtype || t.subtype === a.subtype) && !(a.exclude || []).includes(t.id) && !(a.unit === 'video_second' && isAvatarApiOnly(t.id)))
        .filter((c) => !c.promo && (!a.api || c.method.startsWith('api'))).sort((x, y) => x.value - y.value)
        .filter((c) => (seen.has(c.tool_id) ? false : (seen.add(c.tool_id), true))).slice(0, 3);
      items = rows.map((c) => {
        const t = toolById(c.tool_id)!; const perMin = c.unit === 'video_second';
        return { name: t.name, href: toolUrl(t), value: perMin ? `${c.approx ? '~' : ''}${money(c.value * 60, c.currency)} per minute of video` : `${c.approx ? '~' : ''}${money(c.value, c.currency)} ${UNIT_LABEL[c.unit] || ''}`, note: `${c.label}, checked ${c.checked_at}` };
      });
    } else if (a.type === 'llm') {
      items = llmModels.filter((m) => (!a.kind || m.kind === a.kind) && !(a.exclude || []).includes(m.id)).sort((x, y) => x.input + x.output - (y.input + y.output)).slice(0, 3)
        .map((m) => ({ name: m.name, href: modelUrl(m), value: `${money(m.input + m.output)} for 1M input plus 1M output tokens`, note: `input ${money(m.input)}, output ${money(m.output)} per 1M tokens, checked ${m.checked_at}` }));
    } else {
      const seen = new Set<string>();
      const rows: { pr: any; pl: any }[] = [];
      for (const pr of llmProviders) { if ((a.exclude || []).includes(pr.id)) continue; for (const pl of pr.plans) if (planRankable(pl) && pl.billing === 'monthly' && pl.currency === 'USD' && (a.segment === 'business' ? isBusiness(pl) : !isBusiness(pl))) rows.push({ pr, pl }); }
      items = rows.sort((x, y) => x.pl.price - y.pl.price).filter((r) => (seen.has(r.pr.id) ? false : (seen.add(r.pr.id), true))).slice(0, 3)
        .map((r) => ({ name: `${r.pr.name}: ${r.pl.name}`, href: providerUrl(r.pr), value: planPrice(r.pl) + (r.pl.billing === 'monthly' ? ' per month' : ''), note: `checked ${r.pl.checked_at}${r.pl.region ? `, ${r.pl.region}` : ''}` }));
    }
    return { label: a.label, items };
  }).filter((b) => b.items.length > 0);
}

/** Head-to-head and alternatives pages for the tools a post is about, built from the same pair lists that generate those pages (only indexable, non-thin pages).
 *  Exact tool/model ids come first, then pairs that involve any model of an LLM provider named in the post. */
export function compareLinks(p: NewsItem, limit = 4) {
  const out: { href: string; name: string }[] = [];
  const add = (href: string, name: string) => { if (!out.some((o) => o.href === href)) out.push({ href, name }); };
  for (const id of p.tools) {
    const t = toolById(id);
    if (t && hasAltPage(t) && !altThin(t)) add(altUrl(t), `${t.name} alternatives`);
  }
  for (const id of p.tools) {
    for (const [a, b] of VS_PAIRS) {
      if (a !== id && b !== id) continue;
      const A = toolById(a), B = toolById(b);
      if (A && B && !vsThin(A, B)) add(`/${CAT[A.category].slug}/${vsSlug(a, b)}/`, `${A.name} vs ${B.name}`);
    }
  }
  const exact = (a: string, b: string) => p.tools.includes(a) || p.tools.includes(b);
  const viaProvider = (a: string, b: string) => [a, b].some((m) => p.tools.includes(modelById(m)?.provider ?? ''));
  for (const pass of [exact, viaProvider]) {
    for (const [a, b] of LLM_VS) {
      const A = modelById(a), B = modelById(b);
      if (A && B && !llmVsThin(A, B) && pass(a, b)) add(`/llm/${llmVsSlug(a, b)}/`, `${A.name} vs ${B.name}`);
    }
  }
  return out.slice(0, limit);
}
