import freeJson from '../../../data/free_plans.json';
import dealsJson from '../../../data/deals.json';
import { toolById, CAT } from './data';

export type FlagVal = { v: 'yes' | 'no' | 'paid' | 'n/s'; t: string };
export type FreeEntry = {
  id: string; tool_id: string; category: 'video' | 'voice' | 'image' | 'llm'; categories: string[]; subgroup: string; name: string;
  status: 'verified' | 'trial' | 'none_listed' | 'not_verified'; plan_name: string | null; price_text: string | null; allowance: string | null; has_numbers: boolean;
  watermark: FlagVal; commercial: FlagVal; card: FlagVal; other: string[]; quote: string | null; source_url: string;
  extra_sources: { url: string; label: string; checked_at: string }[]; checked_at: string; reason: string | null; page: boolean; brief: string;
};
export const FREE_CHECKED: string = (freeJson as any).checked_at;
export const freeAll: FreeEntry[] = (freeJson as any).entries;
export const freeFor = (cat: string) => freeAll.filter((e) => e.categories.includes(cat));
export const freeById = (id: string) => freeAll.find((e) => e.id === id);
/** verified free plan for a tool page (video/voice/image tools only) */
export const freeOfTool = (toolId: string) => freeAll.find((e) => e.id === toolId && e.status === 'verified');
export const freePages = freeAll.filter((e) => e.page && toolById(e.id));
/** Free-plan details now live on the tool pricing page (the old /free-plan/ URLs 301 there). */
export const freeDetailUrl = (e: FreeEntry) => { const t = toolById(e.id)!; return `/${CAT[t.category].slug}/${t.id}/pricing/#free-plan`; };
export const freePageUrl = (e: FreeEntry) => { const t = toolById(e.id)!; return `/${CAT[t.category].slug}/${t.id}/free-plan/`; };
export const hasFreePlan = (t: { id: string; plans: { price: number | null; billing: string }[] }) => t.plans.some((p) => p.price === 0 && p.billing !== 'trial') || !!freeOfTool(t.id);
export const FLAG_LABEL = {
  watermark: { yes: 'Yes', no: 'No watermark', paid: 'Removed on paid plans', 'n/s': 'Not stated' },
  commercial: { yes: 'Yes', no: 'No', paid: 'Paid plans only', 'n/s': 'Not stated' },
  card: { yes: 'Billing required', no: 'Not required', paid: '—', 'n/s': 'Not stated' },
} as const;

export type Deal = { id: string; tool_id: string; tool_name: string; category: string; type: 'promo_ends' | 'price_change'; date: string; title: string; detail: string; source_url: string; evidence: string; checked_at: string; note: string | null; conflict: string | null };
export const DEALS_CHECKED: string = (dealsJson as any).checked_at;
export const dealsAll: Deal[] = (dealsJson as any).items;
/** UTC calendar date of this build (YYYY-MM-DD). Items whose date is before it are dropped at build time. */
export const BUILD_DATE = new Date().toISOString().slice(0, 10);
export const dealsActive = () => dealsAll.filter((d) => d.date >= BUILD_DATE).sort((a, b) => a.date.localeCompare(b.date));
export const DEAL_TYPE_LABEL: Record<string, string> = { promo_ends: 'Promo ends', price_change: 'Price change' };
const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
export const longDate = (iso: string) => { const [y, m, d] = iso.split('-').map(Number); return `${MONTHS[m - 1]} ${d}, ${y}`; };

// ---- shared text helpers for hub pages (every sentence is built from data/free_plans.json) ----
const nm = (e: FreeEntry) => e.name;
export const list = (xs: string[]) => (xs.length <= 1 ? xs.join('') : xs.length === 2 ? xs.join(' and ') : xs.slice(0, -1).join(', ') + ', and ' + xs[xs.length - 1]);
export const short = (s: string | null, n = 110) => { if (!s) return ''; const first = s.split(/;|\. /)[0].trim(); return first.length <= n ? first : first.slice(0, n - 1).trimEnd() + '…'; };
export function freeStats(entries: FreeEntry[]) {
  const ver = entries.filter((e) => e.status === 'verified');
  const by = (st: string) => entries.filter((e) => e.status === st);
  return {
    ver, trial: by('trial'), none: by('none_listed'), nv: by('not_verified'),
    noWm: ver.filter((e) => e.watermark.v === 'no'), wm: ver.filter((e) => e.watermark.v === 'yes' || e.watermark.v === 'paid'), wmNs: ver.filter((e) => e.watermark.v === 'n/s'),
    comNo: ver.filter((e) => e.commercial.v === 'no' || e.commercial.v === 'paid'), comYes: ver.filter((e) => e.commercial.v === 'yes'), comNs: ver.filter((e) => e.commercial.v === 'n/s'),
    cardNo: ver.filter((e) => e.card.v === 'no'), cardYes: ver.filter((e) => e.card.v === 'yes'), cardNs: ver.filter((e) => e.card.v === 'n/s'),
  };
}
export function hubFaq(what: string, kind: string, entries: FreeEntry[], checked: string) {
  const s = freeStats(entries); const f: { q: string; a: string }[] = [];
  f.push({ q: `Which ${what} have a free plan?`, a: s.ver.length ? `On their official pricing pages, ${list(s.ver.map((e) => (e.brief ? `${nm(e)} (${e.brief})` : nm(e))))} list a free plan. Checked ${checked}.` : `We did not verify a free plan for any ${what} on ${checked}.` });
  if (s.wm.length + s.noWm.length > 0) f.push({ q: `Do free ${kind} plans add a watermark?`, a: [
    s.wm.length ? `${list(s.wm.map(nm))}: the official page says free output carries a watermark or that watermark removal is a paid feature.` : '',
    s.noWm.length ? `${list(s.noWm.map(nm))}: the page lists the free plan as no watermark.` : '',
    s.wmNs.length ? `${list(s.wmNs.map(nm))}: the pricing page does not say, so we show “Not stated” rather than guess.` : '' ].filter(Boolean).join(' ') });
  if (s.comNo.length + s.comYes.length > 0) f.push({ q: `Can I use free ${kind} plan output commercially?`, a: [
    s.comNo.length ? `Not on the free plan according to the vendor: ${list(s.comNo.map(nm))}.` : '',
    s.comYes.length ? `${list(s.comYes.map(nm))} state a commercial license for free output (read their wording in the table).` : '',
    s.comNs.length ? `${list(s.comNs.map(nm))}: not stated on the pricing page. Check the vendor's terms before you publish.` : '' ].filter(Boolean).join(' ') });
  if (s.trial.length) f.push({ q: `Which ${what} only offer a free trial?`, a: `${list(s.trial.map((e) => `${nm(e)} (${e.allowance})`))}. A trial ends; a free plan does not.` });
  if (s.none.length) f.push({ q: `Which ${what} have no free plan?`, a: s.none.map((e) => `${nm(e)}: ${e.reason}`).join(' ') });
  if (s.nv.length) f.push({ q: `Which ${what} did you not verify?`, a: `${list(s.nv.map(nm))}. For these we could not read the free-plan terms on the official page, so we state nothing about them. We never fill gaps from third-party sites.` });
  return f;
}
