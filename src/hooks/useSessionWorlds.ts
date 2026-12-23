import { useCallback, useState } from 'react';
import { footballExerciseIds } from '@/data/footballMovements';
import { dealWorlds, markWorldSeen, type SeenWorlds } from '@/data/worlds';

export const SEEN_WORLDS_STORAGE_KEY = 'spine-seen-worlds-v1';

function loadSeenWorlds(): SeenWorlds {
  try {
    const stored: unknown = JSON.parse(
      window.localStorage.getItem(SEEN_WORLDS_STORAGE_KEY) ?? '{}'
    );
    if (!stored || typeof stored !== 'object' || Array.isArray(stored)) {
      return {};
    }
    return Object.fromEntries(
      Object.entries(stored).filter(
        (entry): entry is [string, string[]] =>
          Array.isArray(entry[1]) &&
          entry[1].every((id) => typeof id === 'string')
      )
    );
  } catch {
    // Missing or malformed history only costs a possible repeat.
    return {};
  }
}

/**
 * The world behind each football exercise, fixed for the whole session so that
 * leaving an exercise and coming back does not change the scenery.
 */
export function useSessionWorlds() {
  const [sessionWorlds, setSessionWorlds] = useState(() =>
    dealWorlds(footballExerciseIds, loadSeenWorlds())
  );

  /** Called when a world is actually on screen, not when it is dealt. */
  const markSeen = useCallback((exerciseId: string, worldId: string) => {
    try {
      window.localStorage.setItem(
        SEEN_WORLDS_STORAGE_KEY,
        JSON.stringify(markWorldSeen(loadSeenWorlds(), exerciseId, worldId))
      );
    } catch {
      // Without storage the worlds are still random, just not remembered.
    }
  }, []);

  const dealAgain = useCallback(() => {
    setSessionWorlds(dealWorlds(footballExerciseIds, loadSeenWorlds()));
  }, []);

  return { sessionWorlds, markSeen, dealAgain };
}
