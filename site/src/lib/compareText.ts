import { publicPlans, costsFor, headline, money, minPlanPrice, lastChecked, UNIT_LABEL, type Tool } from './data';
import { hasFreePlan, freeOfTool } from './free';

/** Comparison sentences built only from stored, verified data (plans, cost rows, free-plan facts, gotchas). */
const joinList = (xs: string[]) => (xs.length <= 1 ? xs.join('') : xs.slice(0, -1).join(', ') + ' and ' + xs[xs.length - 1]);
const BILL: Record<string, string> = { monthly: 'billed monthly', annual: 'billed annually', trial: 'trial', unclear: 'billing period not stated' };

export function planSentence(t: Tool): string {
  const plans = publicPlans(t).filter((p) => p.price !== null);
  if (!plans.length) return t.sources.some((s) => s.status === 'no_public_prices')
    ? `${t.name} does not publish plan prices on its official pricing page.`
    : `We have no public ${t.name} plan prices in our data.`;
  const free = plans.filter((p) => p.price === 0 && p.billing !== 'trial');
  const paid = plans.filter((p) => (p.price as number) > 0);
  const parts: string[] = [];
  if (paid.length) {
    const names = [...new Set(paid.map((p) => p.name))];
    const rows = paid.slice().sort((a, b) => (a.price as number) - (b.price as number)).slice(0, 6)
      .map((p) => `${p.name} ${money(p.price)}/mo${p.billing === 'monthly' ? '' : ' ' + (BILL[p.billing] || p.billing)}${p.credits_per_month ? ` (${p.credits_per_month.toLocaleString('en-US')} ${p.credit_unit || 'credits'}/mo)` : ''}`);
    parts.push(`${t.name} lists ${paid.length} paid plan price${paid.length === 1 ? '' : 's'} across ${names.length} plan${names.length === 1 ? '' : 's'}: ${rows.join('; ')}${paid.length > 6 ? '; and more in the table below' : ''}.`);
  }
  if (free.length) parts.push(`It also lists a $0 plan (${free[0].name}).`);
  else if (hasFreePlan(t)) parts.push(`It also has a free plan or free tier.`);
  return parts.join(' ');
}

export function unitSentence(t: Tool): string {
  const h = headline(t.id);
  if (!h) return t.under_review ? `${t.name} figures are under review, so we show no headline unit cost for it.` : `${t.name} does not publish a conversion we could verify, so we show no cost per unit for it.`;
  const rows = costsFor(t.id).filter((c) => c.unit === h.unit && c.currency === h.currency);
  const hi = rows.length > 1 ? rows.slice().sort((a, b) => b.value - a.value)[0] : null;
  let s = `${t.name}'s lowest verified figure is ${h.approx ? 'about ' : ''}${money(h.value, h.currency)} ${UNIT_LABEL[h.unit]} (${h.label})`;
  if (hi && hi.value > h.value * 1.005) s += `; its highest listed row on the same unit is ${hi.approx ? 'about ' : ''}${money(hi.value, hi.currency)} (${hi.label})`;
  return s + '.';
}

export function apiSentence(t: Tool): string {
  const api = costsFor(t.id).filter((c) => c.method.startsWith('api'));
  const sub = publicPlans(t).some((p) => (p.price || 0) > 0);
  if (api.length) {
    const lo = api.slice().sort((a, b) => a.value - b.value)[0];
    return `${t.name} has pay-as-you-go API prices in our data${sub ? ', alongside subscriptions' : ''}; the lowest API row we verified is ${lo.approx ? 'about ' : ''}${money(lo.value, lo.currency)} ${UNIT_LABEL[lo.unit]} (${lo.label}).`;
  }
  return sub ? `Our data has no separate pay-as-you-go API price for ${t.name}; the figures above come from its plans.` : `Our data has no pay-as-you-go API price for ${t.name}.`;
}

export function freeSentence(t: Tool): string {
  const fe = freeOfTool(t.id);
  if (fe) {
    const bits: string[] = [];
    if (fe.watermark.v !== 'n/s') bits.push(`watermark: ${fe.watermark.v === 'no' ? 'none' : fe.watermark.v === 'yes' ? 'yes' : 'removed on paid plans'}`);
    if (fe.commercial.v !== 'n/s') bits.push(`commercial use: ${fe.commercial.v === 'yes' ? 'allowed' : fe.commercial.v === 'no' ? 'not allowed' : 'paid plans only'}`);
    if (fe.card.v !== 'n/s') bits.push(`credit card: ${fe.card.v === 'yes' ? 'required' : 'not required'}`);
    return `${t.name} free plan (${fe.plan_name}): ${fe.allowance.replace(/\.$/, '')}${bits.length ? '. ' + bits.join('; ').replace(/^./, (c) => c.toUpperCase()) : ''} (checked ${fe.checked_at}).`;
  }
  if (hasFreePlan(t)) return `${t.name} lists a free plan; see its pricing page for the details we verified.`;
  return publicPlans(t).length ? `We did not see a free plan for ${t.name} on its pricing page.` : '';
}

export function gotchaSentence(t: Tool, n = 2): string {
  const g = t.gotchas.map((x) => x.text.trim()).filter(Boolean).slice(0, n);
  return g.length ? `Limits and conditions ${t.name} states: ${g.join(' ')}` : '';
}

export function fitSentences(A: Tool, B: Tool): string[] {
  const out: string[] = [];
  const pa = minPlanPrice(A), pb = minPlanPrice(B);
  if (pa !== null && pb !== null && Math.abs(pa - pb) > 0.004) {
    const [lo, hi] = pa < pb ? [A, B] : [B, A];
    out.push(`If the lowest monthly entry price matters most, ${lo.name} starts lower: ${money(Math.min(pa, pb))}/mo against ${money(Math.max(pa, pb))}/mo for ${hi.name}.`);
  } else if (pa !== null && pb !== null) out.push(`Both start at the same lowest paid price, ${money(pa)}/mo.`);
  const hA = headline(A.id), hB = headline(B.id);
  if (hA && hB && hA.unit === hB.unit && hA.currency === hB.currency && Math.abs(hA.value - hB.value) > 1e-9) {
    const [lo, hi] = hA.value < hB.value ? [A, B] : [B, A];
    const [l, h] = hA.value < hB.value ? [hA, hB] : [hB, hA];
    out.push(`Per unit, ${lo.name} has the lower headline cost (${money(l.value, l.currency)} vs ${money(h.value, h.currency)} ${UNIT_LABEL[l.unit]}), but the rows are for specific models and settings, so compare the rows below for the model you need.`);
  }
  const fa = hasFreePlan(A), fb = hasFreePlan(B);
  if (fa !== fb) out.push(`To try before paying, only ${fa ? A.name : B.name} lists a free plan in our data.`);
  else if (fa && fb) out.push(`Both list a free plan, so you can test either before paying.`);
  const aa = costsFor(A.id).some((c) => c.method.startsWith('api')), ab = costsFor(B.id).some((c) => c.method.startsWith('api'));
  if (aa !== ab) out.push(`For pay-as-you-go API use, only ${aa ? A.name : B.name} has verified API prices in our data.`);
  return out;
}

export const checkedOf = (t: Tool) => lastChecked(t);
export { joinList };
