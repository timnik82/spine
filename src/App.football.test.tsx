import { act, cleanup, render, screen } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { QUICK_NAV_STORAGE_KEY } from '@/hooks/useQuickNav';
import { footballExerciseIds, footballMovements } from '@/data/footballMovements';
import { programme } from '@/data/programme';
import { SEEN_WORLDS_STORAGE_KEY } from '@/hooks/useSessionWorlds';
import { VISUAL_MODE_STORAGE_KEY } from '@/hooks/useVisualMode';
import { WORLD_MUSIC_STORAGE_KEY } from '@/hooks/useWorldMusic';
import * as sounds from '@/lib/sounds';
import { App, TARGET_REACHED_HOLD_MS } from './App';

const SUPER_HOMEM_INDEX = programme.findIndex(({ id }) => id === 'cao-de-caca');
const LOOP_MS = footballMovements['cao-de-caca']!.loopMs;

function click(name: RegExp) {
  act(() => screen.getByRole('button', { name }).click());
}

function advance(milliseconds: number) {
  act(() => {
    vi.advanceTimersByTime(milliseconds);
  });
}

function selectExercise(index: number) {
  const select = screen.getByRole('combobox') as HTMLSelectElement;
  act(() => {
    select.value = String(index);
    select.dispatchEvent(new Event('change', { bubbles: true }));
  });
}

function openSuperHomem() {
  window.localStorage.setItem(VISUAL_MODE_STORAGE_KEY, 'futebol');
  const view = render(<App />);
  selectExercise(SUPER_HOMEM_INDEX);
  return view;
}

const shownWorld = () =>
  document.querySelector('[data-world]')?.getAttribute('data-world');
const reps = () =>
  screen.getByRole('progressbar').getAttribute('aria-valuenow');

describe('football mode', () => {
  beforeEach(() => {
    vi.useFakeTimers();
    window.localStorage.clear();
    // The tests jump between exercises with the quick navigation bar.
    window.localStorage.setItem(QUICK_NAV_STORAGE_KEY, 'on');
    Object.defineProperty(window, 'matchMedia', {
      configurable: true,
      value: vi.fn().mockReturnValue({
        matches: false,
        addEventListener: vi.fn(),
        removeEventListener: vi.fn(),
      }),
    });
  });

  afterEach(() => {
    // Spies on the sound module must not outlive a test that failed.
    vi.restoreAllMocks();
    cleanup();
    vi.useRealTimers();
  });

  it('is on by default, and choosing classic survives a reload', () => {
    const first = render(<App />);
    selectExercise(SUPER_HOMEM_INDEX);
    expect(shownWorld()).toBeTruthy();

    click(/definições/i);
    act(() => screen.getByRole('radio', { name: 'Clássico' }).click());
    click(/concluído/i);
    expect(shownWorld()).toBeUndefined();

    first.unmount();
    render(<App />);
    selectExercise(SUPER_HOMEM_INDEX);
    expect(shownWorld()).toBeUndefined();
  });

  it('covers the whole programme', () => {
    window.localStorage.setItem(VISUAL_MODE_STORAGE_KEY, 'futebol');
    render(<App />);
    const shown = programme.map((_, index) => {
      selectExercise(index);
      return shownWorld();
    });
    expect(shown.every(Boolean)).toBe(true);
    // Nobody trains twice in the same place.
    expect(new Set(shown).size).toBe(programme.length);
  });

  it('shows two minutes as a clock', () => {
    window.localStorage.setItem(VISUAL_MODE_STORAGE_KEY, 'futebol');
    render(<App />);
    selectExercise(programme.findIndex(({ id }) => id === 'marcha-no-lugar'));
    expect(screen.getByText('2:00')).toBeTruthy();
    click(/começar/i);
    advance(3_000);
    advance(55_100);
    expect(screen.getByText('1:05')).toBeTruthy();
  });

  it('counts a repetition once both sides are done and names the working limbs', () => {
    openSuperHomem();
    click(/começar/i);
    expect(reps()).toBe('0');

    advance(LOOP_MS * 0.1);
    expect(screen.getByText('Expira')).toBeTruthy();
    expect(screen.getByText(/Braço direito/).textContent).toContain(
      'Perna esquerda'
    );

    advance(LOOP_MS * 0.5);
    expect(screen.getByText(/Braço esquerdo/).textContent).toContain(
      'Perna direita'
    );
    expect(reps()).toBe('0');

    advance(LOOP_MS * 0.4);
    expect(reps()).toBe('1');
  });

  it('starts the count from zero no matter how long the introduction ran', () => {
    openSuperHomem();
    advance(LOOP_MS * 3.4);
    click(/começar/i);
    advance(LOOP_MS * 0.5);
    expect(reps()).toBe('0');
  });

  it('stops counting while paused and while the instructions are open', () => {
    openSuperHomem();
    click(/começar/i);
    advance(LOOP_MS * 0.5);

    click(/pausar/i);
    advance(LOOP_MS * 5);
    expect(reps()).toBe('0');

    click(/continuar/i);
    advance(LOOP_MS * 0.5);
    expect(reps()).toBe('1');

    click(/instruções/i);
    advance(LOOP_MS * 5);
    click(/fechar/i);
    expect(reps()).toBe('1');
  });

  it('celebrates the last repetition and waits for the child to move on', () => {
    openSuperHomem();
    click(/começar/i);
    advance(LOOP_MS * 9);

    expect(reps()).toBe('8');
    expect(screen.getByText('Golo!')).toBeTruthy();
    expect(screen.getByRole('status').textContent).toMatch(/terminaste/i);
    // Still there, but a late tap on it does nothing.
    click(/pausar/i);
    expect(
      screen
        .getByRole('button', { name: /pausar/i })
        .getAttribute('aria-disabled')
    ).toBe('true');

    click(/terminei/i);
    expect(
      screen.getByRole('heading', {
        name: programme[SUPER_HOMEM_INDEX + 1].name,
      })
    ).toBeTruthy();
  });

  it('covers every exercise that is counted in repetitions', () => {
    window.localStorage.setItem(VISUAL_MODE_STORAGE_KEY, 'futebol');
    render(<App />);
    const worldsSeen = new Set<string | null | undefined>();

    programme.forEach((exercise, index) => {
      if (exercise.mode !== 'repetitions') return;
      selectExercise(index);
      expect(shownWorld(), exercise.id).toBeTruthy();
      worldsSeen.add(shownWorld());

      const { loopMs } = footballMovements[exercise.id]!;
      click(/começar/i);
      advance(loopMs * (exercise.reps + 0.2));
      expect(reps(), exercise.id).toBe(String(exercise.reps));
    });

    // Each of them happens somewhere else.
    expect(worldsSeen.size).toBe(4);
  });

  it('keeps one world through the session and changes it in the next', () => {
    const first = openSuperHomem();
    const world = shownWorld();
    click(/começar/i);
    expect(shownWorld()).toBe(world);
    selectExercise(0);
    selectExercise(SUPER_HOMEM_INDEX);
    expect(shownWorld()).toBe(world);

    first.unmount();
    openSuperHomem();
    expect(shownWorld()).not.toBe(world);
  });

  it('survives an unreadable history', () => {
    window.localStorage.setItem(SEEN_WORLDS_STORAGE_KEY, '{"cao-de-caca":3}');
    openSuperHomem();
    expect(shownWorld()).toBeTruthy();
  });

  it('remembers that the animals were silenced', () => {
    const first = openSuperHomem();
    click(/começar/i);
    const pressed = () =>
      screen
        .getByRole('button', { name: 'Som do mundo' })
        .getAttribute('aria-pressed');
    expect(pressed()).toBe('true');
    click(/som do mundo/i);
    expect(pressed()).toBe('false');

    first.unmount();
    openSuperHomem();
    click(/começar/i);
    expect(pressed()).toBe('false');
  });

  it('asks for the music of the world on screen, and only plays it after Começar', () => {
    const music = vi.spyOn(sounds, 'setWorldMusic').mockImplementation(() => {});
    const view = openSuperHomem();
    const world = shownWorld();
    expect(music).toHaveBeenLastCalledWith(world, false);
    // Not once before the tap: an earlier request to play must not hide
    // behind a later one to wait.
    expect(music.mock.calls.filter(([, playing]) => playing)).toEqual([]);

    click(/começar/i);
    expect(music).toHaveBeenLastCalledWith(world, true);

    // The speaker button pauses it with the rest of the world, keeping its
    // place; it does not let the loop go.
    click(/som do mundo/i);
    expect(music).toHaveBeenLastCalledWith(world, false);
    click(/som do mundo/i);
    expect(music).toHaveBeenLastCalledWith(world, true);

    view.unmount();
    expect(music).toHaveBeenLastCalledWith(null, false);
  });

  it('keeps the music going from the countdown into the hold', () => {
    const music = vi.spyOn(sounds, 'setWorldMusic').mockImplementation(() => {});
    window.localStorage.setItem(VISUAL_MODE_STORAGE_KEY, 'futebol');
    render(<App />);
    const world = shownWorld();
    click(/começar/i);
    expect(screen.getByText('Prepara')).toBeTruthy();
    expect(music).toHaveBeenLastCalledWith(world, true);
    music.mockClear();

    advance(3_000);
    advance(2_000);
    expect(screen.queryByText('Prepara')).toBeNull();
    // The first frame of the hold must not look like a pause: nothing may
    // tell the music to wait, or to go, on the way in.
    expect(
      music.mock.calls.filter(([wanted, playing]) => wanted === null || !playing)
    ).toEqual([]);
  });

  it('stops asking for music once Definições turns it off', () => {
    const music = vi.spyOn(sounds, 'setWorldMusic').mockImplementation(() => {});
    openSuperHomem();
    expect(music).toHaveBeenLastCalledWith(shownWorld(), false);

    click(/definições/i);
    act(() => screen.getByRole('checkbox', { name: 'Música' }).click());
    click(/concluído/i);
    expect(music).toHaveBeenLastCalledWith(null, false);
  });

  it('leaves the music out when Definições turned it off', () => {
    window.localStorage.setItem(WORLD_MUSIC_STORAGE_KEY, 'off');
    const music = vi.spyOn(sounds, 'setWorldMusic').mockImplementation(() => {});
    openSuperHomem();
    click(/começar/i);
    expect(music).toHaveBeenLastCalledWith(null, true);
  });

  it('shows the worlds asked for in the address, ignoring unknown ones', () => {
    window.history.replaceState(null, '', '/?mundo=naufragio,nada,lua');
    try {
      openSuperHomem();
      const shown = footballExerciseIds.map((id) => {
        selectExercise(programme.findIndex((exercise) => exercise.id === id));
        return shownWorld();
      });
      expect(shown[0]).toBe('naufragio');
      expect(shown[1]).toBeTruthy();
      expect(shown[2]).toBe('lua');
    } finally {
      window.history.replaceState(null, '', '/');
    }
  });

  it('keeps one world through the countdown, both legs and the rest', () => {
    window.localStorage.setItem(VISUAL_MODE_STORAGE_KEY, 'futebol');
    render(<App />);
    selectExercise(
      programme.findIndex(({ id }) => id === 'equilibrio-numa-perna')
    );
    const scenery = document.querySelector('[data-world]');
    const scored = () => document.querySelectorAll('.fb-ball--scored').length;
    const mirrored = () =>
      document.querySelector('.fb-stage--mirrored') !== null;
    expect(scenery).not.toBeNull();

    click(/começar/i);
    expect(screen.getByText('Prepara')).toBeTruthy();
    advance(3_000);
    expect(screen.getByText('Perna direita')).toBeTruthy();
    expect(mirrored()).toBe(false);
    expect(document.querySelectorAll('.fb-balls > svg')).toHaveLength(6);

    advance(20_100);
    expect(screen.getByText('Golo!')).toBeTruthy();
    expect(scored()).toBe(1);

    advance(TARGET_REACHED_HOLD_MS);
    advance(3_000);
    expect(screen.getByText('Perna esquerda')).toBeTruthy();
    expect(mirrored()).toBe(true);

    advance(20_100);
    advance(TARGET_REACHED_HOLD_MS);
    expect(screen.getByText('Descansa')).toBeTruthy();
    expect(scored()).toBe(2);
    expect(mirrored()).toBe(false);

    click(/saltar descanso/i);
    expect(screen.getByText('Prepara')).toBeTruthy();
    expect(document.querySelector('[data-world]')).toBe(scenery);
  });

  it('pauses a hold and resumes it where it was', () => {
    window.localStorage.setItem(VISUAL_MODE_STORAGE_KEY, 'futebol');
    render(<App />);
    selectExercise(
      programme.findIndex(({ id }) => id === 'equilibrio-numa-perna')
    );
    click(/começar/i);
    advance(3_000);
    advance(5_100);
    const left = () => screen.getByRole('timer').getAttribute('aria-label');
    expect(left()).toBe('15 segundos');

    click(/pausar/i);
    advance(10_000);
    expect(left()).toBe('15 segundos');

    click(/continuar/i);
    advance(2_000);
    expect(left()).toBe('13 segundos');
  });

  it.each(['classico', 'futebol'])(
    'does not get stuck when the instructions open on the finished hold (%s)',
    (mode) => {
      window.localStorage.setItem(VISUAL_MODE_STORAGE_KEY, mode);
      render(<App />);
      selectExercise(
        programme.findIndex(({ id }) => id === 'equilibrio-numa-perna')
      );
      click(/começar/i);
      advance(3_000);
      advance(20_100);
      click(/instruções/i);
      advance(TARGET_REACHED_HOLD_MS * 3);
      click(/fechar/i);
      advance(TARGET_REACHED_HOLD_MS);
      expect(screen.getByText('Perna esquerda')).toBeTruthy();
      advance(3_000);
      expect(screen.getByRole('button', { name: /pausar/i })).toBeTruthy();
    }
  );
});
