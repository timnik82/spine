/** Something that crosses a world now and then, with a sound of its own. */
export interface Visitor {
  image?: string;
  /** Width as a share of the shorter side of the screen, in per cent. */
  size: number;
  /**
   * `cross` passes from one side to the other, `drop` comes down on a thread
   * and goes back up, `streak` flashes across the sky, `heard` stays unseen.
   */
  motion: 'cross' | 'drop' | 'streak' | 'heard';
  seconds: number;
  /** Height of the path from the top of the screen, in per cent. */
  top?: number;
  /** File in public/sounds/worlds, without extension. */
  sound?: string;
}

const definitions = {
  morcego: { image: '/visitors/morcego.svg', size: 28, motion: 'cross', seconds: 9, top: 20, sound: 'morcego' },
  morcegos: { image: '/visitors/morcegos.svg', size: 34, motion: 'cross', seconds: 15, top: 16, sound: 'morcegos' },
  aranha: { image: '/visitors/aranha.svg', size: 13, motion: 'drop', seconds: 12, sound: 'aranha' },
  coruja: { image: '/visitors/coruja.webp', size: 26, motion: 'cross', seconds: 11, top: 17, sound: 'coruja' },
  pterossauro: { image: '/visitors/pterossauro.webp', size: 30, motion: 'cross', seconds: 12, top: 16, sound: 'pterossauro' },
  braquiossauro: { size: 0, motion: 'heard', seconds: 5, sound: 'braquiossauro' },
  arara: { image: '/visitors/arara.webp', size: 24, motion: 'cross', seconds: 9, top: 20, sound: 'arara' },
  gaivota: { image: '/visitors/gaivota.webp', size: 20, motion: 'cross', seconds: 12, top: 18, sound: 'gaivotas' },
  tubarao: { image: '/visitors/tubarao.webp', size: 44, motion: 'cross', seconds: 18, top: 24, sound: 'tubarao' },
  baleia: { image: '/visitors/baleia.webp', size: 60, motion: 'cross', seconds: 28, top: 14, sound: 'baleia' },
  lula: { size: 0, motion: 'heard', seconds: 5, sound: 'lula' },
  meteoro: { size: 24, motion: 'streak', seconds: 1.6, top: 9 },
} as const satisfies Record<string, Visitor>;

export type VisitorId = keyof typeof definitions;

export const visitors: Readonly<Record<VisitorId, Visitor>> = definitions;
