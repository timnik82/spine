import type { VisitorId } from './visitors';

/** The places a football-mode exercise can happen in. */

export interface WorldLayer {
  src: string;
  /** Animation class from football.css; none leaves the layer still. */
  motion?: string;
}

export interface World {
  id: string;
  /** The picture, wide enough to be cropped to either orientation. */
  image: string;
  /**
   * Which part of the width survives a portrait crop, as an
   * `object-position` percentage. Every subject sits right of the player.
   */
  focusX: number;
  /** The same for the height; the default keeps the foreground. */
  focusY?: number;
  /** Drawn over the picture with the same crop, so they stay registered. */
  layers?: readonly WorldLayer[];
  fog?: boolean;
  birds?: boolean;
  /** Animals that come by, in this order. */
  visitors?: readonly VisitorId[];
  /** Set when the picture has no foreground of its own to stand on. */
  floor?: string;
}

export const worlds: readonly World[] = [
  {
    id: 'castelo',
    image: '/worlds/castelo.webp',
    focusX: 78,
    layers: [
      { src: '/worlds/castelo-relampago.svg', motion: 'fb-lightning' },
      { src: '/worlds/castelo-janelas-1.webp', motion: 'fb-glow-1' },
      { src: '/worlds/castelo-janelas-2.webp', motion: 'fb-glow-2' },
      { src: '/worlds/castelo-janelas-3.webp', motion: 'fb-glow-3' },
      { src: '/worlds/castelo-lanternas.svg' },
    ],
    fog: true,
    birds: true,
    visitors: ['aranha', 'morcego', 'coruja', 'morcegos'],
  },
  {
    id: 'raman',
    image: '/worlds/raman.webp',
    focusX: 50,
    focusY: 50,
    layers: [{ src: '/worlds/raman-laser.svg' }],
    floor: '/worlds/raman-chao.webp',
  },
  {
    id: 'dinossauros',
    image: '/worlds/dinossauros.webp',
    focusX: 70,
    fog: true,
    visitors: ['braquiossauro', 'pterossauro'],
  },
  {
    id: 'selva',
    image: '/worlds/selva.webp',
    focusX: 86,
    fog: true,
    visitors: ['arara'],
  },
  {
    id: 'aurora',
    image: '/worlds/aurora.webp',
    focusX: 80,
    fog: true,
    visitors: ['meteoro'],
  },
  {
    id: 'piratas',
    image: '/worlds/piratas.webp',
    focusX: 76,
    fog: true,
    visitors: ['gaivota'],
  },
  {
    id: 'lua',
    image: '/worlds/lua.webp',
    focusX: 76,
    visitors: ['meteoro'],
  },
  { id: 'estadio', image: '/worlds/estadio.webp', focusX: 78, fog: true },
  {
    id: 'naufragio',
    image: '/worlds/naufragio.webp',
    focusX: 76,
    visitors: ['tubarao', 'baleia'],
  },
  {
    id: 'submarino',
    image: '/worlds/submarino.webp',
    focusX: 80,
    visitors: ['lula'],
  },
  {
    id: 'lisboa',
    image: '/worlds/lisboa.webp',
    focusX: 78,
    fog: true,
    visitors: ['gaivota'],
  },
];

/** World ids each exercise has already shown, oldest first. */
export type SeenWorlds = Readonly<Record<string, readonly string[]>>;

/**
 * Deals one world to each exercise. No two exercises share one while there are
 * enough to go round, and an exercise does not see a world again until it has
 * been through all of them.
 */
export function dealWorlds(
  exerciseIds: readonly string[],
  seen: SeenWorlds,
  random: () => number = Math.random
): Record<string, World> {
  const dealt: Record<string, World> = {};
  const used = new Set<string>();
  const unseenBy = (id: string) =>
    worlds.filter((world) => !(seen[id] ?? []).includes(world.id));

  // The exercise with the fewest worlds left to see chooses first; otherwise
  // the others could take its last fresh one and force a repeat.
  const order = [...exerciseIds].sort(
    (a, b) => unseenBy(a).length - unseenBy(b).length
  );

  for (const id of order) {
    const free = worlds.filter((world) => !used.has(world.id));
    const pool = free.length > 0 ? free : worlds;
    const last = seen[id]?.at(-1);
    const fresh = pool.filter((world) => !(seen[id] ?? []).includes(world.id));
    const notLast = pool.filter((world) => world.id !== last);
    const candidates =
      fresh.length > 0 ? fresh : notLast.length > 0 ? notLast : pool;
    const world = candidates[Math.floor(random() * candidates.length)];
    dealt[id] = world;
    used.add(world.id);
  }

  return dealt;
}

/** Records a world as shown, starting a new round once all have been. */
export function markWorldSeen(
  seen: SeenWorlds,
  exerciseId: string,
  worldId: string
): SeenWorlds {
  const before = seen[exerciseId] ?? [];
  if (before.at(-1) === worldId) return seen;

  const startsNewRound = worlds.every((world) => before.includes(world.id));
  return {
    ...seen,
    [exerciseId]: startsNewRound
      ? [worldId]
      : [...before.filter((id) => id !== worldId), worldId],
  };
}
