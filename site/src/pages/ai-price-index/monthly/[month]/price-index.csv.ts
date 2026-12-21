import type { APIContext } from 'astro';
import { months, csvPriceIndex } from '../../../../lib/monthly';
export function getStaticPaths() { return months.map((m) => ({ params: { month: m.key }, props: { m } })); }
export function GET({ props }: APIContext) {
  const m = (props as any).m;
  return new Response(csvPriceIndex(m), { headers: { 'Content-Type': 'text/csv; charset=utf-8' } });
}
