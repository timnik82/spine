"""Turn anim/superhomem.svg into the namespaced asset the app inlines.

Run from this folder, after anim/rig.py:  python3 export_player.py
The app injects the SVG into the page, so its class names, keyframes and ids
must not collide with anything else there.
"""
import re

OUT = '../../src/assets/football/super-homem.svg'
s = open('anim/superhomem.svg').read()
a, b = s.index('<style>'), s.index('</style>')
css, body = s[a:b], s[b:]

# The player is the instruction, so he keeps moving under reduced motion.
css = re.sub(r'@media\(prefers-reduced-motion:reduce\)\{\*\{animation:none!important\}\}', '', css)
for n in ('arma', 'armb', 'handa', 'handb', 'thigha', 'thighb', 'shina', 'shinb', 'sda', 'sdb', 'head', 'eye'):
    css = re.sub(rf'(@keyframes |animation-name:){n}\b', rf'\1fb-{n}', css)
parts = ('arm', 'hand', 'thigh', 'shin', 'head', 'eye', 'sd')
for n in parts:
    css = re.sub(rf'\.{n}\b', f'.fb-{n}', css)
body = re.sub(r'class="([^"]*)"', lambda m: 'class="' + ' '.join('fb-' + x if x in parts else x for x in m[1].split()) + '"', body)
s = s[:a] + css + body
for i in ('shorts', 'thigh', 'shin', 'farm'):
    s = re.sub(rf'(id="|#){i}(c?)(?=["\)])', rf'\1cs-{i}\2', s)
s = s.replace('viewBox="0 0 1024 1024"', 'viewBox="8 238 1010 650"', 1)
open(OUT, 'w').write(s + '\n')
