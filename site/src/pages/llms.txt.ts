import type { APIRoute } from 'astro';
import { tools, events, CHECKED, toolUrl, CAT, ALT_IDS, altUrl, altThin, toolById, VS_PAIRS, vsSlug, vsThin } from '../lib/data';
import { USE_CASES, ucUrl, ucThin } from '../lib/usecases';
import { SITE_NAME } from '../lib/site';
import { articles, articleUrl } from '../lib/articles';
import { newsItems, newsItemUrl } from '../lib/newsroom';
import { llmAllModels, llmProviders, modelUrl, providerUrl } from '../lib/llm';
export const GET: APIRoute = ({ site }) => {
  const origin = site?.href || 'https://rendercost.com';
  const lines = [
    `# ${SITE_NAME}`,
    `> Independent English-language comparison of official AI video, voice and image prices. Every number has a source URL and a check date. We never invent prices.`,
    ``,
    `Last data check: ${CHECKED}`,
    `Machine-readable prices: ${new URL('/data/prices.csv', origin).href}`,
    `JSON in the repository: data/tools.json, data/costs.json, data/events.json, data/history.json`,
    `Methodology: ${new URL('/methodology/', origin).href}`,
    ``,
    `## Hubs`,
    `- ${new URL('/ai-video/', origin).href}`,
    `- ${new URL('/ai-video/cost-per-second/', origin).href}`,
    `- ${new URL('/ai-voice/cost-per-minute/', origin).href}`,
    `- ${new URL('/ai-image/cost-per-image/', origin).href}`,
    `- ${new URL('/shutdowns/', origin).href}`,
    `- ${new URL('/changes/', origin).href}`,
    `- ${new URL('/changes/weekly/', origin).href}`,
    `- ${new URL('/ai-price-index/', origin).href} (median verified price per video second, speech minute and image; CSV: ${new URL('/data/price-index.csv', origin).href})`,
    `- ${new URL('/ai-price-index/monthly/', origin).href} (monthly RenderCost AI Price Index reports with CSV and citation)`,
    `- ${new URL('/calculators/', origin).href}`,
    `- ${new URL('/embed/', origin).href}`,
    `- ${new URL('/changes/feed.xml', origin).href} (Atom feed)`,
    `- ${new URL('/llm/', origin).href} (LLM API prices per 1M tokens; CSV: ${new URL('/data/llm-prices.csv', origin).href})`,
    `- ${new URL('/llm/chat-subscriptions/', origin).href}`,
    `- ${new URL('/calculators/llm-cost/', origin).href}`,
    ``,
    `## Articles`,
    `- ${new URL('/articles/', origin).href}`,
    ...articles.map((a) => `- ${a.title} (${a.date_published}): ${new URL(articleUrl(a), origin).href}`),
    `- ${new URL('/news/', origin).href} (AI pricing news; Atom feed: ${new URL('/news/feed.xml', origin).href})`,
    ...newsItems.slice(0, 20).map((n) => `- ${n.headline} (${n.date}): ${new URL(newsItemUrl(n), origin).href}`),
    ``,
    `## Text / LLM`,
    ...llmProviders.map((p) => `- ${p.name}: ${new URL(providerUrl(p), origin).href}`),
    ...llmAllModels.map((m) => `- ${m.name} API (${m.under_review ? 'under review' : `$${m.input} in / $${m.output} out per 1M tokens`}): ${new URL(modelUrl(m), origin).href}`),
    ``,
    `## Tool pricing pages`,
    ...tools.map((t) => `- ${t.name} (${t.status}): ${new URL(toolUrl(t), origin).href}`),
    ``,
    `## Cheapest AI by use case (stated volume × official unit rates)`,
    `- ${new URL('/cheapest-ai-for/', origin).href}`,
    ...USE_CASES.filter((u) => !ucThin(u)).map((u) => `- ${u.h1} (${u.volumeText}): ${new URL(ucUrl(u), origin).href}`),
    ``,
    `## Alternatives (ranked by verified cost per unit, then plan price)`,
    ...ALT_IDS.map((id) => toolById(id)!).filter((t) => t && !altThin(t)).map((t) => `- ${t.name} alternatives: ${new URL(altUrl(t), origin).href}`),
    ``,
    `## Head-to-head comparisons`,
    ...VS_PAIRS.map(([a, b]) => [toolById(a), toolById(b)] as const).filter(([A, B]) => A && B && !vsThin(A, B)).map(([A, B]) => `- ${A!.name} vs ${B!.name}: ${new URL(`/${CAT[A!.category].slug}/${vsSlug(A!.id, B!.id)}/`, origin).href}`),
    ``,
    `## Shut downs and cutbacks`,
    ...events.map((e) => `- ${e.title}: ${new URL(e.url, origin).href}`),
    ``,
    `## Optional`,
    `Affiliate links never change prices or rankings. HeyGen is never an affiliate.`,
  ];
  return new Response(lines.join('\n') + '\n', { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
