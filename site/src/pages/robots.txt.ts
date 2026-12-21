import type { APIRoute } from 'astro';
import { INDEXABLE } from '../lib/site';
export const GET: APIRoute = ({ site }) => {
  const allow = INDEXABLE ? 'Allow: /' : 'Disallow: /\n# Flip PUBLIC_INDEXABLE=true at launch (see .env.example).';
  const body = `User-agent: *\n${allow}\nSitemap: ${new URL('/sitemap.xml', site).href}\n`;
  return new Response(body, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
