import type { APIRoute } from 'astro';
import { rss } from '../../lib/feed';
export const GET: APIRoute = ({ site }) => new Response(rss(site!), { headers: { 'Content-Type': 'application/rss+xml; charset=utf-8' } });
