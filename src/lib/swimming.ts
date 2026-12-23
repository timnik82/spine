/**
 * A swimming animal made from one still picture: the picture is cut into
 * upright strips and a wave runs through them from the head to the tail.
 */
export type SwimStyle = 'shark' | 'whale';

export const SWIM_STRIPS = 16;
const MOMENTS = 12;

interface Swim {
  /** Seconds for one full beat of the tail. */
  beat: number;
  /** Waves along the body at any moment. */
  waves: number;
  /** Sideways reach at a point from the nose (0) to the tail (1), in body lengths. */
  reach: (s: number) => number;
}

const swims: Record<SwimStyle, Swim> = {
  // Fish bend sideways. The head barely moves, the tail sweeps.
  shark: { beat: 1.9, waves: 0.85, reach: (s) => 0.012 + 0.13 * s ** 2.2 },
  // Whales bend up and down.
  whale: { beat: 4.6, waves: 0.7, reach: (s) => 0.008 + 0.055 * s ** 2 },
};

/** The camera looks slightly from the front, so a sideways sweep shows. */
const VIEW = (24 * Math.PI) / 180;
/** How much nearer and larger the tail gets when it sweeps to the camera. */
const DEPTH = 0.55;

const bend = ({ reach, waves }: Swim, s: number, time: number) =>
  reach(s) * Math.sin(2 * Math.PI * (time - s * waves));

/**
 * Where the edges between the strips are, from the tail at the left edge of
 * the picture to the nose at the right, all in body lengths. Neighbouring
 * strips share an edge, so the body never comes apart.
 */
function edges(style: SwimStyle, time: number) {
  const swim = swims[style];
  const points = Array.from({ length: SWIM_STRIPS + 1 }, (_, index) => {
    const s = 1 - index / SWIM_STRIPS;
    return { x: index / SWIM_STRIPS, bend: bend(swim, s, time) };
  });
  if (style === 'whale') return points;

  // A stretch of body that turns away from the camera looks shorter. Measured
  // from the nose, which leads the way.
  let x = 1;
  for (let index = SWIM_STRIPS; index >= 0; index -= 1) {
    if (index < SWIM_STRIPS) {
      const sideways = points[index + 1].bend - points[index].bend;
      const along = Math.sqrt(1 / SWIM_STRIPS ** 2 - sideways ** 2);
      x -= along + sideways * Math.tan(VIEW);
    }
    points[index].x = x;
  }
  return points;
}

const round = (value: number) => Number(value.toFixed(4));

/** The transform of one strip; `aspect` is the picture's width over height. */
export function stripTransform(
  style: SwimStyle,
  strip: number,
  time: number,
  aspect: number
): string {
  const all = edges(style, time);
  const [left, right] = [all[strip], all[strip + 1]];
  const rest = strip / SWIM_STRIPS;

  if (style === 'whale') {
    const slope = (right.bend - left.bend) * SWIM_STRIPS;
    const angle = (Math.atan(slope) * 180) / Math.PI;
    return `translateY(${round(left.bend * aspect * 100)}%) skewY(${round(angle)}deg)`;
  }

  const width = (right.x - left.x) * SWIM_STRIPS;
  const shift = (left.x - rest) * SWIM_STRIPS;
  const height = 1 + DEPTH * ((left.bend + right.bend) / 2);
  return `translateX(${round(shift * 100)}%) scale(${round(width)}, ${round(height)})`;
}

export const swimAnimation = (style: SwimStyle, strip: number) =>
  `fb-swim-${style}-${strip}`;

export const swimBeat = (style: SwimStyle) => swims[style].beat;

/** Keyframes for all strips; linear in between, so shared edges stay shared. */
export function swimKeyframes(style: SwimStyle, aspect: number): string {
  return Array.from({ length: SWIM_STRIPS }, (_, strip) => {
    const steps = Array.from({ length: MOMENTS + 1 }, (_, moment) => {
      const time = moment / MOMENTS;
      const transform = stripTransform(style, strip, time, aspect);
      return `${round(time * 100)}%{transform:${transform}}`;
    });
    return `@keyframes ${swimAnimation(style, strip)}{${steps.join('')}}`;
  }).join('');
}
