import type { JointedBody } from '@/components/JointedAnimal';
import type { FrameLoop } from '@/components/MovingAnimal';
import { baleia } from '@/data/baleiaJoints';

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
  frames?: FrameLoop;
  /** Set when the picture is a still that the browser bends. */
  joints?: { beat: number; body: JointedBody };
  /** Height of the path from the top of the screen, in per cent. */
  top?: number;
  /** File in public/sounds/worlds, without extension. */
  sound?: string;
}

const definitions = {
  morcego: { image: '/visitors/morcego.svg', size: 28, motion: 'cross', seconds: 9, top: 25, sound: 'morcego' },
  morcegos: { image: '/visitors/morcegos.svg', size: 34, motion: 'cross', seconds: 15, top: 22, sound: 'morcegos' },
  aranha: { image: '/visitors/aranha.svg', size: 13, motion: 'drop', seconds: 12, sound: 'aranha' },
  coruja: {
    image: '/visitors/coruja.webp',
    size: 32,
    motion: 'cross',
    seconds: 11,
    top: 17,
    sound: 'coruja',
    frames: { count: 31, aspect: 380 / 321, beat: 1.3 },
  },
  pterossauro: {
    image: '/visitors/pterossauro.webp',
    size: 40,
    motion: 'cross',
    seconds: 11,
    top: 17,
    sound: 'pterossauro',
    frames: { count: 30, aspect: 480 / 284, beat: 1.3 },
  },
  braquiossauro: { size: 0, motion: 'heard', seconds: 5, sound: 'braquiossauro' },
  arara: {
    image: '/visitors/arara.webp',
    size: 32,
    motion: 'cross',
    seconds: 9,
    top: 18,
    sound: 'arara',
    frames: { count: 21, aspect: 420 / 400, beat: 0.8 },
  },
  gaivota: {
    image: '/visitors/gaivota.webp',
    size: 30,
    motion: 'cross',
    seconds: 11,
    top: 21,
    sound: 'gaivotas',
    frames: { count: 22, aspect: 420 / 254, beat: 0.9 },
  },
  tubarao: {
    image: '/visitors/tubarao.webp',
    size: 52,
    motion: 'cross',
    seconds: 13,
    top: 22,
    sound: 'tubarao',
    frames: { count: 40, aspect: 600 / 271, beat: 1.7 },
  },
  baleia: {
    image: '/visitors/baleia.webp',
    size: 66,
    motion: 'cross',
    seconds: 22,
    top: 17,
    sound: 'baleia',
    joints: { beat: 3.6, body: baleia },
  },
  lula: { size: 0, motion: 'heard', seconds: 5, sound: 'lula' },
  meteoro: { size: 24, motion: 'streak', seconds: 1.6, top: 9 },
} as const satisfies Record<string, Visitor>;

export type VisitorId = keyof typeof definitions;

export const visitors: Readonly<Record<VisitorId, Visitor>> = definitions;
