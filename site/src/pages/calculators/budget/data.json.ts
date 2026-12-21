// Static JSON for the budget picker (/calculators/budget/). Only values already in the site data files.
import { tools, costs, CHECKED, toolUrl, publicPlans, minPlanPrice, type Tool } from '../../../lib/data';
import { hasFreePlan, freeOfTool } from '../../../lib/free';
import { llmModels, modelUrl, LLM_CHECKED } from '../../../lib/llm';

type G = { id: string; name: string; unit: string | null; unitName: string; unitPlural: string; need: number; step: number; needLabel: string; hint: string; match: (t: Tool) => boolean };
const GROUPS: G[] = [
  { id: 'video', name: 'AI video (generators and editors)', unit: 'video_second', unitName: 'second of video', unitPlural: 'seconds of video', need: 120, step: 10, needLabel: 'Seconds of finished video per month', hint: 'Cost covers your finished seconds at the listed rate; re-rolls are not counted.', match: (t) => t.category === 'video' && t.subtype !== 'avatar' },
  { id: 'avatar', name: 'AI avatar video', unit: 'video_minute', unitName: 'minute of video', unitPlural: 'minutes of video', need: 10, step: 1, needLabel: 'Minutes of avatar video per month', hint: '', match: (t) => t.category === 'video' && t.subtype === 'avatar' },
  { id: 'image', name: 'AI images', unit: 'image', unitName: 'image', unitPlural: 'images', need: 200, step: 10, needLabel: 'Images per month', hint: '', match: (t) => t.category === 'image' },
  { id: 'voice', name: 'AI voice / text to speech (per minute of audio)', unit: 'audio_minute', unitName: 'minute of audio', unitPlural: 'minutes of audio', need: 60, step: 5, needLabel: 'Minutes of generated audio per month', hint: '', match: (t) => t.category === 'voice' },
  { id: 'voice_chars', name: 'AI voice / text to speech (per 1,000 characters)', unit: 'per_1k_chars', unitName: '1,000 characters', unitPlural: 'thousand characters', need: 500, step: 50, needLabel: 'Thousands of characters per month (500 = 500,000 characters)', hint: '', match: (t) => t.category === 'voice' },
  { id: 'music', name: 'AI music (songs)', unit: 'song', unitName: 'song', unitPlural: 'songs', need: 40, step: 5, needLabel: 'Songs per month', hint: '', match: (t) => t.category === 'music' },
  { id: 'stt', name: 'Speech to text (hours of audio)', unit: 'audio_hour', unitName: 'hour of audio', unitPlural: 'hours of audio', need: 20, step: 1, needLabel: 'Hours of audio to transcribe per month', hint: '', match: (t) => t.category === 'stt' },
  { id: '3d', name: 'AI 3D models', unit: 'model_3d', unitName: '3D model', unitPlural: '3D models', need: 30, step: 5, needLabel: '3D models per month', hint: '', match: (t) => t.category === '3d' },
  { id: 'coding', name: 'AI coding assistants (seats)', unit: 'seat_month', unitName: 'seat', unitPlural: 'seats', need: 1, step: 1, needLabel: 'Seats', hint: '', match: (t) => t.category === 'coding' },
  { id: 'llm', name: 'LLM API (tokens)', unit: null, unitName: '1M tokens', unitPlural: 'million tokens', need: 5, step: 1, needLabel: 'Input tokens per month (millions)', hint: '', match: () => false },
];

export function GET() {
  const gOfUnit: Record<string, string> = {};
  for (const g of GROUPS) if (g.unit) gOfUnit[g.unit] = g.id;
  const rows: any[] = [];
  for (const c of costs) {
    if (c.promo || c.currency !== 'USD' || !gOfUnit[c.unit]) continue;
    const t = tools.find((x) => x.id === c.tool_id); if (!t) continue;
    const api = c.method.startsWith('api');
    let plan: any = null;
    if (!api) { const p = t.plans.find((p) => p.name === c.plan_name && p.billing === c.plan_billing); if (!p || p.price === null || !c.value) continue; plan = { price: p.price, name: p.name, billing: p.billing }; }
    // Hedra's priced rows are avatar-API rates per second: rank them in "avatar video" (converted with the stored per-minute value), not in general video
    if (c.tool_id === 'hedra' && c.unit === 'video_second') {
      if (c.per_minute) rows.push({ g: 'avatar', t: t.id, n: t.name, page: toolUrl(t), label: c.label, api, approx: !!c.approx, value: c.per_minute, plan: null, inc: null, src: c.source_url, chk: c.checked_at, pm: null });
      continue;
    }
    rows.push({ g: gOfUnit[c.unit], t: t.id, n: t.name, page: toolUrl(t), label: c.label, api, approx: !!c.approx, value: c.value, plan, inc: plan ? plan.price / c.value : null, src: c.source_url, chk: c.checked_at, pm: c.unit === 'video_second' ? c.value * 60 : null });
  }
  const toolRows = tools.filter((t) => t.status !== 'missing').flatMap((t) => GROUPS.filter((g) => g.unit && ((g.match(t) && !(t.id === 'hedra' && g.id === 'video')) || (t.id === 'hedra' && g.id === 'avatar'))).map((g) => {
    const fe = freeOfTool(t.id);
    const fp = t.plans.find((p) => p.price === 0 && p.billing !== 'trial');
    return { g: g.id, t: t.id, n: t.name, page: toolUrl(t), hasUnit: rows.some((r) => r.t === t.id && r.g === g.id), free: hasFreePlan(t) ? (fe?.allowance || fp?.evidence || 'Free plan listed on the vendor page') : null, minPaid: publicPlans(t).some((p) => p.price && p.price > 0) ? minPlanPrice(t) : null, src: t.sources[0]?.url || t.website, chk: t.sources[0]?.checked_at || CHECKED };
  }));
  const llm = llmModels.map((m) => ({ id: m.id, n: m.name, prov: m.provider_name, page: modelUrl(m), input: m.input, output: m.output, ctx: m.context ?? null, src: m.source_url, chk: m.checked_at }));
  const body = { checked: CHECKED, llm_checked: LLM_CHECKED, groups: GROUPS.map(({ match, ...g }) => g), rows, tools: toolRows, llm };
  return new Response(JSON.stringify(body), { headers: { 'content-type': 'application/json; charset=utf-8' } });
}
