import { useCallback, useState } from 'react';

export const WORLD_SOUNDS_STORAGE_KEY = 'spine-world-sounds-v1';

function loadEnabled(): boolean {
  try {
    return window.localStorage.getItem(WORLD_SOUNDS_STORAGE_KEY) !== 'off';
  } catch {
    // An unavailable store must never block a session.
    return true;
  }
}

/** Whether the animals in the football worlds can be heard. */
export function useWorldSounds() {
  const [soundsOn, setSoundsOn] = useState(loadEnabled);

  const toggleSounds = useCallback(() => {
    setSoundsOn((current) => {
      const next = !current;
      try {
        window.localStorage.setItem(
          WORLD_SOUNDS_STORAGE_KEY,
          next ? 'on' : 'off'
        );
      } catch {
        // The choice still holds for this session.
      }
      return next;
    });
  }, []);

  return { soundsOn, toggleSounds };
}
