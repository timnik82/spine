import { describe, expect, it } from 'vitest';
import { stripTransform, SWIM_STRIPS, swimKeyframes } from './swimming';

const numbers = (transform: string) =>
  [...transform.matchAll(/-?\d+(?:\.\d+)?/g)].map(([value]) => Number(value));

describe('swimming', () => {
  it('keeps the strips of a shark edge to edge through the whole beat', () => {
    for (let time = 0; time < 1; time += 0.05) {
      for (let strip = 0; strip < SWIM_STRIPS - 1; strip += 1) {
        const [shift, width] = numbers(stripTransform('shark', strip, time, 3));
        const [nextShift] = numbers(stripTransform('shark', strip + 1, time, 3));
        // In widths of a strip: where this one ends and the next one begins.
        expect(shift / 100 + width).toBeCloseTo(1 + nextShift / 100, 2);
        expect(width).toBeGreaterThan(0.3);
      }
    }
  });

  it('comes back to where it started, so the loop does not jump', () => {
    for (const style of ['shark', 'whale'] as const) {
      expect(stripTransform(style, 0, 1, 3)).toBe(stripTransform(style, 0, 0, 3));
      expect(swimKeyframes(style, 3)).not.toContain('NaN');
    }
  });
});
