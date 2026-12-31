import { useCallback, useState } from 'react';
import { FootballLayout } from '@/components/FootballLayout';
import type { FootballMovement, MovementCue } from '@/data/footballMovements';
import type { World } from '@/data/worlds';

interface FootballScreenProps {
  exerciseId: string;
  exerciseName: string;
  summary: string;
  movement: FootballMovement;
  world: World;
  /** Whether Definições lets the world play its music. */
  musicOn: boolean;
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

interface Progress extends MovementCue {
  reps: number;
}

/** A repetition exercise: the player's own movement is what counts. */
export function FootballScreen({
  exerciseId,
  exerciseName,
  summary,
  movement,
  world,
  musicOn,
  totalReps,
  active,
  paused,
  onWorldShown,
  onHome,
  onInstructions,
  onStart,
  onFinish,
}: FootballScreenProps) {
  const [userPaused, setUserPaused] = useState(false);
  const [progress, setProgress] = useState<Progress>(() => ({
    reps: 0,
    ...movement.cueAt(0),
  }));
  const done = active && progress.reps >= totalReps;
  const running = !paused && !done && !(active && userPaused);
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

  return (
    <FootballLayout
      exerciseId={exerciseId}
      exerciseName={exerciseName}
      world={world}
      musicOn={musicOn}
      markup={movement.markup}
      running={running}
      started={active}
      runKey={`${exerciseId}:${active}`}
      onFrame={onFrame}
      count={
        active ? (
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
        )
      }
      cue={!active ? 'Vamos!' : done ? 'Golo!' : progress.cue}
      detail={
        !active
          ? summary
          : done
            ? 'Muito bem, terminaste!'
            : progress.details.join('\n')
      }
      status={done ? 'Muito bem, terminaste!' : ''}
      goals={{ total: totalReps, scored: progress.reps }}
      celebrating={done}
      buttons={
        <>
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
        </>
      }
      onWorldShown={onWorldShown}
      onHome={onHome}
    />
  );
}
