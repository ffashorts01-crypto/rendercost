import { newsPosts, newsUrl } from './news';
import { weeks, weekUrl } from './weekly';
import { events, eventUrl, CHECKED } from './data';
import { articles, articleUrl } from './articles';

export type FeedItem = { id: string; title: string; path: string; date: string; summary: string };
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
/** Deterministic: dates come from the data, never from the build clock. */
export function feedItems(): FeedItem[] {
  const items: FeedItem[] = [
    ...weeks.filter((w) => !w.thin).map((w) => ({ id: weekUrl(w.key), title: `AI price changes: week ${w.week}, ${w.year}`, path: weekUrl(w.key), date: w.published, summary: `${w.changes.length} dated changes, ${w.announced.length} announced changes and ${w.addedTotal} new price points for ${w.start} to ${w.end}.` })),
    ...articles.map((a) => ({ id: articleUrl(a), title: a.title, path: articleUrl(a), date: a.date_published, summary: a.description })),
    ...newsPosts.map((p) => ({ id: newsUrl(p), title: p.h1, path: newsUrl(p), date: p.datePublished, summary: p.desc })),
    ...events.map((e) => ({ id: eventUrl(e), title: e.title, path: eventUrl(e), date: e.date_published, summary: `Shut down / cutback tracked by RenderCost: ${e.title}.` })),
  ];
  return items.sort((a, b) => b.date.localeCompare(a.date) || a.id.localeCompare(b.id)).slice(0, 40);
}
/** newest of the data check date and the newest item date (an article can be newer than the last data check) */
const latest = (items: FeedItem[]) => [CHECKED, ...items.map((i) => i.date)].sort().pop()!;
export function atom(site: URL) {
  const abs = (p: string) => new URL(p, site).href; const items = feedItems(); const upd = latest(items);
  return `<?xml version="1.0" encoding="UTF-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="en">\n  <title>RenderCost price changes</title>\n  <subtitle>Verified price changes, shutdowns and weekly reports for AI video, voice and image tools</subtitle>\n  <id>${abs('/changes/')}</id>\n  <link rel="self" type="application/atom+xml" href="${abs('/changes/feed.xml')}" />\n  <link rel="alternate" type="text/html" href="${abs('/changes/')}" />\n  <updated>${upd}T00:00:00Z</updated>\n${items.map((i) => `  <entry>\n    <title>${esc(i.title)}</title>\n    <id>${abs(i.id)}</id>\n    <link href="${abs(i.path)}" />\n    <updated>${i.date}T00:00:00Z</updated>\n    <summary>${esc(i.summary)}</summary>\n  </entry>`).join('\n')}\n</feed>\n`;
}
export function rss(site: URL) {
  const abs = (p: string) => new URL(p, site).href; const items = feedItems();
  const rfc = (d: string) => new Date(d + 'T00:00:00Z').toUTCString(); const upd = latest(items);
  return `<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n<channel>\n  <title>RenderCost price changes</title>\n  <link>${abs('/changes/')}</link>\n  <description>Verified price changes, shutdowns and weekly reports for AI video, voice and image tools</description>\n  <language>en</language>\n  <lastBuildDate>${rfc(upd)}</lastBuildDate>\n  <atom:link href="${abs('/changes/rss.xml')}" rel="self" type="application/rss+xml" />\n${items.map((i) => `  <item>\n    <title>${esc(i.title)}</title>\n    <link>${abs(i.path)}</link>\n    <guid isPermaLink="true">${abs(i.id)}</guid>\n    <pubDate>${rfc(i.date)}</pubDate>\n    <description>${esc(i.summary)}</description>\n  </item>`).join('\n')}\n</channel>\n</rss>\n`;
}
