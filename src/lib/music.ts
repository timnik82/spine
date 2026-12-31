/**
 * The music of the football worlds: one loop at a time, under everything else.
 *
 * The caller says what it wants (`setMusic`) and this module brings what is
 * playing into line with it whenever something changes: the wish itself, the
 * audio context waking up, a file finishing its download, a source ending on
 * its own. Nothing here waits for one particular event to arrive, so a missed
 * one costs a late start and never a stuck silence or a second copy.
 *
 * It owns no audio context. `sounds.ts` passes its own in, which keeps the two
 * modules from importing each other.
 */

export interface MusicTrack {
  id: string;
  /** Passed back to `decode`. */
  file: string;
  /** Length of the loop inside the file. */
  loopSeconds: number;
  /** How much of the loop the file repeats before and after it. */
  padSeconds: number;
}

export type MusicDecoder = (
  ctx: AudioContext,
  file: string
) => Promise<AudioBuffer | null>;

/** Quiet enough to sit under the countdown beeps and the animals. */
export const MUSIC_VOLUME = 0.3;
/** What is left of the music while something else has to be heard. */
export const MUSIC_DUCKED = 0.35;
export const MUSIC_FADE_IN_SEC = 0.8;
export const MUSIC_FADE_OUT_SEC = 0.35;

interface Playing {
  id: string;
  source: AudioBufferSourceNode;
  gain: GainNode;
  loopSeconds: number;
  /** Context time at which the source started. */
  startedAt: number;
  /** Where in the loop it started. */
  from: number;
}

let wanted: { track: MusicTrack; playing: boolean } | null = null;
let decode: MusicDecoder | null = null;
/** The context the nodes below belong to. */
let graphContext: AudioContext | null = null;
let duckGain: GainNode | null = null;
let current: Playing | null = null;
/** Loops on their way out: told to stop, not yet silent. */
const retiring = new Set<Playing>();
/** One decoded loop at a time: each is several megabytes of samples. */
let cached: { id: string; buffer: AudioBuffer } | null = null;
/** The download under way. An object, so that two for the same world differ. */
let loading: { id: string } | null = null;
/**
 * Context time until which each kind of sound needs the music down. Kept
 * apart, so that cutting one sound short cannot uncover another.
 */
const duckUntil = new Map<string, number>();
/** Where a paused loop goes on from. */
let resumeAt: { id: string; seconds: number } | null = null;

function isRunning(ctx: AudioContext) {
  return ctx.state === 'running';
}

function position(ctx: AudioContext, playing: Playing) {
  const elapsed = Math.max(0, ctx.currentTime - playing.startedAt);
  return (playing.from + elapsed) % playing.loopSeconds;
}

function silence(ctx: AudioContext, playing: Playing) {
  const { source, gain } = playing;
  const release = () => {
    retiring.delete(playing);
    try {
      source.disconnect();
      gain.disconnect();
    } catch {
      // Already disconnected.
    }
  };
  try {
    if (!isRunning(ctx)) {
      // A fade is scheduled in context time, which stands still for now. Left
      // to run, it would be heard when the context wakes up.
      source.stop();
      release();
      return;
    }
    const now = ctx.currentTime;
    // Worked out rather than read back: WebKit has reported the last value
    // set on a param instead of the one a ramp has reached.
    const reached =
      MUSIC_VOLUME * Math.min(1, (now - playing.startedAt) / MUSIC_FADE_IN_SEC);
    gain.gain.cancelScheduledValues(now);
    gain.gain.setValueAtTime(reached, now);
    gain.gain.linearRampToValueAtTime(0, now + MUSIC_FADE_OUT_SEC);
    source.addEventListener('ended', release);
    source.stop(now + MUSIC_FADE_OUT_SEC + 0.05);
    retiring.add(playing);
  } catch {
    release();
  }
}

/** The gain every loop passes through on its way out, made on first need. */
function duckNode(ctx: AudioContext) {
  if (!duckGain) {
    duckGain = ctx.createGain();
    duckGain.connect(ctx.destination);
  }
  return duckGain;
}

function start(ctx: AudioContext, track: MusicTrack, buffer: AudioBuffer) {
  try {
    const out = duckNode(ctx);
    const now = ctx.currentTime;
    const gain = ctx.createGain();
    gain.gain.setValueAtTime(0, now);
    gain.gain.linearRampToValueAtTime(MUSIC_VOLUME, now + MUSIC_FADE_IN_SEC);

    const source = ctx.createBufferSource();
    source.buffer = buffer;
    source.loop = true;
    // The window starts where the loop itself does, on its downbeat. A decoder
    // that puts silence in front only moves it back into the repeated stretch
    // before the loop, and the stretch after the loop covers the other end.
    // A file shorter than expected loops whole.
    const windowStart = Math.min(
      track.padSeconds,
      Math.max(0, buffer.duration - track.loopSeconds)
    );
    const fits = buffer.duration >= windowStart + track.loopSeconds;
    const loopSeconds = fits ? track.loopSeconds : buffer.duration;
    if (fits) {
      source.loopStart = windowStart;
      source.loopEnd = windowStart + track.loopSeconds;
    }
    const from =
      resumeAt?.id === track.id ? resumeAt.seconds % loopSeconds : 0;

    source.connect(gain);
    gain.connect(out);
    source.start(0, (fits ? windowStart : 0) + from);

    const playing: Playing = {
      id: track.id,
      source,
      gain,
      loopSeconds,
      startedAt: now,
      from,
    };
    // A looping source only ends when something outside stops it. If that was
    // not us, the music is gone and has to be started again.
    source.addEventListener('ended', () => {
      if (current !== playing) return;
      current = null;
      reconcile(ctx);
    });
    current = playing;
    resumeAt = null;
  } catch {
    // A closed context or a refused node: the next change tries again.
  }
}

function load(ctx: AudioContext, track: MusicTrack) {
  if (loading?.id === track.id || !decode) return;
  const request = { id: track.id };
  loading = request;
  const done = (buffer: AudioBuffer | null) => {
    // Overtaken by another world, by a new context, or by a later download
    // of the same world: only the newest one may report.
    if (loading !== request) return;
    loading = null;
    if (!buffer || ctx !== graphContext || wanted?.track.id !== track.id) return;
    cached = { id: track.id, buffer };
    reconcile(ctx);
  };
  decode(ctx, track.file).then(done, () => done(null));
}

function reconcile(ctx: AudioContext) {
  if (ctx !== graphContext) {
    // Nodes and buffers die with the context they were made in.
    graphContext = ctx;
    duckGain = null;
    duckUntil.clear();
    retiring.clear();
    current = null;
    cached = null;
    loading = null;
    ctx.addEventListener('statechange', () => {
      if (ctx === graphContext) reconcile(ctx);
    });
  }

  // A fade runs on context time. If the context stops half-way through one,
  // the rest of it would be heard when the context wakes: cut it instead.
  if (!isRunning(ctx)) {
    for (const playing of [...retiring]) {
      retiring.delete(playing);
      try {
        playing.source.stop();
        playing.source.disconnect();
        playing.gain.disconnect();
      } catch {
        // Already stopped.
      }
    }
  }

  const want = wanted;
  if (current && (want?.track.id !== current.id || !want.playing)) {
    resumeAt =
      want?.track.id === current.id
        ? { id: current.id, seconds: position(ctx, current) }
        : null;
    silence(ctx, current);
    current = null;
  }
  if (!want) {
    // Nothing wanted: the samples go too. They are megabytes, and the screens
    // without a world can last a long time.
    resumeAt = null;
    cached = null;
    return;
  }
  if (resumeAt && resumeAt.id !== want.track.id) resumeAt = null;

  // Fetched as soon as it is wanted, so that it is ready when it has to play.
  if (cached?.id !== want.track.id) {
    load(ctx, want.track);
    return;
  }
  if (!want.playing || current || !isRunning(ctx)) return;
  start(ctx, want.track, cached.buffer);
}

/**
 * Says which loop should be heard. `playing: false` keeps it loaded and
 * remembers where it stopped; `null` lets it go.
 */
export function setMusic(
  ctx: AudioContext,
  track: MusicTrack | null,
  playing: boolean,
  decoder: MusicDecoder
) {
  decode = decoder;
  wanted = track ? { track, playing } : null;
  reconcile(ctx);
}

/** Brings the duck into line with the sounds that still need it. */
function scheduleDuck(ctx: AudioContext) {
  try {
    const now = ctx.currentTime;
    const level = duckNode(ctx).gain;
    const until = Math.max(now, ...duckUntil.values());
    // Only what lies ahead is dropped, so a duck already under way carries on
    // without a bump.
    level.cancelScheduledValues(now);
    if (until > now) level.setTargetAtTime(MUSIC_DUCKED, now, 0.02);
    level.setTargetAtTime(1, until, 0.2);
  } catch {
    // The music simply stays as loud as it was.
  }
}

/**
 * Pulls the music down for `seconds`, for something that must be heard.
 * `sound` names the kind of thing it is; a later call for the same kind only
 * ever moves its release later, so a short sound inside a long one cannot let
 * the music back up early.
 */
export function duckMusic(ctx: AudioContext, seconds: number, sound = 'sound') {
  if (ctx !== graphContext) return;
  // Kept even while nothing plays: a loop that starts or comes back from a
  // pause in the middle of the sound has to come up ducked.
  const until = ctx.currentTime + seconds;
  duckUntil.set(sound, Math.max(duckUntil.get(sound) ?? 0, until));
  scheduleDuck(ctx);
}

/**
 * Says that a sound of this kind was cut short. The music comes back at once,
 * unless another kind still needs it down.
 */
export function endMusicDuck(ctx: AudioContext, sound = 'sound') {
  if (ctx !== graphContext || !duckUntil.delete(sound)) return;
  scheduleDuck(ctx);
}

/** For tests: forget everything, as after a page load. */
export function resetMusicForTests() {
  wanted = null;
  decode = null;
  graphContext = null;
  duckGain = null;
  duckUntil.clear();
  retiring.clear();
  current = null;
  cached = null;
  loading = null;
  resumeAt = null;
}
