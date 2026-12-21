import { history, toolById, toolUrl, costsFor, rowsForUnit, money, CHECKED, type Tool } from './data';

/** Price-change posts are built ONLY from human-merged history entries (data/history.json) plus the plan/rate rows they point at.
 *  No entry in history -> no post. Prose is limited to facts in the data and arithmetic on them. */
export type NewsFact = { label: string; value: string; src?: string };
export type NewsPost = {
  slug: string; tool: Tool; entry: any; title: string; h1: string; desc: string; lead: string; datePublished: string; dateModified: string;
  facts: NewsFact[]; sections: { h: string; p: string[] }[]; faq: { q: string; a: string }[]; also: { href: string; name: string }[];
};

const fmtDate = (d: string) => new Date(d + 'T00:00:00Z').toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC' });
const firstSeen = (tool_id: string, item: string) => history.find((h) => h.tool_id === tool_id && h.item === item && h.change === 'first_seen')?.date;

type Builder = (e: any, t: Tool) => Omit<NewsPost, 'slug' | 'tool' | 'entry' | 'datePublished' | 'dateModified'> | null;
const BUILDERS: Record<string, { slug: string; build: Builder }> = {
  'elevenlabs/starter_m/promo_ends': {
    slug: 'elevenlabs-1-dollar-first-month-offer-ends-dec-15',
    build: (e, t) => {
      const starter = t.plans.find((p) => p.id === 'starter_m'); const creator = t.plans.find((p) => p.id === 'creator_m');
      const cost = costsFor(t.id).find((c) => c.id === 'starter_m_min');
      if (!starter || starter.promo_price == null || !cost) return null;
      const past = e.date <= CHECKED; const d = fmtDate(e.date);
      const promoPerMin = starter.promo_price / (starter.price! / cost.value);
      const mins = Math.round(starter.price! / cost.value);
      return {
        title: `ElevenLabs “first month for $1” offer ${past ? 'ended on' : 'ends'} ${d}`,
        h1: `ElevenLabs $1 first-month offer ${past ? 'ended on' : 'ends'} ${d}`,
        desc: `ElevenLabs lists a $1 first month on Starter, then $${starter.price} a month. ${past ? `The offer ended on ${d}` : `The offer ends ${d}`}. What it means per minute of speech, from the official page checked ${starter.checked_at}.`,
        lead: `The ElevenLabs pricing page advertises “first month for $1” on the Starter plan and says the offer ends ${d}. After the first month Starter is $${starter.price} a month. Here is what that does to the cost of a minute of speech.`,
        facts: [
          { label: 'Starter, first month', value: money(starter.promo_price), src: starter.source_url },
          { label: 'Starter, from month two', value: `${money(starter.price!)} / month`, src: starter.source_url },
          { label: 'Vendor-stated minutes on Starter', value: `about ${mins} TTS minutes`, src: starter.source_url },
          { label: 'Offer end date on the page', value: d, src: starter.source_url },
          ...(creator && creator.promo_price != null ? [{ label: 'Creator, first month', value: `${money(creator.promo_price)} then ${money(creator.price!)} / month`, src: creator.source_url }] : []),
        ],
        sections: [
          { h: 'What changes in cost per minute', p: [
            `For the one promotional month, ${money(starter.promo_price)} for about ${mins} minutes is roughly ${money(promoPerMin)} per minute. From the second month it is ${money(starter.price!)} for the same allowance, which is ${money(cost.value)} per minute (${cost.formula}).`,
            `The promotional month is a one-time price. It does not change ElevenLabs’ place in our rankings, which always use list prices and leave promotional rows out.`] },
          ...(creator && creator.promo_price != null ? [{ h: 'Creator plan', p: [`The page also shows Creator at ${money(creator.promo_price)} for the first month and ${money(creator.price!)} after. ${creator.promo_ends ? `It lists an end date of ${fmtDate(creator.promo_ends)}.` : 'The wording we captured does not give an end date for the Creator offer.'}`] }] : []),
          { h: 'Source and check', p: [`Quoted from the vendor: “${starter.evidence}”. Checked ${starter.checked_at}. Offers can change without notice; confirm at checkout.`] },
        ],
        faq: [
          { q: 'When does the ElevenLabs $1 first-month offer end?', a: `The official pricing page we checked on ${starter.checked_at} says the offer ends ${d}.` },
          { q: 'How much is ElevenLabs Starter after the first month?', a: `${money(starter.price!)} per month, per the same page, with about ${mins} minutes of text to speech included according to the vendor.` },
        ],
        also: [{ href: toolUrl(t), name: 'ElevenLabs pricing' }, { href: '/ai-voice/cost-per-minute/', name: 'AI voice cost per minute' }, { href: '/calculators/1-hour-voiceover/', name: 'Cost of 1 hour of AI voiceover' }],
      };
    },
  },
  'flux-bfl/f31fast_1k/promo_ends': {
    slug: 'flux-3-1-fast-50-percent-discount-ends-dec-17',
    build: (e, t) => {
      const fast = t.rates.find((r) => r.id === 'f31fast_1k'); const quality = t.rates.find((r) => r.id === 'f31q_1k');
      const klein = costsFor(t.id).find((c) => c.id === 'f3klein');
      if (!fast || e.old == null) return null;
      const past = e.date <= CHECKED; const d = fmtDate(e.date);
      const beats = klein && e.old < klein.value;
      return {
        title: `FLUX 3.1 Fast 50% discount ${past ? 'ended on' : 'ends'} ${d}: price per image`,
        h1: `FLUX 3.1 Fast 50% discount ${past ? 'ended on' : 'ends'} ${d}`,
        desc: `Black Forest Labs lists FLUX 3.1 Image Fast at 50% off until ${d}: 1K images ${money(e.old)} during the offer versus ${money(fast.money!)} list. Official page checked ${fast.checked_at}.`,
        lead: `Black Forest Labs’ pricing page marks FLUX 3.1 Image Fast as 50% off until ${d}. During the offer a 1K image is ${money(e.old)}; at list price it is ${money(fast.money!)}.`,
        facts: [
          { label: 'FLUX 3.1 Image Fast, 1K, list', value: `${money(fast.money!)} / image`, src: fast.source_url },
          { label: 'FLUX 3.1 Image Fast, 1K, during offer', value: `${money(e.old)} / image`, src: fast.source_url },
          { label: 'Offer end date', value: d, src: fast.source_url },
          ...(quality ? [{ label: 'FLUX 3.1 Image Quality, 1K, as quoted', value: '$0.03 and $0.015 / image (both shown on the page)', src: quality.source_url }] : []),
          ...(klein ? [{ label: 'FLUX 3 Image Klein, 1K', value: `${money(klein.value)} / image`, src: klein.source_url }] : []),
        ],
        sections: [
          { h: 'What it means for the cheapest image price', p: [
            klein ? (beats ? `FLUX 3 Image Klein at ${money(klein.value)} is our lowest list-price image rate. During the offer, FLUX 3.1 Fast at ${money(e.old)} undercuts it. After ${d} the Fast rate returns to ${money(fast.money!)}, so Klein is cheaper again.` : `FLUX 3 Image Klein is listed at ${money(klein.value)} per image.`) : 'Compare the list price against other image generators on the image cost page.',
            'Our cheapest-image rankings use list prices and exclude promotional rows, so the discount does not move FLUX in the table.'] },
          { h: 'Source and check', p: [`Quoted from the vendor: “${fast.evidence}”. Checked ${fast.checked_at}.`] },
        ],
        faq: [
          { q: 'When does the FLUX 3.1 Fast 50% discount end?', a: `The official pricing page we checked on ${fast.checked_at} says the discount runs until ${d}.` },
          { q: 'What does FLUX 3.1 Fast cost per image after the offer?', a: `${money(fast.money!)} per 1K image at list price, according to the same page.` },
        ],
        also: [{ href: toolUrl(t), name: 'FLUX pricing' }, { href: '/ai-image/cost-per-image/', name: 'AI image cost per image' }, { href: '/calculators/100-product-images/', name: 'Cost of 100 AI product images' }],
      };
    },
  },
  'google-tts/gem38tts/announced': {
    slug: 'gemini-3-8-flash-tts-price-doubles-jan-1-2027',
    build: (e, t) => {
      const rate = t.rates.find((r) => r.id === 'gem38tts');
      if (!rate || e.old == null || e.new == null) return null;
      const past = e.date <= CHECKED; const d = fmtDate(e.date);
      const perMinNow = e.old * 6, perMinNext = e.new * 6;
      const others = rowsForUnit('audio_minute').filter((c) => c.tool_id !== t.id).sort((a, b) => a.value - b.value);
      const cheaperAfter = others.filter((c) => c.value < perMinNext);
      return {
        title: `Gemini 3.8 Flash TTS price doubles ${d}: cost per minute of speech`,
        h1: `Gemini 3.8 Flash TTS output price doubles ${d}`,
        desc: `Google lists Gemini 3.8 Flash TTS audio output at ${money(e.old)} per 10 seconds until December 31, 2026 and ${money(e.new)} from ${d}. That is ${money(perMinNow)} versus ${money(perMinNext)} per minute. Checked ${rate.checked_at}.`,
        lead: `Google’s Gemini API pricing page lists Gemini 3.8 Flash TTS audio output at ${money(e.old)} per 10 seconds through December 31, 2026, rising to ${money(e.new)} per 10 seconds ${past ? 'on' : 'from'} ${d}. In minutes, that is ${money(perMinNow)} rising to ${money(perMinNext)}.`,
        facts: [
          { label: 'Until December 31, 2026', value: `${money(e.old)} per 10 s of audio (${money(perMinNow)} / min)`, src: rate.source_url },
          { label: `From ${d}`, value: `${money(e.new)} per 10 s of audio (${money(perMinNext)} / min)`, src: rate.source_url },
          { label: 'Change', value: `${(e.new / e.old).toFixed(1).replace(/\.0$/, '')}× (audio output only)` },
        ],
        sections: [
          { h: 'Where the new price lands', p: [
            cheaperAfter.length ? `At ${money(perMinNext)} per minute, the Gemini rate is still lower than ${others.length - cheaperAfter.length === 0 ? 'every other' : 'some'} per-minute rates in our data, but ${cheaperAfter.map((c) => `${toolById(c.tool_id)?.name} (${money(c.value)})`).join(', ')} would be cheaper.` : `At ${money(perMinNext)} per minute, the Gemini rate stays below the other per-minute rates we have: ${others.slice(0, 3).map((c) => `${toolById(c.tool_id)?.name} ${money(c.value)}${c.approx ? ' (~)' : ''}`).join(', ')}.`,
            'Per-minute figures are the vendor’s per-10-second price multiplied by six. Input text tokens are billed separately and are not included.'] },
          { h: 'Source and check', p: [`Quoted from the vendor: “${rate.evidence}”. Checked ${rate.checked_at}.`] },
        ],
        faq: [
          { q: 'When does the Gemini 3.8 Flash TTS price increase?', a: `Google’s page we checked on ${rate.checked_at} says the higher price starts on ${d}.` },
          { q: 'How much does Gemini 3.8 Flash TTS cost per minute?', a: `${money(perMinNow)} per minute of audio output until December 31, 2026 and ${money(perMinNext)} per minute afterwards (the vendor’s per-10-second price multiplied by six).` },
        ],
        also: [{ href: toolUrl(t), name: 'Google Cloud TTS and Gemini TTS pricing' }, { href: '/ai-voice/cost-per-minute/', name: 'AI voice cost per minute' }, { href: '/ai-voice/cheapest/', name: 'Cheapest text to speech' }],
      };
    },
  },
};

export const newsPosts: NewsPost[] = history
  .filter((h) => h.change === 'promo_ends' || h.change === 'announced')
  .map((e) => {
    const b = BUILDERS[`${e.tool_id}/${e.item}/${e.change}`]; const t = toolById(e.tool_id);
    if (!b || !t) return null as any;
    const post = b.build(e, t); if (!post) return null as any;
    const checked = [t.plans, t.rates].flat().filter((x: any) => x.id === e.item).map((x: any) => x.checked_at)[0] || CHECKED;
    return { slug: b.slug, tool: t, entry: e, datePublished: firstSeen(e.tool_id, e.item) || checked, dateModified: checked, ...post } as NewsPost;
  }).filter(Boolean);
export const newsUrl = (p: NewsPost) => `/changes/${p.slug}/`;
