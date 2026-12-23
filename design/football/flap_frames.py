"""Turn a video of a bird on a flat green or magenta ground into frames.

python3 flap_frames.py <in.mp4> <out.webp> [width] [min frames] [max frames] [first-last] [mirror]

Finds the stretch of the video that loops best (or takes first-last as given), cuts the bird out of it, keeps
its body in one place and stacks the frames in a column, as MovingAnimal
expects them. Needs ffmpeg, numpy, scipy and Pillow.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage as nd

args = sys.argv[1:]
mirror = 'mirror' in args
chosen = next((a for a in args[2:] if '-' in a), None)
sizes = [int(a) for a in args[2:] if a.isdigit()]
src, out = args[:2]
W, LOW, HIGH = sizes + [420, 9, 30][len(sizes):]

with tempfile.TemporaryDirectory() as folder:
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', src, f'{folder}/%04d.png'], check=True)
    video = [np.asarray(Image.open(p).convert('RGB'), float) for p in sorted(Path(folder).glob('*.png'))]


def cut(a):
    edge = np.concatenate([a[:16].reshape(-1, 3), a[-16:].reshape(-1, 3)])
    key = np.median(edge, axis=0)
    green = key[1] > key[0]
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    excess = g - np.maximum(r, b) if green else np.minimum(r, b) - g
    full = key[1] - max(key[0], key[2]) if green else min(key[0], key[2]) - key[1]
    alpha = 1 - np.clip((excess / full - .1) / .6, 0, 1)
    label, n = nd.label(alpha > .5)
    size = nd.sum(np.ones_like(alpha), label, range(1, n + 1))
    alpha *= nd.binary_dilation(label == 1 + int(np.argmax(size)), iterations=3)
    # A wing tip that leaves the picture fades out instead of ending in a line.
    h, w = alpha.shape
    side = np.minimum(np.arange(w), w - 1 - np.arange(w))[None]
    rim = np.minimum(np.minimum(np.arange(h), h - 1 - np.arange(h))[:, None], side)
    alpha *= np.clip(rim / 26, 0, 1)
    c = a.copy()
    if green:
        # None of these animals is green, so all of it comes from the ground.
        c[..., 1] = np.minimum(g, np.maximum(r, b))
    else:
        spill = np.clip(np.minimum(r, b) - g, 0, None) * (alpha < .98)
        c[..., 0] -= spill
        c[..., 2] -= spill
    return np.dstack([c, alpha * 255])


birds = [cut(a) for a in video]
small = np.array([nd.zoom(b[..., 3] / 255, .12, order=1) for b in birds])
N = len(birds)
best = min(
    ((np.abs(small[i] - small[j]).mean() + np.abs(small[i + 1] - small[(j + 1) % N]).mean(), i, j)
     for i in range(1, N - LOW) for j in range(i + LOW, min(N - 1, i + HIGH + 1))),
    key=lambda v: v[0] / (np.abs(small[v[1]:v[2]] - small[v[1]]).mean() + 1e-3))
_, first, last = best
if chosen:
    first, last = (int(v) for v in chosen.split('-'))
loop = birds[first:last]
print('frames', N, 'loop', first, last, 'seam %.4f' % best[0])

mask = np.max([b[..., 3] for b in loop], axis=0) > 12
ys, xs = np.where(mask)
pad = 8
y0, y1, x0, x1 = max(ys.min() - pad, 0), ys.max() + pad, max(xs.min() - pad, 0), xs.max() + pad
frames = []
for b in loop:
    im = Image.fromarray(b[y0:y1, x0:x1].clip(0, 255).astype('uint8'))
    if mirror:
        im = ImageOps.mirror(im)
    frames.append(im.resize((W, round(im.height * W / im.width)), Image.LANCZOS))
H = frames[0].height
sheet = Image.new('RGBA', (W, H * len(frames)))
for k, im in enumerate(frames):
    sheet.paste(im, (0, k * H))
sheet.save(out, quality=74, alpha_quality=85, method=6)
print(out, 'frame', (W, H), 'frames', len(frames))
