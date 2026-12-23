import alongamentoCoxaMarkup from '@/assets/football/alongamento-musculos-coxa.svg?raw';
import alongamentoLateralMarkup from '@/assets/football/alongamento-lateral.svg?raw';
import crescerMarkup from '@/assets/football/crescer-ate-ao-teto.svg?raw';
import equilibrioMarkup from '@/assets/football/equilibrio-numa-perna.svg?raw';
import gatoAssanhadoMarkup from '@/assets/football/gato-assanhado.svg?raw';
import marchaMarkup from '@/assets/football/marcha-no-lugar.svg?raw';
import ponteMarkup from '@/assets/football/ponte.svg?raw';
import pranchaMarkup from '@/assets/football/prancha-de-joelhos.svg?raw';
import respiracaoProfundaMarkup from '@/assets/football/respiracao-profunda.svg?raw';
import superHomemMarkup from '@/assets/football/super-homem.svg?raw';
import { programme } from './programme';

export interface MovementCue {
  /** What to do with the breath right now, in one word. */
  cue: string;
  /** What the body does meanwhile, one short line each. */
  details: readonly string[];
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

/** A timed exercise the player holds; the stopwatch does the counting. */
export interface FootballHold {
  /** Inline SVG whose CSS animations all share one loop. */
  markup: string;
  /** Shown while holding, unless the exercise names its sides. */
  cue: string;
  detail: string;
  /**
   * The loop is as long as the hold and starts with it: the player gets into
   * position, stays, and lets go on the last second. He waits in between.
   */
  synced?: boolean;
}

/** One stretch of the loop; it lasts until the given fraction. */
interface Phase extends MovementCue {
  until: number;
}

/**
 * Cues for a movement that runs once per loop. The fractions mirror the
 * keyframes in the SVG, so the two have to change together.
 */
function cuesFrom(phases: readonly Phase[]): FootballMovement['cueAt'] {
  return (loopFraction) =>
    phases.find((phase) => loopFraction < phase.until) ??
    phases[phases.length - 1];
}

const RIGHT_ARM = ['Braço direito', 'Perna esquerda'] as const;
const LEFT_ARM = ['Braço esquerdo', 'Perna direita'] as const;

/** The same movement twice, once for each pair of limbs. */
const superHomemCues = cuesFrom([
  { until: 0.03, cue: 'Prepara', details: RIGHT_ARM },
  { until: 0.17, cue: 'Expira', details: RIGHT_ARM },
  { until: 0.31, cue: 'Mantém', details: RIGHT_ARM },
  { until: 0.46, cue: 'Inspira', details: RIGHT_ARM },
  // The pause on all fours already announces the other pair.
  { until: 0.53, cue: 'Prepara', details: LEFT_ARM },
  { until: 0.67, cue: 'Expira', details: LEFT_ARM },
  { until: 0.81, cue: 'Mantém', details: LEFT_ARM },
  { until: 0.96, cue: 'Inspira', details: LEFT_ARM },
  { until: 1, cue: 'Prepara', details: RIGHT_ARM },
]);

const respiracaoCues = cuesFrom([
  { until: 0.04, cue: 'Prepara', details: ['Mãos nas costelas'] },
  { until: 0.48, cue: 'Inspira', details: ['Pelo nariz', 'As costelas abrem'] },
  { until: 0.94, cue: 'Expira', details: ['Pela boca', 'Devagar'] },
  { until: 1, cue: 'Prepara', details: ['Mãos nas costelas'] },
]);

const gatoCues = cuesFrom([
  { until: 0.03, cue: 'Prepara', details: ['De mãos e joelhos'] },
  { until: 0.42, cue: 'Expira', details: ['Costas para cima', 'Cabeça para baixo'] },
  { until: 0.86, cue: 'Inspira', details: ['Barriga para baixo', 'Olha para cima'] },
  { until: 1, cue: 'Prepara', details: ['De mãos e joelhos'] },
]);

const ponteCues = cuesFrom([
  { until: 0.05, cue: 'Prepara', details: ['Pés no chão'] },
  { until: 0.32, cue: 'Expira', details: ['Levanta a bacia', 'Devagar'] },
  { until: 0.57, cue: 'Inspira', details: ['Ombros no chão'] },
  // The programme gives no breath for the way down.
  { until: 0.88, cue: 'Desce', details: ['Devagar'] },
  { until: 1, cue: 'Prepara', details: ['Pés no chão'] },
]);

/** Keyed by exercise id; exercises without an entry keep their classic look. */
export const footballMovements: Readonly<
  Record<string, FootballMovement | undefined>
> = {
  'respiracao-profunda': {
    markup: respiracaoProfundaMarkup,
    loopMs: 10_000,
    repDoneAt: 0.94,
    cueAt: respiracaoCues,
  },
  'gato-assanhado': {
    markup: gatoAssanhadoMarkup,
    loopMs: 9_000,
    repDoneAt: 0.98,
    cueAt: gatoCues,
  },
  ponte: {
    markup: ponteMarkup,
    loopMs: 8_000,
    repDoneAt: 0.88,
    cueAt: ponteCues,
  },
  'cao-de-caca': {
    markup: superHomemMarkup,
    loopMs: 11_000,
    repDoneAt: 0.96,
    cueAt: superHomemCues,
  },
};

/** Timed exercises, keyed by exercise id. */
export const footballHolds: Readonly<Record<string, FootballHold | undefined>> =
  {
    'marcha-no-lugar': {
      markup: marchaMarkup,
      cue: 'Marcha',
      detail: 'Costas direitas',
    },
    'crescer-ate-ao-teto': {
      markup: crescerMarkup,
      cue: 'Cresce',
      detail: 'Ombros relaxados',
      synced: true,
    },
    'prancha-de-joelhos': {
      markup: pranchaMarkup,
      cue: 'Mantém',
      detail: 'Costas direitas\nRespira',
    },
    'equilibrio-numa-perna': {
      markup: equilibrioMarkup,
      cue: 'Equilíbrio',
      detail: 'Respira normalmente',
    },
    'alongamento-lateral': {
      markup: alongamentoLateralMarkup,
      cue: 'Estica',
      detail: 'Não prendas a respiração',
    },
    'alongamento-musculos-coxa': {
      markup: alongamentoCoxaMarkup,
      cue: 'Estica',
      detail: 'Costas direitas',
    },
  };

/** In programme order. */
export const footballExerciseIds = programme
  .map(({ id }) => id)
  .filter((id) => id in footballMovements || id in footballHolds);
