import { TASKS, taskRows } from './tasks';
import { newsPosts, newsUrl } from './news';
import { weeks, weekUrl } from './weekly';
import { embedTools } from './embed';
import { months, monthUrl } from './monthly';
import { articles, articleUrl } from './articles';
import { newsItems, newsItemUrl, newsUpdated } from './newsroom';
import { llmProviders, llmAllModels, providerUrl, modelUrl, providerThin, LLM_VS, llmVsSlug, llmVsThin, modelById, LLM_CHECKED } from './llm';
import { freePages, freePageUrl } from './free';
import { vsKept, altKept, isRedirected, HIGGS_MERGED_NEWS, newsNoindexed, articleNoindexed } from './seoKeep';
import { USE_CASES, ucUrl, ucThin, ucChecked } from './usecases';
import { tools, toolUrl, altUrl, VS_PAIRS, vsSlug, toolById, CAT, events, eventUrl, CHECKED, vsThin, altThin, ALT_IDS, rowsForUnit, NEW_CATS, catChecked, type Tool } from './data';

export type UrlRow = { path: string; lastmod: string; indexable: boolean; group: string };

export function allUrls(): UrlRow[] {
  const rows: UrlRow[] = [
    { path: '/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/methodology/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/disclosure/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/about/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/calculators/budget/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/compare/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/featured/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/privacy/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/changes/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/shutdowns/', lastmod: CHECKED, indexable: true, group: 'events' },
    { path: '/ai-video/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/ai-video/avatars/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/ai-video/editors/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/ai-video/cheapest/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/ai-video/cheapest-api/', lastmod: CHECKED, indexable: rowsForUnit('video_second').filter((c) => c.method.startsWith('api')).length >= 2, group: 'pages' },
    { path: '/ai-video/free/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/ai-video/cheapest-avatar/', lastmod: CHECKED, indexable: rowsForUnit('video_minute', (t) => t.subtype === 'avatar').length >= 2, group: 'pages' },
    { path: '/ai-video/cheapest-editor/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/ai-voice/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/ai-voice/cost-per-minute/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/ai-voice/cheapest/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/ai-voice/free/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/ai-image/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/ai-image/cheapest/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/ai-image/cheapest-api/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/calculators/video-cost/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/calculators/voice-cost/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/calculators/image-cost/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/calculators/plan-vs-api/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/calculators/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/ai-voice/api-price-per-1k-characters/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/ai-video/free-avatar-video/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/ai-price-index/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/embed/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/changes/weekly/', lastmod: CHECKED, indexable: weeks.length > 0, group: 'news' },
    { path: '/ai-image/free/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/llm/free/', lastmod: CHECKED, indexable: true, group: 'pages' },
    { path: '/deals/', lastmod: CHECKED, indexable: true, group: 'pages' },
  ];
  // free-plan pages are 301-redirected to the tool pricing page (#free-plan), so they are not listed
  for (const c of NEW_CATS) {
    rows.push({ path: `/${CAT[c].slug}/`, lastmod: catChecked(c), indexable: true, group: 'pages' });
    rows.push({ path: `/${CAT[c].slug}/cheapest/`, lastmod: catChecked(c), indexable: rowsForUnit(CAT[c].unit, (t) => t.categories.includes(c)).length >= 2, group: 'pages' });
  }
  for (const t of tools) {
    rows.push({ path: toolUrl(t), lastmod: t.sources[0]?.checked_at || CHECKED, indexable: t.status !== 'missing', group: 'tools' });
  }
  for (const id of ALT_IDS) {
    const t = toolById(id); if (!t) continue;
    rows.push({ path: altUrl(t), lastmod: CHECKED, indexable: !altThin(t) && altKept(t.id), group: 'comparisons' });
  }
  for (const [a, b] of VS_PAIRS) {
    const A = toolById(a), B = toolById(b); if (!A || !B) continue;
    rows.push({ path: `/${CAT[A.category].slug}/${vsSlug(a, b)}/`, lastmod: CHECKED, indexable: !vsThin(A, B) && vsKept(vsSlug(a, b)), group: 'comparisons' });
  }
  rows.push({ path: '/llm/', lastmod: LLM_CHECKED, indexable: true, group: 'pages' });
  rows.push({ path: '/llm/cheapest-api/', lastmod: LLM_CHECKED, indexable: true, group: 'pages' });
  rows.push({ path: '/llm/chat-subscriptions/', lastmod: LLM_CHECKED, indexable: true, group: 'pages' });
  rows.push({ path: '/calculators/llm-cost/', lastmod: LLM_CHECKED, indexable: true, group: 'pages' });
  for (const p of llmProviders) rows.push({ path: providerUrl(p), lastmod: LLM_CHECKED, indexable: !providerThin(p), group: 'tools' });
  for (const m of llmAllModels) rows.push({ path: modelUrl(m), lastmod: m.checked_at, indexable: !m.under_review, group: 'tools' });
  for (const [a, b] of LLM_VS) { const A = modelById(a), B = modelById(b); if (A && B) rows.push({ path: `/llm/${llmVsSlug(a, b)}/`, lastmod: LLM_CHECKED, indexable: !llmVsThin(A, B), group: 'comparisons' }); }
  { const live = USE_CASES.filter((u) => !ucThin(u)); rows.push({ path: '/cheapest-ai-for/', lastmod: live.map(ucChecked).sort().pop() || CHECKED, indexable: live.length > 0, group: 'pages' }); }
  for (const u of USE_CASES) rows.push({ path: ucUrl(u), lastmod: ucChecked(u) || CHECKED, indexable: !ucThin(u), group: 'pages' });
  for (const t of TASKS) rows.push({ path: `/calculators/${t.slug}/`, lastmod: CHECKED, indexable: taskRows(t).length >= 3, group: 'pages' });
  rows.push({ path: '/ai-price-index/monthly/', lastmod: CHECKED, indexable: months.length > 0, group: 'news' });
  for (const m of months) rows.push({ path: monthUrl(m.key), lastmod: m.through, indexable: true, group: 'news' });
  rows.push({ path: '/articles/', lastmod: articles[0]?.date_modified || CHECKED, indexable: articles.length > 0, group: 'news' });
  for (const a of articles) rows.push({ path: articleUrl(a), lastmod: a.date_modified, indexable: !articleNoindexed(a.slug), group: 'news' });
  rows.push({ path: '/news/', lastmod: newsUpdated() || CHECKED, indexable: newsItems.length > 0, group: 'news' });
  for (const n of newsItems) { if (HIGGS_MERGED_NEWS.includes(n.slug)) continue; rows.push({ path: newsItemUrl(n), lastmod: n.checked_at, indexable: !newsNoindexed(n.slug), group: 'news' }); }
  for (const p of newsPosts) rows.push({ path: newsUrl(p), lastmod: p.dateModified, indexable: true, group: 'news' });
  for (const w of weeks) rows.push({ path: weekUrl(w.key), lastmod: CHECKED, indexable: !w.thin, group: 'news' });
  for (const e of events) {
    rows.push({ path: eventUrl(e), lastmod: e.date_modified, indexable: true, group: 'events' });
  }
  const seen = new Set<string>();
  return rows.filter((r) => !isRedirected(r.path) && !seen.has(r.path) && seen.add(r.path));
}

