import articlesJson from '../../../data/articles.json';

/** Editorial articles (monthly roundups, cost questions answered from our data, price-change explainers).
 *  Metadata lives in data/articles.json so sitemap, feeds, llms.txt and OG images share one list. */
export type Article = { slug: string; type: 'monthly_roundup' | 'cost_question' | 'price_news'; title: string; h1: string; description: string; date_published: string; date_modified: string; og_kicker: string; og_title: string };
export const articles: Article[] = ((articlesJson as any).articles as Article[]).slice().sort((a, b) => b.date_published.localeCompare(a.date_published) || a.slug.localeCompare(b.slug));
export const articleUrl = (a: { slug: string }) => `/articles/${a.slug}/`;
export const articleBySlug = (slug: string) => { const a = articles.find((x) => x.slug === slug); if (!a) throw new Error(`article ${slug} missing in data/articles.json`); return a; };
export const TYPE_LABEL: Record<Article['type'], string> = { monthly_roundup: 'Monthly roundup', cost_question: 'Cost question', price_news: 'Price change' };
