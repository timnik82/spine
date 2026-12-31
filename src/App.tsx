import {
  legsPerSet,
  phaseLabels,
  programme,
  SIDE_SWAP_HINT,
  sideLabel,
  demonstrationForSide,
} from '@/data/programme';
import { useSessionReducer } from '@/hooks/useSessionReducer';
import { useTrackedSessionDispatch } from '@/hooks/useTrackedSessionDispatch';
import { useTimer } from '@/hooks/useTimer';
import { useCountdownCue } from '@/hooks/useCountdownCue';
import { useExerciseTimer } from '@/hooks/useExerciseTimer';
import { useElapsedTimer } from '@/hooks/useElapsedTimer';
import { ActiveScreen } from '@/screens/ActiveScreen';
import { RestScreen } from '@/screens/RestScreen';
import { PrepareScreen } from '@/screens/PrepareScreen';
import { FinalScreen } from '@/screens/FinalScreen';
import { InstructionsOverlay } from '@/components/InstructionsOverlay';
import { ExerciseOverview } from '@/components/ExerciseOverview';
import { ExerciseNav } from '@/components/ExerciseNav';
import { PerfBadge } from '@/components/PerfBadge';
import { SettingsButton } from '@/components/SettingsButton';
import { SettingsScreen } from '@/screens/SettingsScreen';
import {
  holdStopwatchKeepAlive,
  releaseStopwatchKeepAlive,
  unlockStopwatchSounds,
} from '@/lib/sounds';
import { renderProbe } from '@/lib/renderProbe';
import { useRestSettings } from '@/hooks/useRestSettings';
import { useVisualMode } from '@/hooks/useVisualMode';
import { useQuickNav } from '@/hooks/useQuickNav';
import { useWorldMusic } from '@/hooks/useWorldMusic';
import { useSessionWorlds } from '@/hooks/useSessionWorlds';
import { footballHolds, footballMovements } from '@/data/footballMovements';
import { FootballHoldScreen } from '@/screens/FootballHoldScreen';
import { FootballScreen } from '@/screens/FootballScreen';
import { usePwaUpdate } from '@/hooks/usePwaUpdate';
import { UpdateBanner } from '@/components/UpdateBanner';
import { useEffect, useRef, useState } from 'react';
import type { ReactNode } from 'react';
import type { FrameSinkRef } from '@/hooks/useExerciseTimer';

/**
 * How long a finished timed exercise stays on screen before the session moves
 * on: long enough for the stopwatch's target marker to complete its two pulses.
 */
export const TARGET_REACHED_HOLD_MS = 1_400;

export function App() {
  const [state, rawDispatch] = useSessionReducer();
  const dispatch = useTrackedSessionDispatch(state, rawDispatch);
  const [settingsOpen, setSettingsOpen] = useState(false);
  const { restSecondsFor, setRestSeconds, resetRestSeconds } =
    useRestSettings();
  const { visualMode, setVisualMode } = useVisualMode();
  const { quickNav, setQuickNav } = useQuickNav();
  const { musicOn, setMusicOn } = useWorldMusic();
  const { sessionWorlds, markSeen, dealAgain } = useSessionWorlds();
  const { updateAvailable, isApplying, applyUpdate, dismissUpdate } =
    usePwaUpdate();
  const exercise = programme[state.exerciseIndex];
  const exerciseSeconds = exercise.mode === 'timer' ? exercise.durationSec : 0;
  const restSeconds = restSecondsFor(exercise.id);
  const currentSideLabel = sideLabel(exercise, state.sideIndex);
  const activeMedia = demonstrationForSide(exercise.media, state.sideIndex);
  const activeExerciseName = exercise.activeName ?? exercise.name;
  const updateBanner = updateAvailable ? (
    <UpdateBanner
      isApplying={isApplying}
      onApply={applyUpdate}
      onDismiss={dismissUpdate}
    />
  ) : null;

  // Decode the stopwatch clicks at startup. This does not unlock iOS audio —
  // creating a context outside a gesture leaves it suspended. Começar / Iniciar
  // / the crown call unlockStopwatchSounds() from the tap itself.
  useEffect(() => {
    unlockStopwatchSounds();
  }, []);

  // Counts every App render for the ?debug render-rate badge (issue #11).
  // The increment is unconditional: the regression test in App.test.tsx reads
  // renderProbe.count, and it must measure real renders — not silently read
  // zero because ?debug isn't in the jsdom URL. PerfBadge stays responsible
  // for hiding itself when the flag is off, so the production UI pays nothing.
  useEffect(() => {
    renderProbe.count += 1;
  });

  // The stopwatch hand subscribes to this channel; the exercise timer writes
  // the precise remaining time here every animation frame, so the sweep never
  // goes through React state (issue #11).
  const stopwatchSweepRef = useRef<FrameSinkRef['current']>(null);

  // The timer belongs to one leg of one set; when that changes it restarts
  // during render, so the set counter and the countdown are never out of step.
  const timer = useExerciseTimer(
    exerciseSeconds,
    `${state.screen}:${state.exerciseIndex}:${state.currentSet}:${state.sideIndex}`,
    stopwatchSweepRef,
    // A timed leg runs from its first frame. Left to the effect below alone,
    // that frame was committed as paused, and the football world stopped its
    // music and its animals for an instant at the start of every hold.
    state.screen === 'active' && exercise.mode === 'timer'
  );

  useTimer(state.screen, state.instructionsOpen, dispatch);

  // Exactly four beeps at 4, 3, 2, 1 remaining. Prepare is only three seconds,
  // so it stays silent — a 3-beep countdown would break the four-beep pattern.
  const cueRemaining =
    state.screen === 'rest'
      ? state.countdownSecondsRemaining
      : timer.secondsRemaining;
  const cueActive =
    (state.screen === 'active' &&
      exercise.mode === 'timer' &&
      !state.instructionsOpen) ||
    state.screen === 'rest';
  useCountdownCue(cueRemaining, cueActive);

  // The player's own movement counts repetitions; a hold is counted by the
  // timer. Exercises without a drawn player keep their classic screens.
  const movement =
    visualMode === 'futebol' && exercise.mode === 'repetitions'
      ? footballMovements[exercise.id]
      : undefined;
  const hold =
    visualMode === 'futebol' && exercise.mode === 'timer'
      ? footballHolds[exercise.id]
      : undefined;

  // Hold the audio session open through prepare, the timed hold, and rest,
  // and while animals may call out in a football world.
  // Everywhere else, stop the silent loop so idle/final screens do not keep
  // Web Audio rendering.
  const needsKeepAlive =
    state.screen === 'prepare' ||
    state.screen === 'rest' ||
    (state.screen === 'active' &&
      (exercise.mode === 'timer' || movement !== undefined));
  useEffect(() => {
    if (needsKeepAlive) holdStopwatchKeepAlive();
    else releaseStopwatchKeepAlive();
  }, [needsKeepAlive]);

  const repetitionElapsedSeconds = useElapsedTimer(
    state.screen === 'active' && exercise.mode === 'repetitions',
    state.instructionsOpen,
    // Reselecting the running exercise sends it back to its intro without
    // moving the index, so the screen has to be part of what identifies a run.
    `${state.exerciseIndex}:${state.screen}`
  );

  // Pause exercise timer when instructions overlay is open (#10)
  useEffect(() => {
    timer.setPaused(state.instructionsOpen);
  }, [state.instructionsOpen, timer.setPaused]);

  useEffect(() => {
    if (state.screen === 'active' && exercise.mode === 'timer') {
      timer.restart();
    }
  }, [
    exercise.mode,
    state.currentSet,
    state.exerciseIndex,
    state.screen,
    state.sideIndex,
    timer.restart,
  ]);

  // Auto-advance timed exercises when their countdown completes, after a beat
  // on the finished dial. Advancing on the same tick took the screen away
  // ~10ms after the target marker lit up, so the child never saw the exercise
  // land — the marker's two pulses (620ms each, `stopwatch-target-pulse` in
  // index.css) played to nobody. The hold covers them with a little slack.
  useEffect(() => {
    if (state.screen !== 'active' || exercise.mode !== 'timer') return;
    // The next screen has no overlay to close and its countdown would wait
    // for one forever, so the child reads first and moves on afterwards.
    if (state.instructionsOpen) return;

    const done = timer.secondsRemaining <= 0 && !timer.isRunning;
    if (!done) return;

    const advance = setTimeout(() => {
      dispatch({ type: 'ADVANCE_SET', restSeconds });
    }, TARGET_REACHED_HOLD_MS);
    // Anything that ends the run mid-hold — navigation, a reset, the crown —
    // changes these deps and drops the pending advance with it.
    return () => clearTimeout(advance);
  }, [
    dispatch,
    exercise.mode,
    restSeconds,
    state.instructionsOpen,
    state.screen,
    timer.isRunning,
    timer.secondsRemaining,
  ]);

  if (settingsOpen) {
    return (
      <>
        <SettingsScreen
          restSecondsFor={restSecondsFor}
          onChangeRestSeconds={setRestSeconds}
          onReset={resetRestSeconds}
          visualMode={visualMode}
          onChangeVisualMode={setVisualMode}
          musicOn={musicOn}
          onChangeMusic={setMusicOn}
          quickNav={quickNav}
          onChangeQuickNav={setQuickNav}
          onClose={() => setSettingsOpen(false)}
        />
        {updateBanner}
      </>
    );
  }

  const start = () => {
    // The one gesture every session passes through. Timed exercises
    // auto-start after prepare, so without this the first beep would
    // be the first sound of the run — and iOS only resumes a
    // suspended context from inside a user gesture. Request
    // keep-alive before unlock so the silent loop starts in this
    // same tap; overlay close on intro/repetitions does not.
    if (exercise.mode === 'timer' || movement) holdStopwatchKeepAlive();
    unlockStopwatchSounds();
    dispatch({ type: 'START' });
  };
  const footballScreen =
    movement && exercise.mode === 'repetitions' ? (
      <FootballScreen
        // Same position on the intro and the active screen, so the scenery and
        // the player survive "Começar".
        key={exercise.id}
        exerciseId={exercise.id}
        exerciseName={activeExerciseName}
        summary={exercise.summary}
        movement={movement}
        world={sessionWorlds[exercise.id]}
        musicOn={musicOn}
        totalReps={exercise.reps}
        active={state.screen === 'active'}
        paused={state.instructionsOpen}
        onWorldShown={markSeen}
        onHome={() => dispatch({ type: 'RESET' })}
        onInstructions={() => dispatch({ type: 'OPEN_INSTRUCTIONS' })}
        onStart={start}
        onFinish={() => dispatch({ type: 'COMPLETE_EXERCISE' })}
      />
    ) : hold && state.screen !== 'final' ? (
      <FootballHoldScreen
        key={exercise.id}
        exerciseId={exercise.id}
        exerciseName={activeExerciseName}
        summary={exercise.summary}
        hold={hold}
        world={sessionWorlds[exercise.id]}
        musicOn={musicOn}
        stage={state.screen}
        sideLabel={currentSideLabel}
        // A rest leads into the first side of the next set.
        sideIndex={state.screen === 'rest' ? 0 : state.sideIndex}
        secondsRemaining={
          state.screen === 'intro'
            ? exerciseSeconds
            : state.screen === 'active'
              ? timer.secondsRemaining
              : state.countdownSecondsRemaining
        }
        totalSeconds={exerciseSeconds}
        holdsDone={
          state.screen === 'rest'
            ? state.currentSet * legsPerSet(exercise)
            : (state.currentSet - 1) * legsPerSet(exercise) + state.sideIndex
        }
        totalHolds={exercise.sets * legsPerSet(exercise)}
        isRunning={timer.isRunning}
        covered={state.instructionsOpen}
        onWorldShown={markSeen}
        onHome={() => dispatch({ type: 'RESET' })}
        onInstructions={() => dispatch({ type: 'OPEN_INSTRUCTIONS' })}
        onStart={start}
        onToggle={() => {
          unlockStopwatchSounds();
          timer.toggle();
        }}
        onRestart={timer.restart}
        onSkipRest={() => {
          unlockStopwatchSounds();
          dispatch({ type: 'SKIP_REST' });
        }}
      />
    ) : null;

  let content: ReactNode;
  switch (state.screen) {
    case 'intro':
      content = (
        <>
          {footballScreen ?? (
            <ExerciseOverview
              exerciseName={exercise.name}
              phaseLabel={phaseLabels[exercise.phase]}
              currentExercise={state.exerciseIndex + 1}
              totalExercises={programme.length}
              targetSummary={exercise.summary}
              media={exercise.media}
              onInstructions={() => dispatch({ type: 'OPEN_INSTRUCTIONS' })}
              onPrimaryAction={start}
            />
          )}
          <InstructionsOverlay
            exercise={exercise}
            open={state.instructionsOpen}
            onClose={() => {
              unlockStopwatchSounds();
              dispatch({ type: 'CLOSE_INSTRUCTIONS' });
            }}
          />
          <SettingsButton onClick={() => setSettingsOpen(true)} />
        </>
      );
      break;

    case 'active':
      content = (
        <>
          {footballScreen ??
            (exercise.mode === 'timer' ? (
              <ActiveScreen
                exerciseName={activeExerciseName}
                media={activeMedia}
                sideLabel={currentSideLabel}
                secondsRemaining={timer.secondsRemaining}
                totalSeconds={exerciseSeconds}
                isRunning={timer.isRunning}
                currentSet={state.currentSet}
                totalSets={exercise.sets}
                onToggle={() => {
                  unlockStopwatchSounds();
                  timer.toggle();
                }}
                onReset={timer.restart}
                onInstructions={() => dispatch({ type: 'OPEN_INSTRUCTIONS' })}
                onHome={() => dispatch({ type: 'RESET' })}
                frameSink={stopwatchSweepRef}
              />
            ) : (
              <ExerciseOverview
                exerciseName={activeExerciseName}
                phaseLabel={phaseLabels[exercise.phase]}
                currentExercise={state.exerciseIndex + 1}
                totalExercises={programme.length}
                targetSummary={exercise.summary}
                media={exercise.media}
                active
                elapsedSeconds={repetitionElapsedSeconds}
                hint={exercise.perSide ? SIDE_SWAP_HINT : undefined}
                onHome={() => dispatch({ type: 'RESET' })}
                onInstructions={() => dispatch({ type: 'OPEN_INSTRUCTIONS' })}
                onPrimaryAction={() => dispatch({ type: 'COMPLETE_EXERCISE' })}
              />
            ))}
          <InstructionsOverlay
            exercise={exercise}
            open={state.instructionsOpen}
            onClose={() => {
              unlockStopwatchSounds();
              dispatch({ type: 'CLOSE_INSTRUCTIONS' });
            }}
          />
        </>
      );
      break;

    case 'prepare':
      content = (
        <>
          {footballScreen ?? (
            <PrepareScreen
              secondsRemaining={state.countdownSecondsRemaining}
              sideLabel={currentSideLabel}
              onHome={() => dispatch({ type: 'RESET' })}
            />
          )}
        </>
      );
      break;

    case 'rest':
      content = (
        <>
          {footballScreen ?? (
            <RestScreen
              secondsRemaining={state.countdownSecondsRemaining}
              totalSeconds={restSeconds}
              onSkip={() => {
                unlockStopwatchSounds();
                dispatch({ type: 'SKIP_REST' });
              }}
              onHome={() => dispatch({ type: 'RESET' })}
            />
          )}
        </>
      );
      break;

    case 'final':
      content = (
        <FinalScreen
          rating={state.rating}
          onRate={(rating) => dispatch({ type: 'RATE', rating })}
          onRestart={() => {
            // An installed app can stay open for days, so a new session is
            // also the moment for new scenery.
            dealAgain();
            dispatch({ type: 'RESET' });
          }}
        />
      );
      break;
  }

  return (
    <>
      {quickNav && state.screen !== 'final' && (
        <ExerciseNav
          currentIndex={state.exerciseIndex}
          onPrev={() => dispatch({ type: 'PREV_EXERCISE' })}
          onNext={() => dispatch({ type: 'NEXT_EXERCISE' })}
          onSelect={(index) => dispatch({ type: 'SELECT_EXERCISE', index })}
        />
      )}
      {content}
      <PerfBadge />
      {updateBanner}
    </>
  );
}

export default App;
