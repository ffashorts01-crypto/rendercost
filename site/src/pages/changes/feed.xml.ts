import type { APIRoute } from 'astro';
import { atom } from '../../lib/feed';
export const GET: APIRoute = ({ site }) => new Response(atom(site!), { headers: { 'Content-Type': 'application/atom+xml; charset=utf-8' } });
