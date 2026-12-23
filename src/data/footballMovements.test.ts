import { describe, expect, it } from 'vitest';
import {
  footballExerciseIds,
  footballHolds,
  footballMovements,
} from './footballMovements';
import { programme } from './programme';

const movements = Object.entries(footballMovements).map(
  ([id, movement]) => [id, movement!] as const
);

const holds = Object.entries(footballHolds).map(
  ([id, hold]) => [id, hold!] as const
);
const drawings = [...movements, ...holds].map(
  ([id, { markup }]) => [id, markup] as const
);

function loopDurations(markup: string) {
  const style = /<style>([\s\S]*?)<\/style>/.exec(markup)?.[1] ?? '';
  return [...style.matchAll(/animation(?:-duration)?:([^;}]*)/g)]
    .flatMap(([, value]) => [...value.matchAll(/(?<![\w.-])(\d*\.?\d+)(m?s)\b/g)])
    .map(([, amount, unit]) => Number(amount) * (unit === 's' ? 1_000 : 1));
}

describe('football movements', () => {
  it('lists the drawn exercises in programme order', () => {
    const order = programme.map(({ id }) => id);
    expect(footballExerciseIds).toHaveLength(movements.length + holds.length);
    expect(footballExerciseIds).toEqual(
      order.filter((id) => footballExerciseIds.includes(id))
    );
  });

  it.each(holds)('%s is a timed exercise on a single loop', (id, { markup }) => {
    expect(programme.find((exercise) => exercise.id === id)?.mode).toBe('timer');
    expect(new Set(loopDurations(markup)).size).toBe(1);
  });

  it.each(holds.filter(([, { synced }]) => synced))(
    '%s takes exactly as long as its hold',
    (id, { markup }) => {
      const exercise = programme.find((candidate) => candidate.id === id);
      const seconds = exercise?.mode === 'timer' ? exercise.durationSec : 0;
      expect(loopDurations(markup)[0]).toBe(seconds * 1_000);
    }
  );

  it.each(movements)('%s belongs to an exercise of the programme', (id) => {
    expect(programme.some((exercise) => exercise.id === id)).toBe(true);
  });

  // The app takes its clock from whichever animation comes first, so one with
  // another duration would throw off both the counter and the movement.
  it.each(movements)('%s runs every animation on its loop', (_, movement) => {
    const durations = loopDurations(movement.markup);

    expect(durations.length).toBeGreaterThan(0);
    expect(new Set(durations)).toEqual(new Set([movement.loopMs]));
  });

  // The markup is injected into the page, where a plain class or keyframe name
  // could restyle something else.
  it.each(drawings)('%s keeps its names to itself', (_, markup) => {
    const classes = [...markup.matchAll(/class="([^"]*)"/g)].flatMap(([, names]) =>
      names.split(/\s+/)
    );
    const keyframes = [...markup.matchAll(/@keyframes\s+([\w-]+)/g)].map(
      ([, name]) => name
    );

    expect(keyframes.length).toBeGreaterThan(0);
    expect(keyframes.filter((name) => !name.startsWith('fb-'))).toEqual([]);
    expect(
      classes.filter((name) => !/^(fb-|kit-number$|[a-z]$)/.test(name))
    ).toEqual([]);
  });

  it.each(movements)('%s has a cue for every moment', (_, { cueAt }) => {
    for (let step = 0; step < 200; step += 1) {
      const { cue, details } = cueAt(step / 200);
      expect(cue).toBeTruthy();
      expect(details.length).toBeGreaterThan(0);
    }
  });
});
