import fx from '../../../data/fx.json';

/** ECB reference rates (data/fx.json, refreshed at build time by scripts/fetch_fx.py). USD is the source of truth. */
export const FX = fx as { source: string; source_url: string; rate_date: string; eur_usd: number; eur_gbp: number; usd_eur: number; usd_gbp: number };
