import { history, toolById, events, CHECKED, isoWeek, indexPoints, type IndexPoint } from './data';

/** Weekly data posts. Built only from data/history.json (changes a human merged into the verified dataset).
 *  Collector detections that nobody has merged are never published. A week gets a page only when it has real content. */
export type WeekPost = {
  key: string; year: number; week: number; start: string; end: string; published: string;
  changes: any[]; announced: any[]; added: { date: string; tools: { id: string; name: string; n: number }[] }[]; addedTotal: number;
  index: IndexPoint | null; prev: string | null; next: string | null; thin: boolean;
};

const trackingStart = history.filter((h) => h.change === 'first_seen').map((h) => h.date).sort()[0] || CHECKED;
const firstSeenDate = (tool_id: string, item: string) => history.find((h) => h.tool_id === tool_id && h.item === item && h.change === 'first_seen')?.date;
/** the day we first observed an entry (events carry their own check date; others use the item's first sighting) */
const observed = (e: any) => e.checked_at || firstSeenDate(e.tool_id, e.item) || e.date;

export function weekLabel(w: { year: number; week: number }) { return `${w.year}-W${String(w.week).padStart(2, '0')}`; }
export const weekUrl = (key: string) => `/changes/weekly/${key}/`;

function build(): WeekPost[] {
  const map = new Map<string, WeekPost>();
  const get = (d: string) => {
    const w = isoWeek(d);
    if (!map.has(w.key)) map.set(w.key, { key: w.key, year: w.year, week: w.week, start: w.start, end: w.end, published: '', changes: [], announced: [], added: [], addedTotal: 0, index: null, prev: null, next: null, thin: true });
    return map.get(w.key)!;
  };
  for (const h of history) {
    if (h.change === 'first_seen') {
      if (h.date > CHECKED) continue;
      const wk = get(h.date); wk.addedTotal++;
      let day = wk.added.find((a) => a.date === h.date); if (!day) { day = { date: h.date, tools: [] }; wk.added.push(day); }
      const t = toolById(h.tool_id); const name = t?.name || h.tool_id;
      const row = day.tools.find((x) => x.id === h.tool_id); if (row) row.n++; else day.tools.push({ id: h.tool_id, name, n: 1 });
      continue;
    }
    if (h.date < trackingStart) continue; // changes older than our tracking live on the event pages
    if (h.date <= CHECKED) { get(h.date).changes.push(h); }
    else { const o = observed(h); if (o <= CHECKED && o >= trackingStart) get(o).announced.push(h); }
  }
  const weeks = [...map.values()].filter((w) => w.start <= CHECKED).sort((a, b) => a.key.localeCompare(b.key));
  weeks.forEach((w, i) => {
    w.changes.sort((a, b) => a.date.localeCompare(b.date)); w.announced.sort((a, b) => a.date.localeCompare(b.date)); w.added.sort((a, b) => a.date.localeCompare(b.date));
    w.published = w.end < CHECKED ? w.end : CHECKED;
    w.index = [...indexPoints].filter((p) => p.date <= w.end).sort((a, b) => b.date.localeCompare(a.date))[0] || null;
    w.prev = i > 0 ? weeks[i - 1].key : null; w.next = i < weeks.length - 1 ? weeks[i + 1].key : null;
    w.thin = w.changes.length + w.announced.length === 0;
  });
  return weeks;
}
export const weeks: WeekPost[] = build();
export const eventForChange = (h: any) => events.find((e) => e.id === h.item || e.url === h.event_url);
