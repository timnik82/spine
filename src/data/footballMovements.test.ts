import { describe, expect, it } from 'vitest';
import { footballMovements } from './footballMovements';
import { programme } from './programme';

const movements = Object.entries(footballMovements).map(
  ([id, movement]) => [id, movement!] as const
);

describe('football movements', () => {
  it.each(movements)('%s belongs to an exercise of the programme', (id) => {
    expect(programme.some((exercise) => exercise.id === id)).toBe(true);
  });

  // The app takes its clock from whichever animation comes first, so one with
  // another duration would throw off both the counter and the movement.
  it.each(movements)('%s runs every animation on its loop', (_, movement) => {
    const style = /<style>([\s\S]*?)<\/style>/.exec(movement.markup)?.[1] ?? '';
    const durations = [...style.matchAll(/animation(?:-duration)?:([^;}]*)/g)]
      .flatMap(([, value]) => [...value.matchAll(/(?<![\w.-])(\d*\.?\d+)(m?s)\b/g)])
      .map(([, amount, unit]) => Number(amount) * (unit === 's' ? 1_000 : 1));

    expect(durations.length).toBeGreaterThan(0);
    expect(new Set(durations)).toEqual(new Set([movement.loopMs]));
  });

  // The markup is injected into the page, where a plain class or keyframe name
  // could restyle something else.
  it.each(movements)('%s keeps its names to itself', (_, { markup }) => {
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
