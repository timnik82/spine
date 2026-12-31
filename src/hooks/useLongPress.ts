import { useCallback, useEffect, useRef } from 'react';

/** How far a finger may wander before the press stops counting as a hold. */
export const LONG_PRESS_DRIFT_PX = 12;

/**
 * Calls `onLongPress` once a press has been held for `holdMs`.
 *
 * The press only starts a timer, and anything that looks like the end of the
 * gesture drops it. iOS Safari may never deliver the release to the element
 * that was pressed, so release is listened for on `window`; a new press always
 * starts from a clean timer, so a lost event can never leave this stuck.
 */
export function useLongPress(onLongPress: () => void, holdMs: number) {
  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const origin = useRef({ x: 0, y: 0 });
  const callback = useRef(onLongPress);
  useEffect(() => {
    callback.current = onLongPress;
  });

  const cancel = useCallback(() => {
    if (timer.current !== null) {
      clearTimeout(timer.current);
      timer.current = null;
    }
  }, []);

  useEffect(() => {
    // A scroll or the system taking over ends the hold as surely as lifting
    // the finger does, and those may arrive without any pointer event at all.
    const events = ['pointerup', 'pointercancel', 'blur', 'pagehide'] as const;
    events.forEach((name) => window.addEventListener(name, cancel));
    // A hold stays where it started. A finger sliding across the screen is
    // not one, whichever finger it is.
    const cancelOnDrift = (event: PointerEvent) => {
      if (timer.current === null) return;
      const drift = Math.hypot(
        event.clientX - origin.current.x,
        event.clientY - origin.current.y
      );
      if (drift > LONG_PRESS_DRIFT_PX) cancel();
    };
    window.addEventListener('pointermove', cancelOnDrift);
    window.addEventListener('scroll', cancel, true);
    document.addEventListener('visibilitychange', cancel);
    return () => {
      cancel();
      events.forEach((name) => window.removeEventListener(name, cancel));
      window.removeEventListener('pointermove', cancelOnDrift);
      window.removeEventListener('scroll', cancel, true);
      document.removeEventListener('visibilitychange', cancel);
    };
  }, [cancel]);

  const onPointerDown = useCallback(
    (event: { clientX: number; clientY: number }) => {
      cancel();
      origin.current = { x: event.clientX, y: event.clientY };
      timer.current = setTimeout(() => {
        timer.current = null;
        callback.current();
      }, holdMs);
    },
    [cancel, holdMs]
  );

  return { onPointerDown };
}
