import { Volume2, VolumeX } from 'lucide-react';
import { memo, useCallback, useEffect, useRef, useState } from 'react';
import { HomeButton } from '@/components/HomeButton';
import { WorldBackdrop } from '@/components/WorldBackdrop';
import { WorldVisitors } from '@/components/WorldVisitors';
import { visitors, type VisitorId } from '@/data/visitors';
import type { FootballMovement, MovementCue } from '@/data/footballMovements';
import type { World } from '@/data/worlds';
import { useMovementLoop } from '@/hooks/useMovementLoop';
import { useWorldSounds } from '@/hooks/useWorldSounds';
import { playWorldSound, stopWorldSound } from '@/lib/sounds';
import { cn } from '@/lib/utils';
import '@/football.css';

interface FootballScreenProps {
  exerciseId: string;
  exerciseName: string;
  summary: string;
  movement: FootballMovement;
  world: World;
  totalReps: number;
  /** False on the introduction, where the player only demonstrates. */
  active: boolean;
  /** Holds the movement still while something covers the screen. */
  paused: boolean;
  onWorldShown: (exerciseId: string, worldId: string) => void;
  onHome: () => void;
  onInstructions: () => void;
  onStart: () => void;
  onFinish: () => void;
}

const NO_VISITORS: readonly VisitorId[] = [];

interface Progress extends MovementCue {
  reps: number;
}

/**
 * Full-screen exercise view for football mode, meant to be read from across
 * the room: the player fills the screen and the numbers sit in the corners.
 * One component covers the introduction and the exercise, so starting does not
 * reload the scenery.
 */
export function FootballScreen({
  exerciseId,
  exerciseName,
  summary,
  movement,
  world,
  totalReps,
  active,
  paused,
  onWorldShown,
  onHome,
  onInstructions,
  onStart,
  onFinish,
}: FootballScreenProps) {
  const playerRef = useRef<HTMLDivElement>(null);
  const [userPaused, setUserPaused] = useState(false);
  const [progress, setProgress] = useState<Progress>(() => ({
    reps: 0,
    ...movement.cueAt(0),
  }));
  const done = active && progress.reps >= totalReps;
  const running = !paused && !done && !(active && userPaused);
  const { soundsOn, toggleSounds } = useWorldSounds();
  // Nothing can be heard before the tap on "Começar" unlocks the audio.
  const audible = active && running && soundsOn;

  useEffect(() => {
    onWorldShown(exerciseId, world.id);
  }, [exerciseId, onWorldShown, world.id]);

  const onFrame = useCallback(
    (elapsedMs: number) => {
      const loops = elapsedMs / movement.loopMs;
      // The demonstration on the introduction is not part of the exercise.
      const reps = active
        ? Math.min(totalReps, Math.floor(loops + 1 - movement.repDoneAt))
        : 0;
      const { cue, details } = movement.cueAt(loops % 1);
      const next = { reps, cue, details };
      // This runs every frame; React only hears about it when the text changes.
      setProgress((current) =>
        current.reps === next.reps &&
        current.cue === next.cue &&
        current.details === next.details
          ? current
          : next
      );
    },
    [active, movement, totalReps]
  );

  useMovementLoop({
    playerRef,
    running,
    runKey: `${exerciseId}:${active}`,
    onFrame,
  });

  useEffect(() => {
    if (audible) return stopWorldSound;
  }, [audible]);

  const onVisitor = (id: VisitorId) => {
    const { sound } = visitors[id];
    if (audible && sound) void playWorldSound(sound);
  };

  return (
    <div className="fb-screen">
      <WorldBackdrop world={world} />
      <WorldVisitors
        ids={world.visitors ?? NO_VISITORS}
        running={running}
        onAppear={onVisitor}
      />

      <main className="fb-layout">
        {active && <HomeButton onHome={onHome} color="var(--fb-ink)" />}
        {/* The navigation above already shows the name in this corner. */}
        <h1 className="sr-only">{exerciseName}</h1>
        <p className="sr-only" role="status">
          {done ? 'Muito bem, terminaste!' : ''}
        </p>

        {active ? (
          <p
            className="fb-count"
            role="progressbar"
            aria-valuenow={progress.reps}
            aria-valuemin={0}
            aria-valuemax={totalReps}
            aria-label={`${progress.reps} de ${totalReps} repetições concluídas`}
          >
            {progress.reps}
            <small>/{totalReps}</small>
          </p>
        ) : (
          <p className="fb-count" aria-hidden="true">
            {totalReps}
            <small>×</small>
          </p>
        )}

        <div className="fb-cue">
          <p className="fb-cue-word">
            {!active ? 'Vamos!' : done ? 'Golo!' : progress.cue}
          </p>
          <p className="fb-cue-detail">
            {!active
              ? summary
              : done
                ? 'Muito bem, terminaste!'
                : progress.details.join('\n')}
          </p>
        </div>

        <div className="fb-stage">
          <Player ref={playerRef} markup={movement.markup} />
        </div>

        <footer className="fb-footer">
          {active && (
            <div className="fb-balls" aria-hidden="true">
              {Array.from({ length: totalReps }, (_, index) => (
                <Ball key={index} scored={index < progress.reps} />
              ))}
            </div>
          )}
          <div className="fb-buttons">
            {active && (
              <button
                type="button"
                className="fb-button fb-button--sound"
                aria-pressed={soundsOn}
                aria-label="Som dos animais"
                onClick={toggleSounds}
              >
                {soundsOn ? (
                  <Volume2 aria-hidden="true" />
                ) : (
                  <VolumeX aria-hidden="true" />
                )}
              </button>
            )}
            <button type="button" className="fb-button" onClick={onInstructions}>
              Instruções
            </button>
            {active && (
              // Stays in place when the exercise ends: removing it would slide
              // "Terminei" under a finger already on its way to "Pausar".
              <button
                type="button"
                className="fb-button"
                aria-disabled={done}
                onClick={() => {
                  if (!done) setUserPaused((value) => !value);
                }}
              >
                {userPaused ? 'Continuar' : 'Pausar'}
              </button>
            )}
            <button
              type="button"
              className="fb-button fb-button--primary"
              onClick={active ? onFinish : onStart}
            >
              {active ? 'Terminei' : 'Começar'}
            </button>
          </div>
        </footer>
      </main>

      {done && <Confetti />}
    </div>
  );
}

/**
 * Memoised because replacing the markup would restart its animations, and
 * those animations are the exercise's clock.
 */
const Player = memo(function Player({
  ref,
  markup,
}: {
  ref: React.Ref<HTMLDivElement>;
  markup: string;
}) {
  return (
    <div
      ref={ref}
      className="fb-player"
      aria-hidden="true"
      dangerouslySetInnerHTML={{ __html: markup }}
    />
  );
});

function Ball({ scored }: { scored: boolean }) {
  return (
    <svg viewBox="-34 -34 68 68" className={cn(scored && 'fb-ball--scored')}>
      <circle r="30" fill="#fff" stroke="#17121c" strokeWidth="5" />
      <path d="M0,-13L12,-4 8,11 -8,11 -12,-4Z" fill="#17121c" />
      <path
        d="M0,-13V-29M12,-4L28,-9M8,11L17,25M-8,11L-17,25M-12,-4L-28,-9"
        stroke="#17121c"
        strokeWidth="4"
      />
    </svg>
  );
}

const CONFETTI_COLOURS = ['#ffd23f', '#ffffff', '#d7263d', '#6f8fe0'];

function Confetti() {
  return (
    <div className="fb-confetti" aria-hidden="true">
      {Array.from({ length: 44 }, (_, index) => (
        <i
          key={index}
          style={{
            left: `${(index * 37) % 100}%`,
            background: CONFETTI_COLOURS[index % CONFETTI_COLOURS.length],
            animationDuration: `${2.6 + (index % 7) * 0.35}s`,
            animationDelay: `${(index % 11) * 0.18}s`,
          }}
        />
      ))}
    </div>
  );
}
