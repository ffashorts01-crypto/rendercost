import type { APIRoute } from 'astro';
import { allUrls } from '../../lib/urls';
export function getStaticPaths() {
  return ['pages', 'tools', 'comparisons', 'news', 'events'].map((group) => ({ params: { group } }));
}
export const GET: APIRoute = ({ site, params }) => {
  const urls = allUrls().filter((u) => u.group === params.group && u.indexable);
  const body = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.map((u) => `  <url><loc>${new URL(u.path, site).href}</loc><lastmod>${u.lastmod}</lastmod></url>`).join('\n')}\n</urlset>\n`;
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
