import { act, renderHook } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';
import { useMultiTap } from '@/hooks/useMultiTap';

function setup(taps = 2, gapMs = 500) {
  let time = 1_000;
  const now = () => time;
  const onMultiTap = vi.fn();
  const hook = renderHook(
    ({ callback }) => useMultiTap(callback, taps, gapMs, now),
    { initialProps: { callback: onMultiTap } }
  );
  const tapAfter = (ms: number, isPrimary = true) => {
    time += ms;
    act(() => hook.result.current.onPointerDown({ isPrimary }));
  };
  return { hook, onMultiTap, tapAfter };
}

describe('useMultiTap', () => {
  it('fires once for two quick presses, without any release', () => {
    const { onMultiTap, tapAfter } = setup();
    tapAfter(0);
    expect(onMultiTap).not.toHaveBeenCalled();
    tapAfter(100);
    expect(onMultiTap).toHaveBeenCalledTimes(1);
  });

  it('starts again when the second press comes too late', () => {
    const { onMultiTap, tapAfter } = setup();
    tapAfter(0);
    tapAfter(501);
    expect(onMultiTap).not.toHaveBeenCalled();
    // The late press counts as the first of a new pair.
    tapAfter(200);
    expect(onMultiTap).toHaveBeenCalledTimes(1);
  });

  it('does not let a third press ride on a pair that already fired', () => {
    const { onMultiTap, tapAfter } = setup();
    tapAfter(0);
    tapAfter(100);
    tapAfter(100);
    expect(onMultiTap).toHaveBeenCalledTimes(1);
    tapAfter(100);
    expect(onMultiTap).toHaveBeenCalledTimes(2);
  });

  it('counts as many presses as it was asked for', () => {
    const { onMultiTap, tapAfter } = setup(3);
    tapAfter(0);
    tapAfter(100);
    expect(onMultiTap).not.toHaveBeenCalled();
    tapAfter(100);
    expect(onMultiTap).toHaveBeenCalledTimes(1);
  });

  it('does not take a second finger for a second tap', () => {
    const { onMultiTap, tapAfter } = setup();
    tapAfter(0);
    tapAfter(20, false);
    expect(onMultiTap).not.toHaveBeenCalled();
    // It did not disturb the count either.
    tapAfter(100);
    expect(onMultiTap).toHaveBeenCalledTimes(1);
  });

  it('calls the latest callback', () => {
    const { hook, onMultiTap, tapAfter } = setup();
    const later = vi.fn();
    hook.rerender({ callback: later });
    tapAfter(0);
    tapAfter(100);
    expect(onMultiTap).not.toHaveBeenCalled();
    expect(later).toHaveBeenCalledTimes(1);
  });
});
