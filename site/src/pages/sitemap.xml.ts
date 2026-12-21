import type { APIRoute } from 'astro';
export const GET: APIRoute = ({ site }) => {
  const files = ['pages', 'tools', 'comparisons', 'news', 'events'];
  const body = `<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${files.map((f) => `  <sitemap><loc>${new URL(`/sitemaps/${f}.xml`, site).href}</loc></sitemap>`).join('\n')}\n</sitemapindex>\n`;
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
