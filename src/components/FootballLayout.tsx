import { Volume2, VolumeX } from 'lucide-react';
import { memo, useEffect, useRef, type ReactNode } from 'react';
import { HomeButton } from '@/components/HomeButton';
import { WorldBackdrop } from '@/components/WorldBackdrop';
import { WorldVisitors } from '@/components/WorldVisitors';
import { visitors, type VisitorId } from '@/data/visitors';
import type { World } from '@/data/worlds';
import { useMovementLoop } from '@/hooks/useMovementLoop';
import { useWorldSounds } from '@/hooks/useWorldSounds';
import {
  playWorldSound,
  setWorldMusic,
  stopWorldSound,
} from '@/lib/sounds';
import { cn } from '@/lib/utils';
import '@/football.css';

interface FootballLayoutProps {
  exerciseId: string;
  exerciseName: string;
  world: World;
  /** The player's SVG. */
  markup: string;
  /** Turns the player round, for the other leg or side. */
  mirrored?: boolean;
  /** Moves the player, the animals and the sounds; false freezes them. */
  running: boolean;
  /** Keeps just the player still while the world carries on. */
  playerWaits?: boolean;
  /** False on the introduction: nothing can be heard before "Começar". */
  started: boolean;
  /** Whether Definições lets this world play its music. */
  musicOn: boolean;
  /** A new value sends the movement back to its first frame. */
  runKey: string;
  onFrame?: (elapsedMs: number) => void;
  /** The big number in the corner. */
  count: ReactNode;
  cue: string;
  detail: string;
  /** Read out by screen readers when it changes. */
  status: string;
  /** How many balls there are to score, and how many went in. */
  goals: { total: number; scored: number };
  celebrating: boolean;
  buttons: ReactNode;
  onWorldShown: (exerciseId: string, worldId: string) => void;
  onHome: () => void;
}

const ignoreFrame = () => {};
const NO_VISITORS: readonly VisitorId[] = [];

/**
 * Full-screen exercise view for football mode, meant to be read from across
 * the room: the player fills the screen and the numbers sit in the corners.
 * It stays mounted from the introduction to the last second, so nothing
 * reloads the scenery on the way.
 */
export function FootballLayout({
  exerciseId,
  exerciseName,
  world,
  markup,
  mirrored = false,
  running,
  playerWaits = false,
  started,
  musicOn,
  runKey,
  onFrame = ignoreFrame,
  count,
  cue,
  detail,
  status,
  goals,
  celebrating,
  buttons,
  onWorldShown,
  onHome,
}: FootballLayoutProps) {
  const playerRef = useRef<HTMLDivElement>(null);
  const { soundsOn, toggleSounds } = useWorldSounds();
  const audible = started && running && soundsOn;
  // Definições can take the music away altogether. The speaker button only
  // pauses it with the rest of the world, so it goes on from where it was.
  const musicWorld = musicOn ? world.id : null;

  useEffect(() => {
    onWorldShown(exerciseId, world.id);
  }, [exerciseId, onWorldShown, world.id]);

  useMovementLoop({
    playerRef,
    running: running && !playerWaits,
    runKey,
    onFrame,
  });

  useEffect(() => {
    if (audible) return stopWorldSound;
  }, [audible]);

  // Wanted from the introduction on, so that the loop is already loaded when
  // "Começar" lets it be heard.
  useEffect(() => {
    setWorldMusic(musicWorld, audible);
  }, [musicWorld, audible]);
  useEffect(() => () => setWorldMusic(null, false), []);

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
        {started && <HomeButton onHome={onHome} color="var(--fb-ink)" />}
        {/* The navigation above already shows the name in this corner. */}
        <h1 className="sr-only">{exerciseName}</h1>
        <p className="sr-only" role="status">
          {status}
        </p>

        {count}

        <div className="fb-cue">
          <p className="fb-cue-word">{cue}</p>
          <p className="fb-cue-detail">{detail}</p>
        </div>

        <div className={cn('fb-stage', mirrored && 'fb-stage--mirrored')}>
          <Player ref={playerRef} markup={markup} />
        </div>

        <footer className="fb-footer">
          {started && (
            <div className="fb-balls" aria-hidden="true">
              {Array.from({ length: goals.total }, (_, index) => (
                <Ball key={index} scored={index < goals.scored} />
              ))}
            </div>
          )}
          <div className="fb-buttons">
            {started && (
              <button
                type="button"
                className="fb-button fb-button--icon"
                aria-pressed={soundsOn}
                aria-label="Som do mundo"
                onClick={toggleSounds}
              >
                {soundsOn ? (
                  <Volume2 aria-hidden="true" />
                ) : (
                  <VolumeX aria-hidden="true" />
                )}
              </button>
            )}
            {buttons}
          </div>
        </footer>
      </main>

      {celebrating && <Confetti />}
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
