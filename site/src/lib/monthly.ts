import { indexPoints, history, CHECKED, toolById, money, historyLink, indexCurrent, type IndexPoint, type IndexSeries } from './data';
import { newsItems, newsListed, CATEGORY_LABEL, newsItemUrl, newsUpdated, type NewsItem, type NewsCategory } from './newsroom';

/** Monthly RenderCost AI Price Index reports. Generated at build time from data/index_history.json, data/history.json and data/news.json:
 *  nothing here is typed by hand. A month gets a page as soon as the data holds at least one index point or news post in it,
 *  so a new report appears by itself after the first data update of each month. */
export const MONTH_NAMES = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
export const SERIES_DEFS = [
  { unit: 'video_second', label: 'AI video generators, USD per second of video', name: 'AI video generators', per: 'per second of video' },
  { unit: 'audio_minute', label: 'Text to speech, USD per minute of speech', name: 'Text to speech', per: 'per minute of speech' },
  { unit: 'image', label: 'Image generators, USD per image', name: 'Image generators', per: 'per image' },
  { unit: 'llm_1m', label: 'Text / LLM APIs, USD per 1M tokens (75% input / 25% output)', name: 'LLM APIs', per: 'per 1M tokens (75% input, 25% output)' },
];
export type Movement = { unit: string; name: string; per: string; from: IndexSeries; fromDate: string; to: IndexSeries; toDate: string; pct: number | null };
export type Cheapest = { name: string; per: string; unit: string; items: { tool: string; value: number; label: string; source_url: string }[]; asOf: string; namesKnown: boolean; min: number | null };
export type Month = {
  key: string; year: number; monthNum: number; name: string; start: string; end: string; through: string; complete: boolean;
  points: IndexPoint[]; movements: Movement[]; cheapest: Cheapest[];
  news: NewsItem[]; byCat: Record<string, NewsItem[]>; changes: any[]; announced: any[];
  prev: string | null; next: string | null; published: string;
};

/** Newest date the data actually holds. The site-wide CHECKED date can lag behind a later data update, so index points and news count too. */
export const DATA_THROUGH: string = [CHECKED, indexPoints[indexPoints.length - 1]?.date || '', newsUpdated()].sort().pop()!;
const pad = (n: number) => String(n).padStart(2, '0');
const lastDay = (y: number, m: number) => new Date(Date.UTC(y, m, 0)).getUTCDate();
export const monthUrl = (key: string) => `/ai-price-index/monthly/${key}/`;
export const monthCsvUrl = (key: string, file: 'price-index' | 'news' | 'changes') => `${monthUrl(key)}${file}.csv`;

const trackingStart = history.filter((h) => h.change === 'first_seen').map((h) => h.date).sort()[0] || CHECKED;
const firstSeenDate = (tool_id: string, item: string) => history.find((h) => h.tool_id === tool_id && h.item === item && h.change === 'first_seen')?.date;
const observed = (e: any) => e.checked_at || firstSeenDate(e.tool_id, e.item) || e.date;

const fmtNum = (v: number) => (v >= 1 ? v.toFixed(2).replace(/\.00$/, '') : v.toFixed(6).replace(/0+$/, '').replace(/(\.\d)$/, '$10'));
export function fmtChange(h: any) {
  if (typeof h.old !== 'number' || (typeof h.new !== 'number' && h.change !== 'promo_ends')) return '—';
  if (h.field === 'credits') return `${fmtNum(h.old)} → ${fmtNum(h.new)} credits`;
  const sym = (h.currency || 'USD') === 'USD' ? '$' : (h.currency || 'USD') + ' ';
  if (h.change === 'promo_ends') return `${sym}${fmtNum(h.old)} → promo ends`;
  return `${sym}${fmtNum(h.old)} → ${sym}${fmtNum(h.new)}`;
}

function build(): Month[] {
  const keys = new Set<string>();
  const add = (d: string) => { if (d && d <= DATA_THROUGH) keys.add(d.slice(0, 7)); };
  indexPoints.forEach((p) => add(p.date));
  newsItems.forEach((n) => add(n.date));
  const sorted = [...keys].sort();
  const out: Month[] = sorted.map((key) => {
    const [y, m] = key.split('-').map(Number);
    const start = `${key}-01`, end = `${key}-${pad(lastDay(y, m))}`;
    const through = end < DATA_THROUGH ? end : DATA_THROUGH;
    const points = indexPoints.filter((p) => p.date >= start && p.date <= through).sort((a, b) => a.date.localeCompare(b.date));
    const before = indexPoints.filter((p) => p.date < start).sort((a, b) => b.date.localeCompare(a.date))[0];
    const news = newsListed.filter((n) => n.date >= start && n.date <= through);
    const byCat: Record<string, NewsItem[]> = {};
    for (const n of news) (byCat[n.category] ||= []).push(n);
    const changes = history.filter((h) => h.change !== 'first_seen' && h.change !== 'announced' && h.date >= trackingStart && h.date >= start && h.date <= through).sort((a, b) => a.date.localeCompare(b.date));
    const announced = history.filter((h) => h.date > DATA_THROUGH || h.change === 'announced').filter((h) => { const o = observed(h); return o >= trackingStart && o >= start && o <= through; }).sort((a, b) => a.date.localeCompare(b.date));
    const movements: Movement[] = [];
    const cheapest: Cheapest[] = [];
    for (const d of SERIES_DEFS) {
      const withSeries = [...(before ? [before] : []), ...points].filter((p) => p.series[d.unit]?.published && p.series[d.unit].median != null);
      const last = withSeries[withSeries.length - 1];
      if (!last || last.date < start) continue; // no data inside the month
      const base = withSeries[0];
      const to = last.series[d.unit], from = base.series[d.unit];
      movements.push({ unit: d.unit, name: d.name, per: d.per, from, fromDate: base.date, to, toDate: last.date, pct: base.date !== last.date && from.median ? ((to.median! - from.median) / from.median) * 100 : null });
      let items = to.cheapest || [];
      let asOf = last.date;
      // the newest point of the newest month predates per-point tool names: read them from the current dataset instead
      if (!items.length && last.date === indexPoints[indexPoints.length - 1]?.date) { asOf = DATA_THROUGH; items = (indexCurrent.tools[d.unit] || []).slice(0, 3).map((r) => ({ tool: r.tool, value: r.value, label: r.label, source_url: r.source_url })); }
      cheapest.push({ name: d.name, per: d.per, unit: d.unit, items, asOf, namesKnown: items.length > 0, min: to.min });
    }
    return { key, year: y, monthNum: m, name: `${MONTH_NAMES[m - 1]} ${y}`, start, end, through, complete: end <= DATA_THROUGH, points, movements, cheapest, news, byCat, changes, announced, prev: null, next: null, published: through };
  });
  out.forEach((m, i) => { m.prev = i > 0 ? out[i - 1].key : null; m.next = i < out.length - 1 ? out[i + 1].key : null; });
  return out;
}
export const months: Month[] = build();
export const monthSections: { cat: NewsCategory[]; title: string; intro: string }[] = [
  { cat: ['price_increase'], title: 'Price increases', intro: 'Prices that went up on the vendor’s own page.' },
  { cat: ['price_decrease'], title: 'Price decreases', intro: 'Prices that went down on the vendor’s own page.' },
  { cat: ['new_model', 'new_plan'], title: 'New models and plans with prices', intro: 'Added to the dataset with the price the vendor lists.' },
  { cat: ['promo', 'plan_removed'], title: 'Promos and removed plans', intro: 'Time-limited offers and plans or discounts a vendor stopped listing. Promo prices are never part of the index.' },
  { cat: ['upcoming_change', 'shutdown'], title: 'Announced for a later date', intro: 'Changes a vendor has announced with a future date, and shutdowns.' },
];
export { CATEGORY_LABEL, newsItemUrl };

const q = (v: unknown) => { const s = v == null ? '' : String(v); return /[",\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; };
const rowsToCsv = (head: string[], rows: unknown[][]) => [head, ...rows].map((r) => r.map(q).join(',')).join('\n') + '\n';
export function csvPriceIndex(m: Month) {
  const rows: unknown[][] = [];
  for (const p of m.points) for (const d of SERIES_DEFS) { const s = p.series[d.unit]; if (!s) continue; rows.push([p.date, d.label, d.unit, s.median, s.n, s.min, s.max, s.api_median, s.api_n, s.plan_median, s.plan_n]); }
  return rowsToCsv(['date', 'series', 'unit', 'median_usd', 'n_tools', 'min_usd', 'max_usd', 'api_median_usd', 'api_n', 'plan_median_usd', 'plan_n'], rows);
}
export function csvNews(m: Month, origin: string) {
  return rowsToCsv(['date', 'category', 'tools', 'headline', 'summary', 'checked_at', 'page', 'sources'],
    [...m.news].sort((a, b) => a.date.localeCompare(b.date) || a.slug.localeCompare(b.slug)).map((n) => [n.date, n.category, n.tools.join(' '), n.headline, n.summary, n.checked_at, new URL(newsItemUrl(n), origin).href, n.sources.map((s) => s.url).join(' ')]));
}
export function csvChanges(m: Month) {
  return rowsToCsv(['date', 'type', 'tool_id', 'item', 'field', 'old', 'new', 'currency', 'note', 'source_url'],
    [...m.changes, ...m.announced].map((h) => [h.date, h.change, h.tool_id, h.item, h.field, h.old, h.new, h.currency, h.note, h.source_url]));
}
export { historyLink, toolById };
