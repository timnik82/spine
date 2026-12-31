"""Cut a seamless loop out of a generated piece of music.

python3 music_loop.py <in.mp3> <out.mp3> [bpm] [bars] [bars to skip]

Takes a whole number of bars from a track with a steady beat, blends the half
bar after them into the half bar they start with, and writes the result with a
short stretch of the same loop repeated before and after it. The app plays a
window of exactly the loop's length from inside that file, so whatever silence
an MP3 decoder adds at either end stays outside the window and the seam cannot
click. Prints the loop's length for `src/data/worldMusic.ts`.

Defaults: 100 bpm, 20 bars, 1 bar skipped. Needs ffmpeg and numpy.
"""
import subprocess
import sys

import numpy as np

SR = 44100
PAD_SECONDS = 0.25      # the same number as MUSIC_FILE_PAD_SECONDS in the app
TARGET_RMS = 0.14       # every world as loud as the next
PEAK = 0.95

args = sys.argv[1:]
src, out = args[:2]
numbers = [float(a) for a in args[2:]]
BPM, BARS, SKIP = numbers + [100.0, 20.0, 1.0][len(numbers):]

raw = subprocess.run(
    ['ffmpeg', '-v', 'error', '-i', src, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
    capture_output=True, check=True).stdout
x = np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def onsets(hop):
    """How much louder each moment is than the one before: where notes begin."""
    n = 1024
    frames = np.lib.stride_tricks.sliding_window_view(x, n)[::hop]
    window = np.hanning(n)
    # A few thousand frames at a time: the whole spectrogram of a minute at
    # this hop would take hundreds of megabytes.
    step = 4096
    flux, last = [], None
    for i in range(0, len(frames), step):
        mag = np.log1p(np.abs(np.fft.rfft(frames[i:i + step] * window, axis=1)))
        if last is not None:
            mag = np.vstack([last, mag])
        flux.append(np.maximum(np.diff(mag, axis=0), 0).sum(axis=1))
        last = mag[-1:]
    flux = np.concatenate(flux)
    return flux - flux.mean()


# The loop's real length: the lag near the asked number of bars at which the
# music lines up best with itself. A generated "100 bpm" can be 100.04.
hop = 64
flux = onsets(hop)
asked = BARS * 4 * 60 / BPM
lags = np.arange(int((asked - 0.3) * SR / hop), int((asked + 0.3) * SR / hop) + 1)
lags = lags[lags < len(flux) - int(4 * SR / hop)]
if len(lags) == 0:
    sys.exit(f'{src}: too short for {BARS:g} bars at {BPM:g} bpm')
score = [float(np.dot(flux[:-lag], flux[lag:])) / (len(flux) - lag) for lag in lags]
loop = int(round(lags[int(np.argmax(score))] * hop))
bar = loop / BARS

# The downbeat: the offset at which a grid of bars catches the most onsets.
steps = np.arange(0, bar, 256)
grid = np.arange(int(len(x) / bar) - 1)
at = lambda offset: np.interp((offset + grid * bar) / hop, np.arange(len(flux)), flux, right=0).sum()
start = int(steps[int(np.argmax([at(s) for s in steps]))] + SKIP * bar)

fade = int(bar / 2)
if start + loop + fade > len(x):
    sys.exit(f'{src}: not enough music after the bars skipped')
piece = x[start:start + loop + fade]
t = np.linspace(0, np.pi / 2, fade)
# The blend goes first, so that the loop opens on the bar line it was cut at:
# it leaves the bars after the loop for the ones the loop starts with.
body = np.concatenate([piece[loop:] * np.cos(t) + piece[:fade] * np.sin(t), piece[fade:loop]])

body *= TARGET_RMS / np.sqrt(np.mean(body ** 2))
peak = np.abs(body).max()
if peak > PEAK:
    body *= PEAK / peak

pad = int(PAD_SECONDS * SR)
padded = np.concatenate([body[-pad:], body, body[:pad]]).astype(np.float32)
subprocess.run(
    ['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
     '-b:a', '96k', out],
    input=padded.tobytes(), check=True)

print(f'{out}: loopSeconds {loop / SR:.6f}, {60 * BARS * 4 / (loop / SR):.2f} bpm, '
      f'from {start / SR:.2f} s, peak {min(peak, PEAK):.2f}')
