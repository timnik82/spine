import { useCallback, useState } from 'react';

export const WORLD_MUSIC_STORAGE_KEY = 'spine-world-music-v1';

function loadEnabled(): boolean {
  try {
    return window.localStorage.getItem(WORLD_MUSIC_STORAGE_KEY) !== 'off';
  } catch {
    // An unavailable store must never block a session.
    return true;
  }
}

/** Whether the football worlds play their music. */
export function useWorldMusic() {
  const [musicOn, setOn] = useState(loadEnabled);

  const setMusicOn = useCallback((on: boolean) => {
    setOn(on);
    try {
      window.localStorage.setItem(WORLD_MUSIC_STORAGE_KEY, on ? 'on' : 'off');
    } catch {
      // The choice still holds for this session.
    }
  }, []);

  return { musicOn, setMusicOn };
}
