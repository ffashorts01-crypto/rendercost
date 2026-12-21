import { SITE_URL, SITE_NAME } from './site';

export function absoluteUrl(path: string): string {
  const origin = SITE_URL.endsWith('/') ? SITE_URL.slice(0, -1) : SITE_URL;
  return origin + (path.startsWith('/') ? path : '/' + path);
}

export function articleSchema(opts: {
  headline: string;
  datePublished: string;
  dateModified: string;
  url: string;
}) {
  return {
    '@context': 'https://schema.org',
    '@type': 'Article',
    headline: opts.headline,
    datePublished: opts.datePublished,
    dateModified: opts.dateModified,
    inLanguage: 'en',
    mainEntityOfPage: absoluteUrl(opts.url),
    author: { '@type': 'Organization', name: SITE_NAME },
    publisher: { '@type': 'Organization', name: SITE_NAME },
  };
}

export function faqSchema(items: { q: string; a: string }[]) {
  return {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    mainEntity: items.map((f) => ({
      '@type': 'Question',
      name: f.q,
      acceptedAnswer: { '@type': 'Answer', text: f.a },
    })),
  };
}

/**
 * Structured data for a priced AI tool / API / plan family.
 * We are NOT a seller, so we never emit schema.org Product (Google reads Product + Offer as a merchant listing
 * and asks for shipping, returns, ratings). We also avoid SoftwareApplication: Google requires aggregateRating
 * or review for it and we have no real user ratings. Service + Offer carries the same facts (name, provider,
 * official prices with a link to the vendor's pricing page) without triggering a rich-result type.
 * The page's OG image and description are added in Base.astro for every top-level object that lacks them.
 */
export const PRICED_TYPE = 'Service';
export const FORBIDDEN_TYPES = ['Product', 'ProductGroup', 'IndividualProduct', 'SoftwareApplication', 'WebApplication', 'MobileApplication', 'AggregateRating', 'Review'];
export const MERCHANT_ONLY_FIELDS = ['shippingDetails', 'hasMerchantReturnPolicy', 'availability', 'aggregateRating', 'review', 'gtin', 'sku', 'mpn'];

export function pricedService(o: {
  name: string; description: string; pagePath: string; category: string; serviceType?: string;
  provider: { name: string; url?: string }; vendorUrl?: string; offers: any[]; dateModified?: string; // dateModified is not a Service property; kept in the signature for callers, not emitted
}) {
  return {
    '@context': 'https://schema.org',
    '@type': PRICED_TYPE,
    name: o.name,
    description: o.description,
    serviceType: o.serviceType || o.category,
    category: o.category,
    url: o.vendorUrl || o.provider.url,
    mainEntityOfPage: absoluteUrl(o.pagePath),
    provider: { '@type': 'Organization', name: o.provider.name, ...(o.provider.url ? { url: o.provider.url } : {}) },
    offers: o.offers,
  };
}

/** One published price. url = the vendor's official pricing page (stable). */
export function priceOffer(o: { name: string; price: number; currency: string; url: string; validUntil?: string | null; unit?: { value: number; unitText: string } }) {
  const x: any = { '@type': 'Offer', name: o.name, price: o.price, priceCurrency: o.currency, url: o.url };
  if (o.validUntil) x.priceValidUntil = o.validUntil;
  if (o.unit) x.priceSpecification = { '@type': 'UnitPriceSpecification', price: o.price, priceCurrency: o.currency, referenceQuantity: { '@type': 'QuantitativeValue', value: o.unit.value, unitText: o.unit.unitText } };
  return x;
}
