"""Cut an animal out of a picture generated on a flat green or magenta ground.

python3 cutout.py <in.jpg> <out.webp> [width]   (needs numpy, scipy and Pillow)
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd

src, out = sys.argv[1:3]
width = int(sys.argv[3]) if len(sys.argv) > 3 else 900
a = np.asarray(Image.open(src).convert('RGB'), float)
key = np.median(np.concatenate([a[:40].reshape(-1, 3), a[-40:].reshape(-1, 3)]), axis=0)
green = key[1] > key[0]
r, g, b = a[..., 0], a[..., 1], a[..., 2]
# How much more of the ground colour a pixel has than a neutral one would.
excess = g - np.maximum(r, b) if green else np.minimum(r, b) - g
full = key[1] - max(key[0], key[2]) if green else min(key[0], key[2]) - key[1]
alpha = 1 - np.clip((excess / full - .08) / .74, 0, 1)
# Keep the animal itself, not specks of compression noise.
label, n = nd.label(alpha > .5)
size = nd.sum(np.ones_like(alpha), label, range(1, n + 1))
near = nd.binary_dilation(label == 1 + int(np.argmax(size)), iterations=4)
alpha *= near
# Take the spill of the ground colour out of the edges.
c = a.copy()
if green:
    c[..., 1] = np.minimum(g, np.maximum(r, b))
else:
    m = np.maximum(g, 0)
    spill = np.clip(np.minimum(r, b) - m, 0, None) * (alpha < .98)
    c[..., 0] -= spill
    c[..., 2] -= spill
rgba = np.dstack([c, alpha * 255]).clip(0, 255).astype('uint8')
ys, xs = np.where(alpha > .05)
im = Image.fromarray(rgba).crop((xs.min() - 4, ys.min() - 4, xs.max() + 5, ys.max() + 5))
im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
im.save(out, quality=82, method=6)
print(out, im.size, 'key', key)
