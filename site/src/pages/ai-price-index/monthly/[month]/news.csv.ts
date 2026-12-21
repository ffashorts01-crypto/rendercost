import type { APIContext } from 'astro';
import { months, csvNews } from '../../../../lib/monthly';
export function getStaticPaths() { return months.map((m) => ({ params: { month: m.key }, props: { m } })); }
export function GET({ props, site }: APIContext) {
  const m = (props as any).m;
  return new Response(csvNews(m, site!.origin), { headers: { 'Content-Type': 'text/csv; charset=utf-8' } });
}
