import { act, renderHook } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { useMovementLoop } from './useMovementLoop';

/**
 * Behaves like a real animation where it matters here: pause() stays pending
 * until a frame is rendered, play() cancels a pending pause, and assigning
 * currentTime settles it. jsdom has no animations of its own.
 */
class FakeAnimation {
  private startTime: number | null = performance.now();
  private holdTime: number | null = null;

  get currentTime(): number {
    return this.holdTime ?? performance.now() - this.startTime!;
  }

  set currentTime(time: number) {
    if (this.pausePending || this.startTime === null) {
      this.pausePending = false;
      this.startTime = null;
      this.holdTime = time;
    } else {
      this.startTime = performance.now() - time;
    }
  }

  private pausePending = false;

  pause() {
    this.pausePending = this.startTime !== null;
  }

  play() {
    this.pausePending = false;
    if (this.startTime === null) {
      this.startTime = performance.now() - this.holdTime!;
      this.holdTime = null;
    }
  }
}

describe('useMovementLoop', () => {
  let hidden = false;

  beforeEach(() => {
    vi.useFakeTimers();
    hidden = false;
    vi.spyOn(document, 'hidden', 'get').mockImplementation(() => hidden);
  });

  afterEach(() => {
    vi.restoreAllMocks();
    vi.useRealTimers();
  });

  function setHidden(value: boolean) {
    hidden = value;
    act(() => {
      document.dispatchEvent(new Event('visibilitychange'));
    });
  }

  it('does not count the time the iPad was locked', () => {
    const animation = new FakeAnimation();
    const player = document.createElement('div');
    player.getAnimations = () => [animation as unknown as Animation];
    let elapsed = 0;

    renderHook(() =>
      useMovementLoop({
        playerRef: { current: player },
        running: true,
        runKey: 'run',
        onFrame: (time) => {
          elapsed = time;
        },
      })
    );

    act(() => vi.advanceTimersByTime(2_000));
    setHidden(true);
    act(() => vi.advanceTimersByTime(90_000));
    setHidden(false);
    act(() => vi.advanceTimersByTime(1_000));

    expect(elapsed).toBeGreaterThan(2_800);
    expect(elapsed).toBeLessThan(3_200);
  });
});
