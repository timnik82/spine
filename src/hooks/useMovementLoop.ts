import { useEffect, useLayoutEffect, useRef, type RefObject } from 'react';

interface MovementLoopOptions {
  /** Holds the inline SVG whose CSS animations are the movement. */
  playerRef: RefObject<HTMLElement | null>;
  running: boolean;
  /** A new value sends the movement back to its first frame. */
  runKey: string;
  /** Receives the movement time in milliseconds, once per animation frame. */
  onFrame: (elapsedMs: number) => void;
}

/**
 * Plays, pauses and reads the player's animation. The animation itself is the
 * clock, so the counter can never drift away from what the child is copying.
 * Where the Web Animations API is missing (jsdom), a plain clock stands in.
 */
export function useMovementLoop({
  playerRef,
  running,
  runKey,
  onFrame,
}: MovementLoopOptions) {
  const onFrameRef = useRef(onFrame);
  useLayoutEffect(() => {
    onFrameRef.current = onFrame;
  });

  const clockRef = useRef({ elapsed: 0, startedAt: null as number | null });

  // Before paint, so a new run never shows a frame of the previous one.
  useLayoutEffect(() => {
    clockRef.current = {
      elapsed: 0,
      startedAt: clockRef.current.startedAt === null ? null : performance.now(),
    };
    for (const animation of movementAnimations(playerRef.current)) {
      animation.currentTime = 0;
    }
    onFrameRef.current(0);
  }, [playerRef, runKey]);

  useEffect(() => {
    if (!running) return;

    const animations = movementAnimations(playerRef.current);
    let frame = 0;

    const elapsed = () => {
      const time = animations[0]?.currentTime;
      if (typeof time === 'number') return time;
      const { elapsed: before, startedAt } = clockRef.current;
      return before + (startedAt === null ? 0 : performance.now() - startedAt);
    };

    // A locked or backgrounded iPad must not keep counting repetitions.
    const play = () => {
      if (document.hidden) return;
      clockRef.current.startedAt ??= performance.now();
      animations.forEach((animation) => animation.play());
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(tick);
    };
    const pause = () => {
      cancelAnimationFrame(frame);
      clockRef.current = { elapsed: elapsed(), startedAt: null };
      for (const animation of animations) {
        // pause() alone stays pending until the next rendered frame, which a
        // hidden page never gets; the play() on return would then cancel it
        // and count the time away. Assigning the time settles it right here.
        const time = animation.currentTime;
        animation.pause();
        if (time !== null) animation.currentTime = time;
      }
    };
    const tick = () => {
      frame = requestAnimationFrame(tick);
      onFrameRef.current(elapsed());
    };
    const onVisibilityChange = () => (document.hidden ? pause() : play());

    play();
    document.addEventListener('visibilitychange', onVisibilityChange);
    return () => {
      document.removeEventListener('visibilitychange', onVisibilityChange);
      pause();
    };
  }, [playerRef, running]);
}

function movementAnimations(player: HTMLElement | null): Animation[] {
  return player?.getAnimations?.({ subtree: true }) ?? [];
}
