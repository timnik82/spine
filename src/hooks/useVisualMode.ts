import { useCallback, useState } from 'react';

export type VisualMode = 'classico' | 'futebol';

export const DEFAULT_VISUAL_MODE: VisualMode = 'futebol';

export const VISUAL_MODE_STORAGE_KEY = 'spine-visual-mode-v1';

function loadVisualMode(): VisualMode {
  try {
    // Football is the default; only an explicit choice brings back classic.
    return window.localStorage.getItem(VISUAL_MODE_STORAGE_KEY) === 'classico'
      ? 'classico'
      : DEFAULT_VISUAL_MODE;
  } catch {
    // An unavailable store must never block a session.
    return DEFAULT_VISUAL_MODE;
  }
}

export function useVisualMode() {
  const [visualMode, setMode] = useState<VisualMode>(loadVisualMode);

  const setVisualMode = useCallback((mode: VisualMode) => {
    setMode(mode);
    try {
      window.localStorage.setItem(VISUAL_MODE_STORAGE_KEY, mode);
    } catch {
      // The choice still holds for this session.
    }
  }, []);

  return { visualMode, setVisualMode };
}
