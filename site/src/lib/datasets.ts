// schema.org Dataset JSON-LD for the open data we publish (CSV downloads in /data/). Everything here is derived from the data files at build time:
// dates and temporal coverage come from the index history / check dates, never hard-coded. The licence (CC BY 4.0) is the one the site states on /ai-price-index/ ("Open data · CC BY 4.0").
import { indexPoints, tools, lastChecked } from './data';
import { LLM_CHECKED, llmModels } from './llm';

export const DATA_LICENSE = 'https://creativecommons.org/licenses/by/4.0/';
const CREATOR = { '@type': 'Organization', name: 'RenderCost', url: 'https://rendercost.com/' };
const abs = (site: URL | undefined, p: string) => new URL(p, site).href;

/** Date of the newest stored index point (history is append-only, so this is when the index last changed). */
export const indexLastDate = (): string => indexPoints.map((p) => p.date).sort().pop() as string;
export const indexFirstDate = (): string => indexPoints.map((p) => p.date).sort()[0];

export function priceIndexDatasets(site: URL | undefined) {
  const first = indexFirstDate(), last = indexLastDate();
  const common = { '@context': 'https://schema.org', '@type': 'Dataset', inLanguage: 'en', isAccessibleForFree: true, license: DATA_LICENSE, creator: CREATOR, publisher: CREATOR };
  const priceFiles = tools.map(lastChecked).sort();
  return [
    { ...common, name: 'RenderCost AI Price Index (history, CSV)', url: abs(site, '/ai-price-index/'), identifier: abs(site, '/data/price-index.csv'),
      description: 'Dated points of the RenderCost AI Price Index: for each point, the median of each tool’s lowest verified list price per second of AI video, per minute of speech, per AI image and per 1M LLM tokens (75% input / 25% output), in USD, with the number of tools, minimum, maximum and the API-only and plan-only medians. Every input is an official vendor price with a source and a check date; stored points are never revised or back-filled.',
      keywords: ['AI pricing', 'AI video cost per second', 'text to speech cost per minute', 'AI image cost per image', 'LLM API price per million tokens', 'price history'],
      dateModified: last, temporalCoverage: `${first}/${last}`,
      measurementTechnique: 'Median of per-tool lowest verified USD list rate per unit; prices read from official vendor pricing pages.',
      variableMeasured: [
        { '@type': 'PropertyValue', name: 'AI video, median USD per second', unitText: 'USD per second of video' },
        { '@type': 'PropertyValue', name: 'Text to speech, median USD per minute', unitText: 'USD per minute of speech' },
        { '@type': 'PropertyValue', name: 'Image generators, median USD per image', unitText: 'USD per image' },
        { '@type': 'PropertyValue', name: 'LLM APIs, median USD per 1M tokens (75% input / 25% output)', unitText: 'USD per 1M tokens' },
      ],
      distribution: [{ '@type': 'DataDownload', name: 'price-index.csv', encodingFormat: 'text/csv', contentUrl: abs(site, '/data/price-index.csv'), description: 'One row per index point and series.' }] },
    { ...common, name: 'RenderCost verified AI tool prices (CSV)', url: abs(site, '/ai-price-index/'), identifier: abs(site, '/data/prices.csv'),
      description: 'Every verified cost per unit of output (per second of video, per minute of audio, per image and similar) that RenderCost computes from official vendor pricing pages, with the formula, the assumptions, the source URL and the check date of each row.',
      keywords: ['AI tool pricing', 'cost per unit', 'AI video', 'AI voice', 'AI image'],
      dateModified: priceFiles[priceFiles.length - 1], temporalCoverage: `${priceFiles[0]}/${priceFiles[priceFiles.length - 1]}`,
      distribution: [{ '@type': 'DataDownload', name: 'prices.csv', encodingFormat: 'text/csv', contentUrl: abs(site, '/data/prices.csv') }] },
  ];
}

export function llmPriceDataset(site: URL | undefined) {
  // Licence: /embed/ states "The prices and index data are open under CC BY 4.0", which covers these LLM API prices too.
  return { '@context': 'https://schema.org', '@type': 'Dataset', inLanguage: 'en', isAccessibleForFree: true, license: DATA_LICENSE, creator: CREATOR, publisher: CREATOR,
    name: 'RenderCost LLM API prices (CSV)', url: abs(site, '/llm/'), identifier: abs(site, '/data/llm-prices.csv'),
    description: `Input, output, cached-input and batch prices per 1M tokens for ${llmModels.length} LLM API models, with context size, the blended 75% input / 25% output price, the source URL and the check date of every row, read from the providers’ official pricing pages.`,
    keywords: ['LLM API pricing', 'price per million tokens', 'GPT', 'Claude', 'Gemini'],
    dateModified: LLM_CHECKED, temporalCoverage: LLM_CHECKED,
    distribution: [{ '@type': 'DataDownload', name: 'llm-prices.csv', encodingFormat: 'text/csv', contentUrl: abs(site, '/data/llm-prices.csv') }] };
}
