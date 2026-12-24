"""Cut a still whale into joints that the browser turns: a smooth, slow beat.

python3 swim_joints.py <in.webp> <out.webp> <out.ts> <name> [width]

The picture must face right. Needs numpy, scipy and Pillow. The wave is the one
of `swim_frames.py`, a rise and fall that grows towards the tail and travels
along the body. Between two pieces it is one sine, so each joint needs only how
far it turns and when.
"""
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d

src, out, ts, name = sys.argv[1:5]
W = int(sys.argv[5]) if len(sys.argv) > 5 else 600
WAVES, ROOT = .7, (.3, .42)                  # the chest, which carries the rest
TAIL, HEAD, OVER = 13, 3, .008
k = 2 * np.pi * WAVES
reach, slope = lambda s: .012 + .1 * s ** 2, lambda s: .2 * s

im = Image.open(src).convert('RGBA')
im = im.resize((round(W / 1.12), round(im.height * W / 1.12 / im.width)), Image.LANCZOS)
w, h = im.size
H = round(h * 1.3)
left, top = round((W - w) * .8), (H - h) // 2
sheet = Image.new('RGBA', (W, H))
sheet.paste(im, (left, top))
sheet.save(out, quality=84, alpha_quality=92, method=6)

alpha = np.asarray(im)[..., 3] > 90
rows = np.where(alpha.any(0), [np.median(np.where(c)[0]) if c.any() else 0 for c in alpha.T], np.nan)
good = ~np.isnan(rows)
rows = gaussian_filter1d(np.interp(np.arange(w), np.where(good)[0], rows[good]), w * .05)
px = lambda s: left + (1 - s) * w            # 0 nose on the right, 1 tail
origin = lambda s: f'{px(s) / W * 100:.4g}% {(top + rows[int(np.clip((1 - s) * w, 0, w - 1))]) / H * 100:.4g}%'
turn = lambda s: -(slope(s) - 1j * k * reach(s)) * np.exp(-1j * k * s)
start = lambda z: round(-((np.angle(z) / 2 / np.pi + .25) % 1), 4)


def piece(a, b, at, z):
    """The body from s = a (towards the nose) to b, turning about `at`."""
    lo, hi = (0 if b >= 1 else px(b + OVER)), (W if a <= 0 else px(a - OVER))
    return (f"{{ origin: '{origin(at)}', turn: {np.degrees(abs(z)):.4g}, start: {start(z):g}, "
            f"clip: 'inset(0 {100 - hi / W * 100:.4g}% 0 {lo / W * 100:.4g}%)' }}")


mid = sum(ROOT) / 2
lines = [f"  root: {piece(*ROOT, mid, turn(mid))},"]
for label, cuts in (('tail', np.linspace(ROOT[1], 1, TAIL + 1)), ('head', np.linspace(ROOT[0], 0, HEAD + 1))):
    before, o = turn(mid), []
    for a, b in zip(cuts[:-1], cuts[1:]):
        now = turn((a + b) / 2)
        o.append(f'    {piece(min(a, b), max(a, b), a, now - before)},')
        before = now
    lines += [f'  {label}: [', *o, '  ],']
rise = reach(mid) * np.exp(-1j * k * mid)
open(ts, 'w').write(f"""import type {{ JointedBody }} from '@/components/JointedAnimal';

// Written by design/football/swim_joints.py.
export const {name}: JointedBody = {{
  aspect: {W} / {H},
  rise: {abs(rise) * w / H * 100:.4g},
  riseStart: {start(rise):g},
""" + '\n'.join(lines) + '\n};\n')
print(out, (W, H))
