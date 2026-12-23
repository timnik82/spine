"""Bend a still fish into one beat of its tail: a column of frames.

python3 swim_frames.py <fish.webp> <out.webp> [frame width]   (numpy, Pillow)
Same movement as src/lib/swimming.ts, which bends large animals live; for a
school of small fish ready frames are far cheaper.
"""
import sys
import numpy as np
from PIL import Image

FRAMES, WAVES, VIEW, DEPTH = 12, .8, np.radians(26), .6
src, out = sys.argv[1:3]
W = int(sys.argv[3]) if len(sys.argv) > 3 else 200
im = Image.open(src).convert('RGBA')
im.thumbnail((W * 2, W * 2), Image.LANCZOS)
a = np.asarray(im, float)
a[..., :3] *= a[..., 3:] / 255
h, w = a.shape[:2]
pw, ph = round(w * 1.12), round(h * 1.3) // 2 * 2
s = np.linspace(1, 0, w)  # tail on the left, nose on the right
frames = []
for k in range(FRAMES):
    y = (.012 + .15 * s ** 2) * np.sin(2 * np.pi * (k / FRAMES - s * WAVES))
    d = np.append(y[1:] - y[:-1], 0)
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
        rows = (np.arange(ph) - ph / 2) / size + h / 2
        for ch in range(4):
            f[:, i, ch] = np.interp(rows, np.arange(h), line[:, ch], left=0, right=0)
    frames.append(f)
f = np.concatenate(frames)
f[..., :3] /= np.maximum(f[..., 3:], 1) / 255
r = Image.fromarray(f.clip(0, 255).astype('uint8'))
H = round(ph * W / pw)
sheet = Image.new('RGBA', (W, H * FRAMES))
for k in range(FRAMES):
    sheet.paste(r.crop((0, ph * k, pw, ph * (k + 1))).resize((W, H), Image.LANCZOS), (0, H * k))
sheet.save(out, quality=84, method=6)
print(out, 'frame', (W, H), 'frames', FRAMES)
