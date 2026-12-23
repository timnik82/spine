import type { SwimFrames } from '@/components/SwimmingAnimal';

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
  /** Set when the picture is a column of frames rather than a still. */
  swim?: SwimFrames;
  /** Height of the path from the top of the screen, in per cent. */
  top?: number;
  /** File in public/sounds/worlds, without extension. */
  sound?: string;
}

const definitions = {
  morcego: { image: '/visitors/morcego.svg', size: 28, motion: 'cross', seconds: 9, top: 25, sound: 'morcego' },
  morcegos: { image: '/visitors/morcegos.svg', size: 34, motion: 'cross', seconds: 15, top: 22, sound: 'morcegos' },
  aranha: { image: '/visitors/aranha.svg', size: 13, motion: 'drop', seconds: 12, sound: 'aranha' },
  coruja: { image: '/visitors/coruja.webp', size: 26, motion: 'cross', seconds: 11, top: 23, sound: 'coruja' },
  pterossauro: { image: '/visitors/pterossauro.webp', size: 30, motion: 'cross', seconds: 12, top: 24, sound: 'pterossauro' },
  braquiossauro: { size: 0, motion: 'heard', seconds: 5, sound: 'braquiossauro' },
  arara: { image: '/visitors/arara.webp', size: 24, motion: 'cross', seconds: 9, top: 25, sound: 'arara' },
  gaivota: { image: '/visitors/gaivota.webp', size: 20, motion: 'cross', seconds: 12, top: 26, sound: 'gaivotas' },
  tubarao: {
    image: '/visitors/tubarao.webp',
    size: 52,
    motion: 'cross',
    seconds: 13,
    top: 22,
    sound: 'tubarao',
    swim: { count: 24, aspect: 600 / 271, beat: 1.7 },
  },
  baleia: {
    image: '/visitors/baleia.webp',
    size: 66,
    motion: 'cross',
    seconds: 22,
    top: 17,
    sound: 'baleia',
    swim: { count: 32, aspect: 600 / 361, beat: 3.6 },
  },
  lula: { size: 0, motion: 'heard', seconds: 5, sound: 'lula' },
  meteoro: { size: 24, motion: 'streak', seconds: 1.6, top: 9 },
} as const satisfies Record<string, Visitor>;

export type VisitorId = keyof typeof definitions;

export const visitors: Readonly<Record<VisitorId, Visitor>> = definitions;
