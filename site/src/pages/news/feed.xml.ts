import type { APIRoute } from 'astro';
import { newsListed, newsItemUrl, newsUpdated } from '../../lib/newsroom';
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
/** Deterministic: dates come from data/news.json, never from the build clock. */
export const GET: APIRoute = ({ site }) => {
  const abs = (p: string) => new URL(p, site).href; const items = newsListed.slice(0, 40);
  const body = `<?xml version="1.0" encoding="UTF-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="en">\n  <title>RenderCost news: AI pricing changes</title>\n  <subtitle>Verified AI price changes, new models and plans, promos and removed plans</subtitle>\n  <id>${abs('/news/')}</id>\n  <link rel="self" type="application/atom+xml" href="${abs('/news/feed.xml')}" />\n  <link rel="alternate" type="text/html" href="${abs('/news/')}" />\n  <updated>${newsUpdated()}T00:00:00Z</updated>\n${items.map((i) => `  <entry>\n    <title>${esc(i.headline)}</title>\n    <id>${abs(newsItemUrl(i))}</id>\n    <link href="${abs(newsItemUrl(i))}" />\n    <published>${i.date}T00:00:00Z</published>\n    <updated>${i.checked_at}T00:00:00Z</updated>\n    <category term="${i.category}" />\n    <summary>${esc(i.summary)}</summary>\n  </entry>`).join('\n')}\n</feed>\n`;
  return new Response(body, { headers: { 'Content-Type': 'application/atom+xml; charset=utf-8' } });
};
