/** One-flag launch switch. Keep false until the owner approves a public deploy. */
export const INDEXABLE = process.env.PUBLIC_INDEXABLE === 'true';
export const SITE_URL = (process.env.SITE_URL || 'https://rendercost.com').replace(/\/$/, '');
export const SITE_NAME = 'RenderCost';
export const SITE_TAGLINE = 'The real cost of AI video, voice and image tools';
export const LOCALE = 'en';
export const TWITTER_HANDLE = ''; // set at launch if the owner wants a card site account
export const ORG = {
  name: SITE_NAME,
  description: 'Independent comparison of official AI tool prices, with a check date and a source link on every number.',
};
export function ogPath(slug = 'default') {
  return `/og/${slug}.png`;
}
