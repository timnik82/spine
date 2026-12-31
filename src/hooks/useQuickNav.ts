import { useCallback, useState } from 'react';

export const QUICK_NAV_STORAGE_KEY = 'spine-quick-nav-v1';

function loadQuickNav(): boolean {
  try {
    return window.localStorage.getItem(QUICK_NAV_STORAGE_KEY) === 'on';
  } catch {
    // An unavailable store must never block a session.
    return false;
  }
}

/**
 * The bar that jumps between exercises is a debugging aid, so it stays hidden
 * unless Definições turns it on: a child must not be able to skip the session.
 */
export function useQuickNav() {
  const [quickNav, setEnabled] = useState<boolean>(loadQuickNav);

  const setQuickNav = useCallback((enabled: boolean) => {
    setEnabled(enabled);
    try {
      window.localStorage.setItem(QUICK_NAV_STORAGE_KEY, enabled ? 'on' : 'off');
    } catch {
      // The choice still holds for this session.
    }
  }, []);

  return { quickNav, setQuickNav };
}
