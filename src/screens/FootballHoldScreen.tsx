import { RotateCcw } from 'lucide-react';
import { FootballLayout } from '@/components/FootballLayout';
import type { FootballHold } from '@/data/footballMovements';
import type { World } from '@/data/worlds';
import { cn } from '@/lib/utils';

export type HoldStage = 'intro' | 'prepare' | 'active' | 'rest';

interface FootballHoldScreenProps {
  exerciseId: string;
  exerciseName: string;
  summary: string;
  hold: FootballHold;
  world: World;
  /** Whether Definições lets the world play its music. */
  musicOn: boolean;
  stage: HoldStage;
  /** "Perna direita", or undefined when the exercise has no sides. */
  sideLabel?: string;
  /** The side to show: the one running, or the one coming up. */
  sideIndex: number;
  /** Left on whichever countdown is running; the full hold on the intro. */
  secondsRemaining: number;
  /** Length of one hold. */
  totalSeconds: number;
  /** Holds finished so far, out of all sets and sides. */
  holdsDone: number;
  totalHolds: number;
  isRunning: boolean;
  /** Something covers the screen. */
  covered: boolean;
  onWorldShown: (exerciseId: string, worldId: string) => void;
  onHome: () => void;
  onInstructions: () => void;
  onStart: () => void;
  onToggle: () => void;
  onRestart: () => void;
  onSkipRest: () => void;
}

/** "20s", or "2:00" from a minute upwards. */
function Clock({
  seconds,
  inMinutes,
}: {
  seconds: number;
  inMinutes: boolean;
}) {
  if (!inMinutes) {
    return (
      <>
        {seconds}
        <small>s</small>
      </>
    );
  }
  return `${Math.floor(seconds / 60)}:${String(seconds % 60).padStart(2, '0')}`;
}

/** A timed exercise: one screen for the countdown, the hold and the rest. */
export function FootballHoldScreen({
  exerciseId,
  exerciseName,
  summary,
  hold,
  world,
  musicOn,
  stage,
  sideLabel,
  sideIndex,
  secondsRemaining,
  totalSeconds,
  holdsDone,
  totalHolds,
  isRunning,
  covered,
  onWorldShown,
  onHome,
  onInstructions,
  onStart,
  onToggle,
  onRestart,
  onSkipRest,
}: FootballHoldScreenProps) {
  const reached = stage === 'active' && secondsRemaining <= 0;
  const userPaused = stage === 'active' && !isRunning && !reached;
  // The timer hands over fractions of a second.
  const seconds = Math.max(0, Math.ceil(secondsRemaining));
  const inMinutes =
    totalSeconds >= 60 && (stage === 'intro' || stage === 'active');
  const scored = holdsDone + (reached ? 1 : 0);
  const finished = scored >= totalHolds;

  const [cue, detail] = {
    intro: ['Vamos!', summary],
    prepare: ['Prepara', sideLabel ?? hold.detail],
    active: reached
      ? ['Golo!', finished ? 'Muito bem, terminaste!' : 'Muito bem!']
      : [sideLabel ?? hold.cue, hold.detail],
    rest: ['Descansa', 'Respira com calma'],
  }[stage];

  return (
    <FootballLayout
      exerciseId={exerciseId}
      exerciseName={exerciseName}
      world={world}
      musicOn={musicOn}
      markup={hold.markup}
      mirrored={sideIndex === 1}
      running={!covered && !userPaused}
      started={stage !== 'intro'}
      playerWaits={hold.synced && (stage === 'prepare' || stage === 'rest')}
      runKey={
        hold.synced ? `${exerciseId}:${stage}:${holdsDone}` : exerciseId
      }
      count={
        <p
          className={cn('fb-count', inMinutes && 'fb-count--minutes')}
          role={stage === 'intro' ? undefined : 'timer'}
          aria-label={
            stage === 'intro' ? undefined : `${seconds} segundos`
          }
          aria-hidden={stage === 'intro' || undefined}
        >
          <Clock
            seconds={seconds}
            inMinutes={inMinutes}
          />
        </p>
      }
      cue={cue}
      detail={detail}
      status={reached ? detail : stage === 'intro' ? '' : `${cue}. ${detail}`}
      goals={{ total: totalHolds, scored }}
      celebrating={reached && finished}
      buttons={
        <>
          {stage === 'active' && (
            <button
              type="button"
              className="fb-button fb-button--icon"
              aria-label="Reiniciar exercício"
              onClick={onRestart}
            >
              <RotateCcw aria-hidden="true" />
            </button>
          )}
          {(stage === 'intro' || stage === 'active') && (
            <button
              type="button"
              className="fb-button"
              onClick={onInstructions}
            >
              Instruções
            </button>
          )}
          {stage === 'intro' && (
            <button
              type="button"
              className="fb-button fb-button--primary"
              onClick={onStart}
            >
              Começar
            </button>
          )}
          {stage === 'active' && (
            <button
              type="button"
              className="fb-button fb-button--primary"
              aria-disabled={reached}
              onClick={() => {
                if (!reached) onToggle();
              }}
            >
              {userPaused ? 'Continuar' : 'Pausar'}
            </button>
          )}
          {stage === 'rest' && (
            <button
              type="button"
              className="fb-button fb-button--primary"
              onClick={onSkipRest}
            >
              Saltar descanso
            </button>
          )}
        </>
      }
      onWorldShown={onWorldShown}
      onHome={onHome}
    />
  );
}
