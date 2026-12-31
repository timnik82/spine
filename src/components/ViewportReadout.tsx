import { useEffect, useRef, useState } from 'react';

function readViewport(probe: HTMLElement | null) {
  const insets = probe ? getComputedStyle(probe) : null;
  const matches = (mode: string) =>
    typeof window.matchMedia === 'function' &&
    window.matchMedia(`(display-mode: ${mode})`).matches;
  const standalone = (navigator as Navigator & { standalone?: boolean })
    .standalone;
  const visual = window.visualViewport;
  return [
    `ecrã ${window.screen.width}x${window.screen.height}`,
    `janela ${window.innerWidth}x${window.innerHeight}`,
    `visual ${visual ? `${Math.round(visual.height)} +${Math.round(visual.offsetTop)}` : '?'}`,
    `html ${document.documentElement.clientHeight}`,
    `margens ${insets?.paddingTop || '?'} / ${insets?.paddingBottom || '?'}`,
    `modo ${standalone === true || matches('standalone') ? 'standalone' : matches('fullscreen') ? 'fullscreen' : 'browser'}`,
    `ios ${standalone === undefined ? '?' : standalone ? 'sim' : 'não'}`,
  ].join(' · ');
}

/**
 * The numbers that tell whether the page reaches the edges of the screen.
 * An installed iOS app can start with a viewport one status bar short, and
 * nothing but the device itself shows that, so the adult can read it here.
 */
export function ViewportReadout() {
  const probe = useRef<HTMLSpanElement>(null);
  const [text, setText] = useState('');

  useEffect(() => {
    const update = () => setText(readViewport(probe.current));
    update();
    // iOS grows the viewport up to a second after launch or rotation.
    const later = setTimeout(update, 1_500);
    // The visual viewport has events of its own, and not every browser has it.
    const visual = window.visualViewport;
    window.addEventListener('resize', update);
    visual?.addEventListener('resize', update);
    visual?.addEventListener('scroll', update);
    return () => {
      clearTimeout(later);
      window.removeEventListener('resize', update);
      visual?.removeEventListener('resize', update);
      visual?.removeEventListener('scroll', update);
    };
  }, []);

  return (
    <p
      className="mt-4 text-xs break-words tabular-nums"
      style={{ color: 'var(--ex-fg-muted)' }}
      data-testid="viewport-readout"
    >
      <span
        ref={probe}
        aria-hidden="true"
        className="hidden"
        style={{
          paddingTop: 'env(safe-area-inset-top, 0px)',
          paddingBottom: 'env(safe-area-inset-bottom, 0px)',
        }}
      />
      {text}
    </p>
  );
}
