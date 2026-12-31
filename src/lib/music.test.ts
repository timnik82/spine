import { beforeEach, describe, expect, it, vi } from 'vitest';
import {
  MUSIC_DUCKED,
  MUSIC_VOLUME,
  duckMusic,
  endMusicDuck,
  resetMusicForTests,
  setMusic,
  type MusicTrack,
} from '@/lib/music';

class FakeParam {
  events: [string, ...number[]][] = [];
  cancelScheduledValues(time: number) {
    this.events.push(['cancel', time]);
  }
  setValueAtTime(value: number, time: number) {
    this.events.push(['set', value, time]);
  }
  linearRampToValueAtTime(value: number, time: number) {
    this.events.push(['ramp', value, time]);
  }
  setTargetAtTime(value: number, time: number, constant: number) {
    this.events.push(['target', value, time, constant]);
  }
}

class FakeNode extends EventTarget {
  connectedTo: unknown[] = [];
  connect(target: unknown) {
    this.connectedTo.push(target);
  }
  disconnect() {
    this.connectedTo = [];
  }
}

class FakeGain extends FakeNode {
  gain = new FakeParam();
}

class FakeSource extends FakeNode {
  buffer: unknown = null;
  loop = false;
  loopStart = 0;
  loopEnd = 0;
  started: { when: number; offset: number } | null = null;
  stoppedAt: number | null = null;
  start(when = 0, offset = 0) {
    this.started = { when, offset };
  }
  stop(when = 0) {
    this.stoppedAt = when;
  }
}

class FakeContext extends EventTarget {
  state: AudioContextState = 'running';
  currentTime = 10;
  destination = {};
  sources: FakeSource[] = [];
  gains: FakeGain[] = [];
  createGain() {
    const gain = new FakeGain();
    this.gains.push(gain);
    return gain;
  }
  createBufferSource() {
    const source = new FakeSource();
    this.sources.push(source);
    return source;
  }
  setState(state: AudioContextState) {
    this.state = state;
    this.dispatchEvent(new Event('statechange'));
  }
  /** Sources that were started and not told to stop. */
  get sounding() {
    return this.sources.filter((s) => s.started && s.stoppedAt === null);
  }
}

const asContext = (ctx: FakeContext) => ctx as unknown as AudioContext;
const buffer = (duration: number) => ({ duration }) as AudioBuffer;
const track = (id: string, loopSeconds = 48): MusicTrack => ({
  id,
  file: `music/${id}.mp3`,
  loopSeconds,
  padSeconds: 0.25,
});

/** A decoder whose files arrive when the test says so. */
function slowDecoder() {
  const pending = new Map<string, (b: AudioBuffer | null) => void>();
  const decode = vi.fn(
    (_ctx: AudioContext, file: string) =>
      new Promise<AudioBuffer | null>((resolve) => pending.set(file, resolve))
  );
  const arrive = async (id: string, result: AudioBuffer | null = buffer(48.5)) => {
    pending.get(`music/${id}.mp3`)?.(result);
    await Promise.resolve();
    await Promise.resolve();
  };
  return { decode, arrive };
}

describe('world music', () => {
  beforeEach(resetMusicForTests);

  it('loads a loop when it is wanted and plays it only when told to', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();

    setMusic(asContext(ctx), track('piratas'), false, decode);
    await arrive('piratas');
    expect(decode).toHaveBeenCalledTimes(1);
    expect(ctx.sounding).toHaveLength(0);

    setMusic(asContext(ctx), track('piratas'), true, decode);
    expect(decode).toHaveBeenCalledTimes(1);
    expect(ctx.sounding).toHaveLength(1);
  });

  it('plays a window of exactly the loop from inside the padded file', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();
    setMusic(asContext(ctx), track('piratas'), true, decode);
    await arrive('piratas');

    const [source] = ctx.sounding;
    expect(source.loop).toBe(true);
    // On the loop's own downbeat, after the stretch repeated in front of it.
    expect(source.loopStart).toBeCloseTo(0.25);
    expect(source.loopEnd - source.loopStart).toBeCloseTo(48);
    expect(source.loopEnd).toBeLessThanOrEqual(48.5);
    expect(source.started?.offset).toBeCloseTo(source.loopStart);
    // It fades in instead of landing at full volume.
    expect(ctx.gains.at(-1)?.gain.events).toEqual([
      ['set', 0, 10],
      ['ramp', MUSIC_VOLUME, expect.any(Number)],
    ]);
  });

  it('loops the whole file when it is shorter than the loop it should hold', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();
    setMusic(asContext(ctx), track('piratas'), true, decode);
    await arrive('piratas', buffer(30));

    const [source] = ctx.sounding;
    expect(source.loop).toBe(true);
    expect(source.loopEnd).toBe(0);
    expect(source.started?.offset).toBe(0);
  });

  it('waits for a suspended context and starts once it runs', async () => {
    const ctx = new FakeContext();
    ctx.state = 'suspended';
    const { decode, arrive } = slowDecoder();

    setMusic(asContext(ctx), track('lua'), true, decode);
    await arrive('lua');
    expect(ctx.sounding).toHaveLength(0);

    ctx.setState('running');
    expect(ctx.sounding).toHaveLength(1);
    // Waking twice must not stack a second copy on the first.
    ctx.setState('running');
    expect(ctx.sounding).toHaveLength(1);
  });

  it('goes on from where a pause stopped it', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();
    setMusic(asContext(ctx), track('selva'), true, decode);
    await arrive('selva');
    const first = ctx.sounding[0];

    ctx.currentTime += 60; // once round the 48 s loop and 12 s more
    setMusic(asContext(ctx), track('selva'), false, decode);
    expect(first.stoppedAt).toBeGreaterThan(ctx.currentTime);
    expect(ctx.sounding).toHaveLength(0);

    ctx.currentTime += 30; // the pause itself does not move the music on
    setMusic(asContext(ctx), track('selva'), true, decode);
    const [second] = ctx.sounding;
    expect(second.started?.offset).toBeCloseTo(second.loopStart + 12);
  });

  it('starts the next world from the top and lets the old loop go', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();
    setMusic(asContext(ctx), track('selva'), true, decode);
    await arrive('selva');
    ctx.currentTime += 20;

    setMusic(asContext(ctx), track('lua'), true, decode);
    expect(ctx.sounding).toHaveLength(0);
    await arrive('lua');
    const [next] = ctx.sounding;
    expect(next.started?.offset).toBeCloseTo(next.loopStart);

    // Back in the first world later: fetched again, played from the top.
    setMusic(asContext(ctx), track('selva'), true, decode);
    await arrive('selva');
    expect(decode).toHaveBeenCalledTimes(3);
    expect(ctx.sounding[0].started?.offset).toBeCloseTo(
      ctx.sounding[0].loopStart
    );
  });

  it('ignores a file that arrives after the child has moved on', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();
    setMusic(asContext(ctx), track('selva'), true, decode);
    setMusic(asContext(ctx), track('lua'), true, decode);

    await arrive('selva');
    expect(ctx.sounding).toHaveLength(0);
    await arrive('lua');
    expect(ctx.sounding).toHaveLength(1);

    setMusic(asContext(ctx), null, false, decode);
    expect(ctx.sounding).toHaveLength(0);
  });

  it('tries again after a download that failed', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();
    setMusic(asContext(ctx), track('lua'), true, decode);
    await arrive('lua', null);
    expect(ctx.sounding).toHaveLength(0);

    setMusic(asContext(ctx), track('lua'), true, decode);
    await arrive('lua');
    expect(decode).toHaveBeenCalledTimes(2);
    expect(ctx.sounding).toHaveLength(1);
  });

  it('stops at once on a context that is not running', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();
    setMusic(asContext(ctx), track('lua'), true, decode);
    await arrive('lua');
    const [source] = ctx.sounding;

    ctx.state = 'suspended';
    setMusic(asContext(ctx), null, false, decode);
    // No fade is left scheduled to be heard when the context wakes.
    expect(source.stoppedAt).toBe(0);
    expect(source.connectedTo).toEqual([]);
  });

  it('lets go of a faded-out source without starting another', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();
    setMusic(asContext(ctx), track('lua'), true, decode);
    await arrive('lua');
    const [source] = ctx.sounding;
    const loopGain = ctx.gains[1];

    setMusic(asContext(ctx), null, false, decode);
    // Faded, not cut: still connected until the scheduled stop is reached.
    expect(loopGain.gain.events.at(-1)).toEqual(['ramp', 0, expect.any(Number)]);
    expect(source.connectedTo).toEqual([loopGain]);

    source.dispatchEvent(new Event('ended'));
    expect(source.connectedTo).toEqual([]);
    expect(loopGain.connectedTo).toEqual([]);
    expect(ctx.sources).toHaveLength(1);
  });

  it('cuts a fade short when the context stops in the middle of it', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();
    setMusic(asContext(ctx), track('lua'), true, decode);
    await arrive('lua');
    const [source] = ctx.sounding;

    setMusic(asContext(ctx), null, false, decode);
    expect(source.stoppedAt).toBeGreaterThan(ctx.currentTime);

    // An incoming call: the rest of the fade must not be waiting on resume.
    ctx.setState('suspended');
    expect(source.stoppedAt).toBe(0);
    expect(source.connectedTo).toEqual([]);
  });

  it('starts again when the source ends without being asked to', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();
    setMusic(asContext(ctx), track('lua'), true, decode);
    await arrive('lua');
    const [lost] = ctx.sounding;

    lost.dispatchEvent(new Event('ended'));
    expect(ctx.sources).toHaveLength(2);
    expect(ctx.sources[1].started).not.toBeNull();
  });

  it('starts over in a new audio context', async () => {
    const old = new FakeContext();
    const { decode, arrive } = slowDecoder();
    setMusic(asContext(old), track('lua'), true, decode);
    await arrive('lua');

    const fresh = new FakeContext();
    setMusic(asContext(fresh), track('lua'), true, decode);
    await arrive('lua');
    expect(decode).toHaveBeenCalledTimes(2);
    expect(fresh.sounding).toHaveLength(1);
    // The dead context can no longer start anything.
    old.setState('running');
    expect(old.sources).toHaveLength(1);
  });

  it('plays the newest download when an older one of the same world fails late', async () => {
    const old = new FakeContext();
    const fresh = new FakeContext();
    const settle: ((b: AudioBuffer | null) => void)[] = [];
    const decode = vi.fn(
      () => new Promise<AudioBuffer | null>((resolve) => settle.push(resolve))
    );

    setMusic(asContext(old), track('lua'), true, decode);
    setMusic(asContext(fresh), track('lua'), true, decode);
    expect(settle).toHaveLength(2);

    settle[0](null); // the dead context's download gives up first
    await Promise.resolve();
    settle[1](buffer(48.5));
    await Promise.resolve();
    await Promise.resolve();
    expect(fresh.sounding).toHaveLength(1);
  });

  it('comes back at once when the other sound is cut short', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();
    setMusic(asContext(ctx), track('lua'), true, decode);
    await arrive('lua');

    duckMusic(asContext(ctx), 4); // an animal, until 14
    ctx.currentTime += 1;
    endMusicDuck(asContext(ctx)); // paused: the animal is stopped
    expect(ctx.gains[0].gain.events.slice(-2)).toEqual([
      ['cancel', 11],
      ['target', 1, 11, expect.any(Number)],
    ]);
    // Saying it twice, or for a sound that never ducked, changes nothing.
    const scheduled = ctx.gains[0].gain.events.length;
    endMusicDuck(asContext(ctx));
    endMusicDuck(asContext(ctx), 'beep');
    expect(ctx.gains[0].gain.events).toHaveLength(scheduled);

    // The cut duck leaves nothing behind to stretch the next one.
    ctx.currentTime += 1;
    duckMusic(asContext(ctx), 0.6);
    expect(ctx.gains[0].gain.events.at(-1)).toEqual([
      'target',
      1,
      12.6,
      expect.any(Number),
    ]);
  });

  it('stays down for a beep when an animal beside it is cut short', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();
    setMusic(asContext(ctx), track('lua'), true, decode);
    await arrive('lua');

    duckMusic(asContext(ctx), 4, 'animal'); // until 14
    ctx.currentTime += 0.5;
    duckMusic(asContext(ctx), 1.1, 'beep'); // until 11.6
    expect(ctx.gains[0].gain.events.at(-1)).toEqual([
      'target',
      1,
      14,
      expect.any(Number),
    ]);

    ctx.currentTime += 0.5;
    endMusicDuck(asContext(ctx), 'animal');
    // Still down, and released when the beep is done, not now.
    expect(ctx.gains[0].gain.events.slice(-3)).toEqual([
      ['cancel', 11],
      ['target', MUSIC_DUCKED, 11, expect.any(Number)],
      ['target', 1, 11.6, expect.any(Number)],
    ]);
  });

  it('drops the samples when no world is wanted', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();
    setMusic(asContext(ctx), track('lua'), true, decode);
    await arrive('lua');

    setMusic(asContext(ctx), null, false, decode);
    setMusic(asContext(ctx), track('lua'), true, decode);
    expect(ctx.sounding).toHaveLength(0);
    await arrive('lua');
    expect(decode).toHaveBeenCalledTimes(2);
    expect(ctx.sounding).toHaveLength(1);
  });

  it('comes up ducked when it starts in the middle of another sound', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();
    setMusic(asContext(ctx), track('lua'), true, decode);

    duckMusic(asContext(ctx), 4); // an animal calls while the loop still loads
    await arrive('lua');

    const [duck, loop] = ctx.gains;
    expect(duck.gain.events).toEqual([
      ['cancel', 10],
      ['target', MUSIC_DUCKED, 10, expect.any(Number)],
      ['target', 1, 14, expect.any(Number)],
    ]);
    expect(loop.connectedTo).toEqual([duck]);
    expect(ctx.sounding).toHaveLength(1);
  });

  it('stays down under a long sound when a short one plays inside it', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();
    setMusic(asContext(ctx), track('lua'), true, decode);
    await arrive('lua');

    duckMusic(asContext(ctx), 4); // an animal, until 14
    ctx.currentTime += 0.5;
    duckMusic(asContext(ctx), 0.6); // a beep inside it
    expect(ctx.gains[0].gain.events.at(-1)).toEqual([
      'target',
      1,
      14,
      expect.any(Number),
    ]);

    ctx.currentTime += 5;
    duckMusic(asContext(ctx), 1); // long after: a release of its own
    expect(ctx.gains[0].gain.events.at(-1)).toEqual([
      'target',
      1,
      16.5,
      expect.any(Number),
    ]);
  });

  it('ducks under another sound and comes back', async () => {
    const ctx = new FakeContext();
    const { decode, arrive } = slowDecoder();

    duckMusic(asContext(ctx), 1); // music never asked for here: nothing to do
    expect(ctx.gains).toHaveLength(0);

    setMusic(asContext(ctx), track('lua'), true, decode);
    await arrive('lua');
    duckMusic(asContext(ctx), 3);

    const duck = ctx.gains[0];
    expect(duck.connectedTo).toEqual([ctx.destination]);
    expect(duck.gain.events).toEqual([
      ['cancel', 10],
      ['target', MUSIC_DUCKED, 10, expect.any(Number)],
      ['target', 1, 13, expect.any(Number)],
    ]);
  });
});
