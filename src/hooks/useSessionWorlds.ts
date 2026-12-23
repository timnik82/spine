import { useCallback, useState } from 'react';
import { footballExerciseIds } from '@/data/footballMovements';
import {
  dealWorlds,
  markWorldSeen,
  worlds,
  type SeenWorlds,
} from '@/data/worlds';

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
 * `?mundo=naufragio,piratas` puts those worlds behind the first football
 * exercises, so that a particular one can be looked at without waiting for it.
 */
function dealSession() {
  const dealt = dealWorlds(footballExerciseIds, loadSeenWorlds());
  const asked = new URLSearchParams(window.location.search).get('mundo');
  asked?.split(',').forEach((id, index) => {
    const world = worlds.find((candidate) => candidate.id === id);
    const exerciseId = footballExerciseIds[index];
    if (world && exerciseId) dealt[exerciseId] = world;
  });
  return dealt;
}

/**
 * The world behind each football exercise, fixed for the whole session so that
 * leaving an exercise and coming back does not change the scenery.
 */
export function useSessionWorlds() {
  const [sessionWorlds, setSessionWorlds] = useState(dealSession);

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
    setSessionWorlds(dealSession());
  }, []);

  return { sessionWorlds, markSeen, dealAgain };
}
