import keep from '../../../data/seo_keep.json';
import { freePages, freePageUrl } from './free';
import { toolById, toolUrl } from './data';

/** SEO recovery keep lists (data/seo_keep.json). Comparison pages outside the lists stay live but are noindex and not in the sitemap. */
const KEEP_VS = new Set<string>((keep as any).keep_vs);
const KEEP_ALT = new Set<string>((keep as any).keep_alternatives);
export const vsKept = (slug: string) => KEEP_VS.has(slug);
export const altKept = (toolId: string) => KEEP_ALT.has(toolId);

/** Old URL -> target URL. Mirrored in site/public/_redirects (check_site.py verifies both match). */
export const REDIRECTS: Record<string, string> = { ...((keep as any).redirects as Record<string, string>) };
// free-plan pages moved onto the tool pricing page (section #free-plan)
for (const e of freePages) { const t = toolById(e.id); if (t) REDIRECTS[freePageUrl(e)] = toolUrl(t) + '#free-plan'; }
// consolidated Higgsfield Ultra 9,000 annual price history
export const HIGGS_HISTORY_SLUG = 'higgsfield-ultra-9000-annual-price-history-december-2026';
export const HIGGS_MERGED_NEWS = [
  'higgsfield-raises-ultra-9000-annual-price-december-2026',
  'higgsfield-cuts-ultra-9000-annual-price-december-2026',
  'higgsfield-ultra-9000-annual-back-to-119-december-2026',
  'higgsfield-ultra-9000-annual-back-to-115-december-2026',
  'higgsfield-ultra-9000-annual-up-to-119-again-late-december-2026',
];
for (const s of HIGGS_MERGED_NEWS) REDIRECTS['/news/' + s + '/'] = '/news/' + HIGGS_HISTORY_SLUG + '/';
REDIRECTS['/contact/'] = '/about/#contact';

export const isRedirected = (path: string) => path in REDIRECTS;
/** Target path without the #anchor. */
export const redirectTarget = (path: string) => (REDIRECTS[path] || '').split('#')[0];

/** Content cleanup (Dec 2026): minor news posts and weak articles that stay live but are noindex and not listed in the sitemap. */
const NOINDEX_NEWS = new Set<string>((keep as any).noindex_news || []);
const NOINDEX_ARTICLES = new Set<string>((keep as any).noindex_articles || []);
export const newsNoindexed = (slug: string) => NOINDEX_NEWS.has(slug);
export const articleNoindexed = (slug: string) => NOINDEX_ARTICLES.has(slug);
