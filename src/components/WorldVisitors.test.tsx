import { act, cleanup, render } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { visitors, type Visitor, type VisitorId } from '@/data/visitors';
import { worlds } from '@/data/worlds';
import { WorldVisitors } from './WorldVisitors';

const IDS: VisitorId[] = ['tubarao', 'baleia'];
const present = () =>
  document.querySelector('[data-visitor]')?.getAttribute('data-visitor');
/** React listens for the prefixed name in jsdom, which has no AnimationEvent. */
const endAnimation = (selector: string) =>
  act(() => {
    document
      .querySelector(selector)!
      .dispatchEvent(new Event('webkitAnimationEnd', { bubbles: true }));
  });
const wait = (ms: number) =>
  act(() => {
    vi.advanceTimersByTime(ms);
  });

describe('WorldVisitors', () => {
  beforeEach(() => {
    vi.useFakeTimers();
  });
  afterEach(() => {
    cleanup();
    vi.useRealTimers();
  });

  it('sends them one at a time, in turn, and starts over', () => {
    const onAppear = vi.fn();
    render(<WorldVisitors ids={IDS} running onAppear={onAppear} />);
    expect(present()).toBeUndefined();

    for (const expected of ['tubarao', 'baleia', 'tubarao']) {
      wait(60_000);
      expect(present()).toBe(expected);
      endAnimation('[data-visitor]');
      expect(present()).toBeUndefined();
    }
    expect(onAppear).toHaveBeenCalledTimes(3);
  });

  it('lets nobody in while the exercise is paused', () => {
    const onAppear = vi.fn();
    const view = render(
      <WorldVisitors ids={IDS} running={false} onAppear={onAppear} />
    );
    wait(60_000);
    expect(onAppear).not.toHaveBeenCalled();

    view.rerender(<WorldVisitors ids={IDS} running onAppear={onAppear} />);
    wait(60_000);
    expect(present()).toBe('tubarao');
  });

  it('is not ended by the animation of the picture inside', () => {
    render(<WorldVisitors ids={IDS} running onAppear={() => {}} />);
    wait(60_000);
    endAnimation('[data-visitor] img');
    expect(present()).toBe('tubarao');
  });
});

describe('visitor files', () => {
  it('ships every picture and sound, and every visitor has a world', () => {
    // Only the paths are used; nothing is imported.
    const shipped = new Set(Object.keys(import.meta.glob('/public/**/*')));
    const files = Object.values(visitors).flatMap(
      ({ image, sound }: Visitor) => [
        ...(image ? [image] : []),
        ...(sound ? [`/sounds/worlds/${sound}.mp3`] : []),
      ]
    );
    expect(files.filter((file) => !shipped.has(`/public${file}`))).toEqual([]);

    const invited = new Set(worlds.flatMap((world) => world.visitors ?? []));
    expect([...invited].sort()).toEqual(Object.keys(visitors).sort());
  });
});
