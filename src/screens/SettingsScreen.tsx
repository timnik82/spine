import { useEffect, useRef, useState } from 'react';
import { Check, Minus, Plus, RotateCcw } from 'lucide-react';
import { Button } from '@/components/ui/button';
import {
  DEFAULT_REST_SECONDS,
  MAX_REST_SECONDS,
  REST_SECONDS_STEP,
  restAdjustableExercises,
} from '@/hooks/useRestSettings';
import type { VisualMode } from '@/hooks/useVisualMode';
import { ViewportReadout } from '@/components/ViewportReadout';
import { useMultiTap } from '@/hooks/useMultiTap';

/**
 * How many times the Definições heading has to be tapped, one tap right after
 * the other, before the testing tools show, or go away again. A hold would hide them better from
 * a child, but iPadOS answers a held finger with text selection and takes the
 * gesture away.
 */
export const TESTING_UNLOCK_TAPS = 2;
export const TESTING_UNLOCK_GAP_MS = 500;

const visualModes: readonly {
  id: VisualMode;
  label: string;
  description: string;
}[] = [
  {
    id: 'futebol',
    label: 'Aventura',
    description:
      'O jogador em ecrã inteiro, num mundo diferente de cada vez.',
  },
  {
    id: 'classico',
    label: 'Clássico',
    description: 'As imagens de sempre e o cronómetro.',
  },
];

interface SettingsScreenProps {
  restSecondsFor: (exerciseId: string) => number;
  onChangeRestSeconds: (exerciseId: string, seconds: number) => void;
  onReset: () => void;
  visualMode: VisualMode;
  onChangeVisualMode: (mode: VisualMode) => void;
  musicOn: boolean;
  onChangeMusic: (on: boolean) => void;
  quickNav: boolean;
  onChangeQuickNav: (enabled: boolean) => void;
  onClose: () => void;
}

export function SettingsScreen({
  restSecondsFor,
  onChangeRestSeconds,
  onReset,
  visualMode,
  onChangeVisualMode,
  musicOn,
  onChangeMusic,
  quickNav,
  onChangeQuickNav,
  onClose,
}: SettingsScreenProps) {
  // The testing tools are for the adult. They stay out of sight until the
  // heading is tapped twice, and the same two taps put them away again, unless one of them is already on and has to be reachable
  // to turn off again.
  const [testingUnlocked, setTestingUnlocked] = useState(quickNav);
  const unlockTesting = useMultiTap(
    () => setTestingUnlocked((shown) => !shown),
    TESTING_UNLOCK_TAPS,
    TESTING_UNLOCK_GAP_MS
  );
  const headingRef = useRef<HTMLHeadingElement>(null);
  useEffect(() => {
    const heading = headingRef.current;
    if (!heading) return;
    // Cancelling the touch keeps iOS from answering two taps with a zoom, or
    // a resting finger with a selection. It has to be a native listener:
    // React's touch listeners are passive and cannot cancel anything.
    const keepFromSystem = (event: TouchEvent) => {
      if (event.cancelable) event.preventDefault();
    };
    heading.addEventListener('touchstart', keepFromSystem, { passive: false });
    return () => heading.removeEventListener('touchstart', keepFromSystem);
  }, []);

  return (
    <div
      // Nothing here is text to copy, and iOS would otherwise highlight the
      // nearest line whenever a finger rests on the screen.
      className="fixed inset-0 z-50 overflow-y-auto select-none [-webkit-touch-callout:none]"
      style={{ background: 'var(--ex-bg-intro)', color: 'var(--ex-fg)' }}
    >
      <main className="mx-auto flex min-h-full w-full max-w-3xl flex-col px-4 pb-6 pt-[calc(1.5rem+env(safe-area-inset-top,0px))] sm:px-8 sm:pb-10 sm:pt-[calc(2.5rem+env(safe-area-inset-top,0px))]">
        <header className="mb-6 flex items-center justify-between gap-4 sm:mb-8">
          <div>
            <p
              className="mb-1 text-xs font-bold uppercase tracking-[0.18em]"
              style={{ color: 'var(--ex-warm)' }}
            >
              O teu treino
            </p>
            <h1
              // Two quick taps show the testing tools, or hide them again.
              ref={headingRef}
              className="touch-none font-medium tracking-wide select-none [-webkit-touch-callout:none]"
              style={{
                fontFamily: 'var(--font-kids)',
                fontSize: 'var(--ex-heading-size)',
              }}
              onPointerDown={unlockTesting.onPointerDown}
              onContextMenu={(event) => event.preventDefault()}
            >
              Definições
            </h1>
          </div>
          <Button
            type="button"
            onClick={onClose}
            className="h-12 cursor-pointer rounded-2xl px-5 font-semibold"
            style={{
              backgroundColor: 'var(--ex-accent)',
              color: 'var(--ex-accent-fg)',
            }}
          >
            <Check className="h-5 w-5" aria-hidden="true" />
            Concluído
          </Button>
        </header>

        <fieldset
          className="mb-5 rounded-3xl border bg-white/80 p-4 shadow-sm backdrop-blur-sm sm:p-6"
          style={{ borderColor: 'var(--ex-border)' }}
        >
          <legend
            // Floated so the heading sits inside the card like the one below,
            // instead of straddling the fieldset's border.
            className="float-left mb-4 w-full text-xl font-bold sm:text-2xl"
            style={{ fontFamily: 'var(--font-kids)' }}
          >
            Aspeto
          </legend>
          <div className="clear-both grid gap-3 sm:grid-cols-2">
            {visualModes.map((mode) => (
              <label
                key={mode.id}
                className="flex cursor-pointer items-start gap-3 rounded-2xl border-2 p-4 has-focus-visible:outline-2 has-focus-visible:outline-offset-2"
                style={{
                  borderColor:
                    visualMode === mode.id
                      ? 'var(--ex-accent)'
                      : 'var(--ex-border)',
                }}
              >
                <input
                  type="radio"
                  name="visual-mode"
                  value={mode.id}
                  checked={visualMode === mode.id}
                  onChange={() => onChangeVisualMode(mode.id)}
                  className="mt-1 h-5 w-5 shrink-0"
                  style={{ accentColor: 'var(--ex-accent)' }}
                  aria-describedby={`visual-mode-${mode.id}`}
                  aria-label={mode.label}
                />
                <span>
                  <span className="block font-semibold">{mode.label}</span>
                  <span
                    id={`visual-mode-${mode.id}`}
                    className="block text-sm"
                    style={{ color: 'var(--ex-fg-muted)' }}
                  >
                    {mode.description}
                  </span>
                </span>
              </label>
            ))}
          </div>
        </fieldset>

        <section
          aria-labelledby="sound-settings-heading"
          className="mb-5 rounded-3xl border bg-white/80 p-4 shadow-sm backdrop-blur-sm sm:p-6"
          style={{ borderColor: 'var(--ex-border)' }}
        >
          <h2
            id="sound-settings-heading"
            className="mb-4 text-xl font-bold sm:text-2xl"
            style={{ fontFamily: 'var(--font-kids)' }}
          >
            Som
          </h2>
          <label className="flex cursor-pointer items-start gap-3 has-focus-visible:outline-2 has-focus-visible:outline-offset-2">
            <input
              type="checkbox"
              checked={musicOn}
              onChange={(event) => onChangeMusic(event.target.checked)}
              className="mt-1 h-5 w-5 shrink-0"
              style={{ accentColor: 'var(--ex-accent)' }}
              aria-describedby="music-description"
              aria-label="Música"
            />
            <span>
              <span className="block font-semibold">Música</span>
              <span
                id="music-description"
                className="block text-sm"
                style={{ color: 'var(--ex-fg-muted)' }}
              >
                Uma música diferente em cada mundo da Aventura.
              </span>
            </span>
          </label>
        </section>

        <section
          aria-labelledby="rest-settings-heading"
          className="rounded-3xl border bg-white/80 p-4 shadow-sm backdrop-blur-sm sm:p-6"
          style={{ borderColor: 'var(--ex-border)' }}
        >
          <div className="mb-5">
            <h2
              id="rest-settings-heading"
              className="text-xl font-bold sm:text-2xl"
              style={{ fontFamily: 'var(--font-kids)' }}
            >
              Tempo de descanso
            </h2>
            <p className="mt-1 text-sm sm:text-base" style={{ color: 'var(--ex-fg-muted)' }}>
              Ajusta a pausa entre séries de cada exercício.
            </p>
          </div>

          <div className="divide-y divide-[color:var(--ex-border)]">
            {restAdjustableExercises.map((exercise) => {
              const seconds = restSecondsFor(exercise.id);

              return (
                <div
                  key={exercise.id}
                  className="grid gap-3 py-4 first:pt-0 last:pb-0 sm:grid-cols-[minmax(0,1fr)_auto] sm:items-center sm:gap-6"
                  role="group"
                  aria-label={exercise.name}
                >
                  <div className="flex min-w-0 items-center">
                    <span className="font-semibold leading-snug">{exercise.name}</span>
                  </div>

                  <div className="flex items-center justify-end gap-2">
                    <Button
                      type="button"
                      variant="outline"
                      size="icon"
                      onClick={() =>
                        onChangeRestSeconds(
                          exercise.id,
                          seconds - REST_SECONDS_STEP
                        )
                      }
                      disabled={seconds <= 0}
                      aria-label={`Diminuir descanso de ${exercise.name}`}
                      className="h-11 w-11 cursor-pointer rounded-full"
                      style={{ borderColor: 'var(--ex-border)' }}
                    >
                      <Minus className="h-5 w-5" aria-hidden="true" />
                    </Button>

                    <output
                      className="flex h-12 min-w-28 items-center justify-center rounded-2xl px-3 text-center text-lg font-bold tabular-nums"
                      style={{
                        backgroundColor: 'var(--ex-rest-soft)',
                        color: 'var(--ex-rest-fg)',
                      }}
                      aria-live="polite"
                    >
                      {seconds === 0 ? 'Sem descanso' : `${seconds} s`}
                    </output>

                    <Button
                      type="button"
                      variant="outline"
                      size="icon"
                      onClick={() =>
                        onChangeRestSeconds(
                          exercise.id,
                          seconds + REST_SECONDS_STEP
                        )
                      }
                      disabled={seconds >= MAX_REST_SECONDS}
                      aria-label={`Aumentar descanso de ${exercise.name}`}
                      className="h-11 w-11 cursor-pointer rounded-full"
                      style={{ borderColor: 'var(--ex-border)' }}
                    >
                      <Plus className="h-5 w-5" aria-hidden="true" />
                    </Button>
                  </div>
                </div>
              );
            })}
          </div>
        </section>

        <footer className="mt-5 flex justify-center sm:justify-end">
          <Button
            type="button"
            onClick={onReset}
            variant="ghost"
            className="h-11 cursor-pointer rounded-xl px-4 font-semibold"
            style={{ color: 'var(--ex-fg-muted)' }}
          >
            <RotateCcw className="h-4 w-4" aria-hidden="true" />
            Repor {DEFAULT_REST_SECONDS} s
          </Button>
        </footer>

        {testingUnlocked && (
        <section
          aria-labelledby="testing-settings-heading"
          className="mt-5 rounded-3xl border bg-white/80 p-4 shadow-sm backdrop-blur-sm sm:p-6"
          style={{ borderColor: 'var(--ex-border)' }}
        >
          <h2
            id="testing-settings-heading"
            className="mb-4 text-xl font-bold sm:text-2xl"
            style={{ fontFamily: 'var(--font-kids)' }}
          >
            Para testar
          </h2>
          <label className="flex cursor-pointer items-start gap-3 has-focus-visible:outline-2 has-focus-visible:outline-offset-2">
            <input
              type="checkbox"
              checked={quickNav}
              onChange={(event) => onChangeQuickNav(event.target.checked)}
              className="mt-1 h-5 w-5 shrink-0"
              style={{ accentColor: 'var(--ex-accent)' }}
              aria-describedby="quick-nav-description"
              aria-label="Navegação rápida"
            />
            <span>
              <span className="block font-semibold">Navegação rápida</span>
              <span
                id="quick-nav-description"
                className="block text-sm"
                style={{ color: 'var(--ex-fg-muted)' }}
              >
                Mostra no topo os atalhos para saltar entre exercícios.
              </span>
            </span>
          </label>
          <ViewportReadout />
        </section>
        )}
      </main>
    </div>
  );
}
