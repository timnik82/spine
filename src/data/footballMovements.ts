import superHomemMarkup from '@/assets/football/super-homem.svg?raw';

export interface MovementCue {
  /** What to do with the breath and the body right now. */
  cue: string;
  /** Which limbs are working, one per line. */
  limbs: readonly string[];
}

/** An exercise the football player has been drawn and animated for. */
export interface FootballMovement {
  /** Inline SVG whose CSS animations all share one loop of `loopMs`. */
  markup: string;
  loopMs: number;
  /** Fraction of the loop at which a repetition counts as finished. */
  repDoneAt: number;
  cueAt: (loopFraction: number) => MovementCue;
}

const RIGHT_ARM = ['Braço direito', 'Perna esquerda'] as const;
const LEFT_ARM = ['Braço esquerdo', 'Perna direita'] as const;

/**
 * Mirrors the keyframes in super-homem.svg, which run the same movement twice
 * per loop, once for each pair of limbs: out until 17%, held until 31%, back
 * until 46%, then a pause on all fours that already announces the other pair.
 */
function superHomemCue(loopFraction: number): MovementCue {
  const firstHalf = loopFraction < 0.5;
  const half = loopFraction % 0.5;
  const current = firstHalf ? RIGHT_ARM : LEFT_ARM;
  const next = firstHalf ? LEFT_ARM : RIGHT_ARM;

  if (half < 0.03) return { cue: 'Prepara', limbs: current };
  if (half < 0.17) return { cue: 'Expira', limbs: current };
  if (half < 0.31) return { cue: 'Mantém', limbs: current };
  if (half < 0.46) return { cue: 'Inspira', limbs: current };
  return { cue: 'Prepara', limbs: next };
}

/** Keyed by exercise id; exercises without an entry keep their classic look. */
export const footballMovements: Readonly<
  Record<string, FootballMovement | undefined>
> = {
  'cao-de-caca': {
    markup: superHomemMarkup,
    loopMs: 11_000,
    repDoneAt: 0.96,
    cueAt: superHomemCue,
  },
};

export const footballExerciseIds = Object.keys(footballMovements);
