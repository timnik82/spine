import { useCallback, useEffect, useRef } from 'react';

const clock = () => performance.now();

/**
 * Calls `onMultiTap` when `taps` presses land, each within `gapMs` of the one
 * before.
 *
 * Only `pointerdown` is counted. Nothing has to finish a tap, so a release
 * that iOS Safari never delivers cannot break the count, and a press that
 * comes too late simply starts it again.
 */
export function useMultiTap(
  onMultiTap: () => void,
  taps: number,
  gapMs: number,
  now: () => number = clock
) {
  const count = useRef(0);
  const last = useRef(Number.NEGATIVE_INFINITY);
  const callback = useRef(onMultiTap);
  useEffect(() => {
    callback.current = onMultiTap;
  });

  const onPointerDown = useCallback(
    (event: { isPrimary: boolean }) => {
      // A second finger landing beside the first is not a second tap.
      if (!event.isPrimary) return;
      const time = now();
      count.current = time - last.current <= gapMs ? count.current + 1 : 1;
      last.current = time;
      if (count.current >= taps) {
        count.current = 0;
        last.current = Number.NEGATIVE_INFINITY;
        callback.current();
      }
    },
    [taps, gapMs, now]
  );

  return { onPointerDown };
}
