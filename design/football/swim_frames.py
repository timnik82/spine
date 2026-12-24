"""Bend a still swimmer into one beat of its tail: a column of frames.

python3 swim_frames.py <in.webp> <out.webp> <fish|shark|whale> [frame width]

The picture must face right. Needs numpy and Pillow. Fish and sharks bend
sideways, seen slightly from the front and from above; whales bend up and down.
"""
import sys
import numpy as np
from PIL import Image

deg = np.radians
# frames, waves along the body, reach at s (0 nose, 1 tail) in body lengths,
# camera turned to the front, camera raised, nearer is larger, light on the turn
KINDS = {
    'fish': (24, .8, lambda s: .012 + .15 * s ** 2, deg(26), 0, .6, 0),
    'shark': (40, .8, lambda s: .015 - .04 * s + .12 * s ** 2, deg(28), deg(18), .6, .8),
    'whale': (32, .7, lambda s: .012 + .1 * s ** 2, 0, deg(90), 0, .25),
}
src, out, kind = sys.argv[1:4]
W = int(sys.argv[4]) if len(sys.argv) > 4 else 200
FRAMES, WAVES, reach, VIEW, UP, DEPTH, LIGHT = KINDS[kind]
im = Image.open(src).convert('RGBA')
im.thumbnail((W * 2, W * 2), Image.LANCZOS)
a = np.asarray(im, float)
a[..., :3] *= a[..., 3:] / 255
h, w = a.shape[:2]
pw = round(w * 1.12)
ph = round(h * 1.3 + 2 * w * np.sin(UP) * reach(np.array(1.))) // 2 * 2
s = np.linspace(1, 0, w)  # tail on the left, nose on the right
frames = []
for k in range(FRAMES):
    y = reach(s) * np.sin(2 * np.pi * (k / FRAMES - s * WAVES))
    d = np.append(y[1:] - y[:-1], 0)
    if kind == 'whale':
        step = np.full(w, 1 / w)
    else:
        step = np.sqrt(np.maximum(1 / w ** 2 - d ** 2, 0)) + d * np.tan(VIEW)
    x = 1 - np.cumsum(step[::-1])[::-1] + step[-1]
    col = np.interp((np.arange(pw) - (pw - w) * .8) / w, x, np.arange(w), left=-1, right=-1)
    f = np.zeros((ph, pw, 4))
    for i, c in enumerate(col):
        if c < 0:
            continue
        c0 = int(c); t = c - c0; c1 = min(c0 + 1, w - 1)
        line = a[:, c0] * (1 - t) + a[:, c1] * t
        size = 1 + DEPTH * y[c0]
        rows = (np.arange(ph) - ph / 2 - y[c0] * np.sin(UP) * w) / size + h / 2
        light = 1 - LIGHT * d[c0] * w * .5
        for ch in range(4):
            v = np.interp(rows, np.arange(h), line[:, ch], left=0, right=0)
            f[:, i, ch] = v if ch == 3 else v * light
    frames.append(f)
f = np.concatenate(frames)
f[..., :3] /= np.maximum(f[..., 3:], 1) / 255
r = Image.fromarray(f.clip(0, 255).astype('uint8'))
H = round(ph * W / pw)
sheet = Image.new('RGBA', (W, H * FRAMES))
for k in range(FRAMES):
    sheet.paste(r.crop((0, ph * k, pw, ph * (k + 1))).resize((W, H), Image.LANCZOS), (0, H * k))
sheet.save(out, quality=72 if W > 300 else 84, alpha_quality=80, method=6)
print(out, 'frame', (W, H), 'frames', FRAMES)
