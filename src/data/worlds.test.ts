import { describe, expect, it } from 'vitest';
import {
  dealWorlds,
  markWorldSeen,
  worlds,
  type SeenWorlds,
} from './worlds';

// Only the file names matter; nothing here is loaded.
const shippedFiles = new Set(
  Object.keys(import.meta.glob('../../public/worlds/*')).map((path) =>
    path.replace('../../public', '')
  )
);

const allIds = worlds.map((world) => world.id);

/** Deterministic stand-in for Math.random. */
function seededRandom(seed: number) {
  let value = seed;
  return () => {
    value = (value * 16_807) % 2_147_483_647;
    return value / 2_147_483_647;
  };
}

describe('worlds', () => {
  it('ships every picture it refers to', () => {
    const files = worlds.flatMap((world) => [
      world.image,
      ...(world.layers ?? []).map((layer) => layer.src),
      ...(world.floor ? [world.floor] : []),
    ]);
    expect(files.filter((file) => !shippedFiles.has(file))).toEqual([]);
  });

  it('shows one exercise every world before repeating any', () => {
    const random = seededRandom(7);
    let seen: SeenWorlds = {};
    const shown: string[] = [];

    for (let session = 0; session < worlds.length * 3; session += 1) {
      const world = dealWorlds(['a'], seen, random).a;
      shown.push(world.id);
      seen = markWorldSeen(seen, 'a', world.id);
    }

    for (let round = 0; round < 3; round += 1) {
      const start = round * worlds.length;
      expect(new Set(shown.slice(start, start + worlds.length)).size).toBe(
        worlds.length
      );
    }
    shown.forEach((id, index) => expect(id).not.toBe(shown[index - 1]));
  });

  it('gives the exercises of one session different worlds', () => {
    const exercises = allIds.slice(0, 10).map((_, index) => `exercise-${index}`);
    const random = seededRandom(3);
    let seen: SeenWorlds = {};

    for (let session = 0; session < 30; session += 1) {
      const dealt = dealWorlds(exercises, seen, random);
      const ids = exercises.map((exercise) => dealt[exercise].id);
      expect(new Set(ids).size).toBe(exercises.length);
      exercises.forEach((exercise) => {
        seen = markWorldSeen(seen, exercise, dealt[exercise].id);
      });
    }
  });

  it('still deals a world to everyone when there are more exercises than worlds', () => {
    const exercises = Array.from(
      { length: worlds.length + 2 },
      (_, index) => `exercise-${index}`
    );
    const dealt = dealWorlds(exercises, {}, seededRandom(5));
    exercises.forEach((exercise) => expect(worlds).toContain(dealt[exercise]));
  });

  it('ignores remembered worlds that no longer exist', () => {
    const seen = { a: ['retired-world', ...allIds.slice(1)] };
    expect(dealWorlds(['a'], seen).a.id).toBe(allIds[0]);
    // The last one completes the round even with the stale id in the list.
    const complete = markWorldSeen(seen, 'a', allIds[0]);
    expect(markWorldSeen(complete, 'a', allIds[3])).toEqual({ a: [allIds[3]] });
  });
});
