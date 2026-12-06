import data from '../../../src/data/etfIndexLinks.json';

/** tracks：交易所登记的跟踪指数就在指数全景里；related：跟踪指数未收录，给题材最接近的指数（tracked 为实际跟踪的指数）。 */
export type EtfIndexLink = { index: string; name: string; relation: 'tracks' | 'related'; tracked?: string };

const LINKS = (data as { links: Record<string, EtfIndexLink> }).links;

export function etfIndexLink(code: string): EtfIndexLink | undefined {
  return LINKS[code.trim()];
}

/** 指数全景是站点根目录下的独立页面（不在 /note 下），直接打开该指数的「位置全景」页签。 */
export function indexPositionUrl(index: string): string {
  return `/index-panorama/#/index/${encodeURIComponent(index)}?metric=position`;
}
