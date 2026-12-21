// Helpers for query-matched titles, descriptions and quick answers. Only formats numbers that come from data/*.json.
const MONTHS = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
/** '2026-12-05' -> 'Dec 2026' (the check month shown in titles) */
export const monthYear = (iso: string) => { const [y, m] = iso.split('-'); return `${MONTHS[Number(m) - 1]} ${y}`; };
/** first candidate that fits; if none fits, the shortest one */
export const fit = (max: number, ...c: (string | null | undefined | false)[]) => {
  const ok = c.filter(Boolean) as string[];
  return ok.find((x) => x.length <= max) ?? ok.slice().sort((a, b) => a.length - b.length)[0];
};
/** compact USD for titles: 8 -> $8, 0.25 -> $0.25, 0.04 -> $0.04, 2.5 -> $2.50 */
export const usdShort = (v: number) => { if (v >= 100) return '$' + v.toFixed(0); if (Number.isInteger(v)) return '$' + v; if (v >= 1) return '$' + v.toFixed(2); const t = String(+v.toFixed(3)); return '$' + (t.split('.')[1].length < 2 ? t + '0' : t); };
export const faqLd = (items: { q: string; a: string }[]) => ({ '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: items.map((f) => ({ '@type': 'Question', name: f.q, acceptedAnswer: { '@type': 'Answer', text: f.a } })) });
/** Articles linked from tool/LLM pages with query-like anchors (slugs exist in data/articles.json) */
export const ART_ROUNDUP = { href: '/articles/ai-pricing-december-2026/', name: 'AI pricing in December 2026: what changed' };
export const ART_CHATBOT = { href: '/articles/support-chatbot-cost-per-month-gpt-claude-gemini/', name: 'AI support chatbot cost per month: GPT vs Claude vs Gemini' };
