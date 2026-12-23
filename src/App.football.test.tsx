import { act, cleanup, render, screen } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { footballMovements } from '@/data/footballMovements';
import { programme } from '@/data/programme';
import { SEEN_WORLDS_STORAGE_KEY } from '@/hooks/useSessionWorlds';
import { VISUAL_MODE_STORAGE_KEY } from '@/hooks/useVisualMode';
import { App } from './App';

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
    cleanup();
    vi.useRealTimers();
  });

  it('stays off until it is chosen, then survives a reload', () => {
    const first = render(<App />);
    selectExercise(SUPER_HOMEM_INDEX);
    expect(shownWorld()).toBeUndefined();

    click(/definições/i);
    act(() => screen.getByRole('radio', { name: 'Futebol' }).click());
    click(/concluído/i);
    expect(shownWorld()).toBeTruthy();

    first.unmount();
    render(<App />);
    selectExercise(SUPER_HOMEM_INDEX);
    expect(shownWorld()).toBeTruthy();
  });

  it('leaves exercises without a drawn player as they were', () => {
    openSuperHomem();
    selectExercise(programme.findIndex(({ id }) => id === 'prancha-de-joelhos'));
    expect(shownWorld()).toBeUndefined();
    expect(
      document.querySelector('img[src="/prancha-de-joelhos.jpg"]')
    ).not.toBeNull();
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
        .getByRole('button', { name: 'Som dos animais' })
        .getAttribute('aria-pressed');
    expect(pressed()).toBe('true');
    click(/som dos animais/i);
    expect(pressed()).toBe('false');

    first.unmount();
    openSuperHomem();
    click(/começar/i);
    expect(pressed()).toBe('false');
  });

  it('shows the worlds asked for in the address, ignoring unknown ones', () => {
    window.history.replaceState(null, '', '/?mundo=naufragio,nada,lua');
    try {
      openSuperHomem();
      const shown = Object.keys(footballMovements).map((id) => {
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
});
