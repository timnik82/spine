"""Animated "Ponte" (bridge), side view: python3 anim/ponte.py (from design/football).

Head, near arm and hand come from comic/superhomem.svg, so he is the same boy.
Shoulders, head, arms and feet never move. The trunk is three segments (chest from
the shoulder, then waist, then pelvis); the pelvis runs ahead of the waist and the waist
ahead of the chest, so the back peels off the mat and is laid down again vertebra by vertebra. The legs follow by two-bone
inverse kinematics from the moving hip to the planted ankle.
"""
import re
from math import acos, asin, atan2, cos, degrees, hypot, radians, sin

SRC = open('comic/superhomem.svg').read()
OUT = '../../src/assets/football/ponte.svg'
INK, SH = '#17121c', '#1c0a3a'
SKIN, SHIRT, WHITE, SHORTS = 'var(--skin,#eeb48c)', 'var(--shirt,#d7263d)', 'var(--shirt2,#fff)', 'var(--shorts,#1d2a5b)'

# ---------------------------------------------------------------- skeleton
GROUND = 844                  # contact line of the body on the mat
S = (600, GROUND - 50)        # shoulder joint (fixed)
CHEST, WAIST, PELVIS = 56.8, 38.2, 91   # shoulder to ribs, ribs to waist, waist to hip
TRUNK = CHEST + WAIST + PELVIS
THIGH, SHIN, FOOT = 185, 170, 35   # hip-knee, knee-ankle, ankle height
HIP_REST = 60                 # hip height when lying
FAR = (17, -17)               # offset of the far side (depth)
A0 = degrees(asin((HIP_REST - 50) / TRUNK))
# top: shoulder, hip and knee on one line, shin vertical
A1 = degrees(asin((FOOT + SHIN - 50) / (TRUNK + THIGH)))
ANKLE = (S[0] - (TRUNK + THIGH) * cos(radians(A1)), GROUND - FOOT)


def pose(s):
    """s: 0 lying ... 1 bridge -> (position, angle) of every moving part."""
    a = A0 + (A1 - A0) * s ** 1.55
    b = A0 + (A1 - A0) * (1 - (1 - s) ** 1.55)
    c = (a + b) / 2
    back = lambda p, n, r: (p[0] - n * cos(radians(r)), p[1] - n * sin(radians(r)))
    w = back(S, CHEST, a)
    m = back(w, WAIST, c)
    h = back(m, PELVIS, b)
    dx, dy = ANKLE[0] - h[0], ANKLE[1] - h[1]
    d = hypot(dx, dy)
    t = degrees(atan2(dy, dx) + acos((THIGH ** 2 + d * d - SHIN ** 2) / (2 * THIGH * d))) % 360
    k = (h[0] + THIGH * cos(radians(t)), h[1] + THIGH * sin(radians(t)))
    return {'chest': (S, a), 'waist': (w, c), 'pelvis': (m, b), 'thigh': (h, t),
            'shin': (k, degrees(atan2(ANKLE[1] - k[1], ANKLE[0] - k[0])) % 360)}


N = 14
UP, DOWN = (5, 32), (57, 88)
STEPS = []
for i in range(N + 1):
    u = i / N
    p = (UP[0] + (UP[1] - UP[0]) * u, DOWN[1] - (DOWN[1] - DOWN[0]) * u)
    at = ','.join(f'{x:.2f}'.rstrip('0').rstrip('.') + '%' for x in p)
    if i == 0:
        at = '0%,' + at + ',100%'
    STEPS.append((at, u * u * (3 - 2 * u)))


def frames(name, f):
    return f'@keyframes fb-{name}{{' + ''.join(f'{at}{{transform:{f(pose(s), s)}}}' for at, s in STEPS) + '}'


def move(p, r):
    return f'translate({p[0]:.2f}px,{p[1]:.2f}px) rotate({r:.2f}deg)'


CSS = '\n'.join([
    '.fb-chest,.fb-waist,.fb-pelvis,.fb-thigh,.fb-shin,.fb-shade,.fb-eye{animation:8s linear infinite;transform-origin:0 0}',
    ''.join(f'.fb-{n}{{animation-name:fb-{n}}}' for n in ('chest', 'waist', 'pelvis', 'thigh', 'shin', 'shade', 'eye')),
    frames('chest', lambda p, s: f'rotate({p["chest"][1]:.2f}deg)'),
    *(frames(n, lambda p, s, n=n: move(*p[n])) for n in ('waist', 'pelvis', 'thigh', 'shin')),
    frames('shade', lambda p, s: f'scale({1 - .3 * s:.3f})'),
    '@keyframes fb-eye{0%,20%,23%,46%,49%,94%,97%,100%{transform:scaleY(1)}21%,22%,47%,48%,95%,96%{transform:scaleY(.08)}}',
])

# ---------------------------------------------------------------- parts
SHAPES = {
    # bone along +x, front of the leg on +y
    'shorts': 'M0,-60 C50,-60 100,-52 138,-45 C145,-16 146,20 140,49 C98,58 50,63 0,62 C-34,62 -60,34 -60,0 C-60,-34 -34,-60 0,-60Z',
    # the far one is slim at the hip, so that it stays behind the belly
    'shorts-far': 'M0,-60 C50,-60 100,-52 138,-45 C145,-16 146,20 140,49 C118,48 92,43 70,35 C40,22 -30,0 -40,-20Z',
    'thigh': 'M90,-37 C130,-36 160,-31 185,-30 A30 30 0 0 1 185,30 C160,33 130,38 90,41Z',
    'shin': 'M0,-30 C40,-36 90,-32 170,-20 A21 21 0 0 1 170,21 C110,25 40,31 0,30 A30 30 0 0 1 0,-30Z',
    # ankle joint at 0,0, toes to the left, sole at y=35
    'foot': 'M21,-6 C22,8 30,16 29,25 C28,34 18,35 6,35 C-8,34 -20,31 -34,33 C-48,35 -62,35 -72,35 C-84,35 -87,24 -79,19 C-60,13 -42,3 -20,-8Z',
    # shoulder joint at 0,0, hips to the left
    'chest': 'M-57.300,-61.800 C-36,-62.500 -14,-63 8,-60 C24,-57 34,-54 40,-48 C50,-32 55,-8 50,17 C44,38 24,49 0,49 C-20,49.500 -40,50.500 -57.300,51.500Z',
    # joint with the chest at 0,0
    'waist': 'M-38.700,-61 L0,-61.800 A57 57 0 0 1 0,51.500 L-38.700,54Z',
    # waist joint at 0,0, over the waistband
    'pelvis': 'M0,-61 C-34,-61 -66,-63 -96,-64 C-104,-26 -106,22 -100,61 C-66,60 -34,56 0,54 A57.500 57.500 0 0 0 0,-61Z',
    'neck': 'M14,-46 C44,-46 66,-48 104,-52 L128,-20 L122,12 C92,16 62,30 40,44 L10,44Z',
}
P = 'comic-superhomem-'


def between(a, b, start=SRC.index('</defs>')):
    i = SRC.index(a, start)
    return SRC[i:SRC.index(b, i)]


def source_def(name):
    return between(f'<path id="{P}{name}"', '\n', 0) + between(f'<clipPath id="{P}{name}-clip"', '\n', 0)


def T(x, y, inner, extra=''):
    return f'<g transform="translate({x} {y}){extra}">{inner}</g>'


def ink(n):
    # the heavier side of the line is below on the right, whichever way the part is turned
    turned = {'thigh': '-1.7 -.7', 'shorts': '-1.7 -.7', 'shorts-far': '-1.7 -.7', 'shin': '1.5 -1'}.get(n, '1 1.5')
    return f'<use href="#ponte-{n}" transform="translate({turned})" fill="{INK}" stroke="{INK}" stroke-width="8"/>'


def fill(n, c):
    return f'<use href="#ponte-{n}" style="fill:{c}"/>'


def clip(n, inner):
    return f'<g clip-path="url(#ponte-{n}-clip)">{inner}</g>'


def dark(d, o=.27):
    return f'<path d="{d}" fill="{SH}" fill-opacity="{o}"/>'


def dots(d, o=.3):
    return f'<path d="{d}" fill="url(#ponte-dots)" fill-opacity="{o}"/>'


def light(d, o=.4):
    return f'<path d="{d}" fill="#fff" fill-opacity="{o}"/>'


def line(d, w=3):
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}"/>'


def band(d, w):
    return f'<path d="{d}" style="fill:none;stroke:{WHITE}" stroke-width="{w}" stroke-linecap="butt"/>'


def mv(n, inner):
    return f'<g class="fb-{n}">{inner}</g>'


def leg(far):
    sh = 'shorts-far' if far else 'shorts'
    shade = lambda n: clip(n, dark('M-90,-90 H300 V90 H-90Z', .2)) if far else ''
    foot = T(f'{ANKLE[0]:.2f}', f'{ANKLE[1]}', '%s')
    out = mv('thigh', ink('thigh')) + mv('shin', ink('shin')) + foot % ink('foot')
    out += mv('thigh', fill('thigh', SKIN) + clip('thigh', dark('M80,-50 H220 V-14 C180,-10 140,-14 80,-12Z', .26) + dark('M80,-60 H152 L158,60 H80Z')) + shade('thigh'))
    out += foot % (fill('foot', SKIN) + clip('foot', dark('M40,-20 L12,-4 C14,14 4,22 -24,24 C-50,27 -70,27 -95,29 V45 H40Z', .26)
                                              + light('M-24,0 C-40,9 -54,15 -66,19 C-52,20 -36,14 -24,6Z')) + shade('foot'))
    out += mv('shin', fill('shin', SKIN) + clip('shin', dark('M-40,-50 H200 V-7 C120,-8 60,-14 24,-12 C6,-12 -10,-14 -34,-6Z', .26)
                                                 + light('M34,20 C70,20 110,16 140,13 C110,8 66,8 34,20Z')) + shade('shin')
              + ('' if far else line('M-2,19 Q6,13 15,16')))
    # toes and ankle bone over both fills
    out += foot % line('M-83,28 Q-76,24 -69,26' + ('' if far else ' M7,4 Q13,8 9,14'))
    out += mv('thigh', ink(sh) + fill(sh, SHORTS) + clip(sh,
              band('M138,-46 C145,-16 146,20 140,50', 16) + ('' if far else band('M-20,2 C50,4 100,4 146,3', 10))
              + dark('M-70,-70 H160 V-22 C90,-30 40,-26 0,-22 L-70,-6Z', .3) + ('' if far else light('M30,54 L124,43 V35 L30,45Z', .22))) + shade(sh))
    return out if not far else T(*FAR, out)


# arm and hand of the four-point drawing, laid along the body with the palm on the mat
hand = between('<g fill="none" stroke="#17121c"><path d="M146,572', f'<use href="#{P}arm-far" transform')
hi, hs = hand.index('<g style='), hand.index('<path d="M108,584')
SHAPES['arm'] = 'M-20,-24 C-65,-26 -130,-13 -204,-16 A15 15 0 0 0 -204,15 C-145,20 -85,24 -20,22Z'
# that hand shows its thumb on the viewer's side, right for the far arm; on the near one the
# palm-down thumb lies behind, next to the hip, and the little finger is the closest
PALM = 'M6,-13 C-10,-15 -30,-14 -42,-8 C-52,2 -46,17 -20,17 C-10,17 -2,14 6,10Z'
THUMB, FINGERS = 'M-14,-7 L-46,-14 L-58,-12', 'M-36,-5 L-86,1 L-101,5 M-36,4 L-92,10 M-28,11 L-76,14'


def near_hand(part):
    if part == 'ink':
        return (f'<g fill="none" stroke="{INK}" stroke-width="19.500"><path d="{THUMB}"/><path d="{FINGERS}"/>'
                f'<path d="{PALM}" fill="{INK}" stroke-width="9"/></g>')
    skin = lambda d: f'<path d="{d}" style="fill:none;stroke:{SKIN}" stroke-width="11"/>'
    return (skin(THUMB) + skin(FINGERS) + f'<path d="{PALM}" style="fill:{SKIN}"/>'
            + dark('M6,2.600 C-12,5 -28,8 -44,10 C-40,16 -30,17 -20,17 C-10,17 -2,14 6,10Z', .26)
            + line('M-48,-.500 L-88,5 M-46,7.500 L-78,9.500 M-46,-7 C-40,-10 -34,-11 -27,-10', 2.6))


sleeve = between(f'<use href="#{P}sleeve-near"', f'<g id="{P}head"').rstrip()[:-4]
ARM_GROUND, ARM_S = GROUND + 13, (601, 800)


def arm(far):
    k = .97
    drop = (GROUND + FAR[1] + 1 - (S[1] + FAR[1]) if far else ARM_GROUND - ARM_S[1]) - 20 * k
    r = degrees(asin(drop / (204 * k)))
    wrist = lambda x: T(-204, 0, T(-141, -587, x), f' rotate({r:.2f})')
    sl = '<g transform="rotate(90)">' + T(-402, -592, sleeve) + '</g>'
    dim = clip('arm', dark('M-240,-40 H0 V40 H-240Z', .2)) if far else ''
    held = lambda x: T(-204, 0, x, f' rotate({r:.2f})')
    x = (ink('arm') + (wrist(hand[:hi]) if far else held(near_hand('ink'))) + fill('arm', SKIN)
         + clip('arm', dark('M-222,4 H-204 C-140,8 -80,10 -20,6 V40 H-222Z', .26) + dark('M-86,-30 H-20 V40 H-86Z', .28)) + dim
         + (wrist(hand[hi:] + dark('M146,570 C126,568 108,569 98,571 L52,570.500 L38,572.500 L33,576 V582 L40,585 L56,593 L82,607 L122,605 L146,604Z', .2))
            if far else held(near_hand('fill'))) + sl)
    x0, y0 = (S[0] + FAR[0], S[1] + FAR[1]) if far else ARM_S
    return T(x0, y0, x, f' rotate({-r:.2f}) scale({k})')


# trunk: one ink silhouette, the chest closes over the round end of the pelvis segment
chest = T(*S, '%s')
FONT = "font-family:'Arial Black',Arial,sans-serif;font-weight:900;paint-order:stroke"
# the dot columns are 6.4 apart; shifted so that every joint falls between two of them
speckle = lambda x, d: T(x + 2.7, 0, dots(d))
trunk = (mv('pelvis', ink('pelvis')) + mv('waist', ink('waist')) + chest % mv('chest', ink('chest'))
         + mv('pelvis', fill('pelvis', SHIRT) + clip('pelvis', dark('M-120,30 C-80,28 -40,26 0,24.500 L70,24 V80 H-120Z') + speckle(0, 'M-120,8 C-80,8 -40,6 0,4 V60 H-120Z')
             + dark('M-110,-70 L-80,-70 C-92,-30 -92,20 -84,70 H-110Z', .2) + light('M4,-54 C-30,-54 -56,-56 -78,-57 L-78,-49 C-56,-48 -30,-46 4,-46Z'))
             + line('M-84,-60 Q-76,-44 -82,-30'))
         + mv('waist', fill('waist', SHIRT) + clip('waist', dark('M-60,24.500 L0,22.500 H60 V80 H-60Z') + speckle(-WAIST, 'M-9,4 H90 V60 H-9Z')
             + light('M-50,-54 L10,-54.600 V-46.600 L-50,-46Z')))
         + chest % mv('chest', fill('chest', SHIRT) + clip('chest', dark('M-70,23 C-36,21 0,20 70,8 V80 H-70Z') + speckle(-CHEST, 'M-9,4 C20,4 60,0 120,-12 V60 H-9Z')
             + light('M-70,-54.600 C-40,-55 -20,-55 2,-53 L0,-46 C-20,-47.500 -40,-47 -70,-46.600Z'))
             + f'<path d="M40,-48 C50,-32 55,-8 50,17" fill="none" stroke="{INK}" stroke-width="16"/>' + band('M40,-48 C50,-32 55,-8 50,17', 8.5))
         + mv('pelvis', f'<text class="kit-number" x="-42" y="9" font-size="64" stroke-width="11" stroke="{INK}" fill="#fff" text-anchor="middle" style="{FONT}">10</text>'))

head = between(f'<g id="{P}head"', '</svg>')
head = head[head.index('>') + 1:].rstrip()[:-4]
# blink: squash the eye group
head = head.replace('<g transform="translate(5 1)">', '<g transform="translate(5 7)"><g class="fb-eye"><g transform="translate(0 -6)">', 1)
i = head.index('stroke-width="2.6"/>\n</g>', head.index('fb-eye')) + len('stroke-width="2.6"/>')
head = head[:i] + '</g></g>' + head[i:]
# the locks at the back of the head are pressed flat by the mat
hair = re.sub(r'(-?\d+),(-?\d+)', lambda m: f'{round(70 + (int(m[1]) - 70) * .3) if int(m[1]) > 70 else m[1]},{m[2]}', source_def('hair'))
assert 'M90,-26 Q80,6' in head
head = head.replace('M90,-26 Q80,6', 'M77,-24 Q74,4').replace('M76,34 Q64', 'M71,34 Q62')
head = head.replace('translate(2 3)', 'translate(3.1 -1.8)')  # line weight for the turned head
head = T(S[0] + 154, S[1] - 31, head, ' rotate(87) scale(.89)')
neck = T(*S, ink('neck') + fill('neck', SKIN) + clip('neck', dark('M0,-60 H120 V-20 C90,-14 80,10 84,50 H120 V60 H0 V18 C30,14 60,16 78,8 C70,-20 80,-34 60,-60Z', .3)))

mat = between(f'<g id="{P}mat">', '<path d="M270,858')
mat_def = source_def('mat-top').replace(re.search(r' d="([^"]*)"', source_def('mat-top'))[1],
    'M212,800 H854 Q870,800 878,809 L932,862 Q938,872 926,872 H142 Q130,872 136,862 L188,809 Q198,800 212,800Z')


def shadow(x, y, rx, cls=''):
    return T(x, y, f'<ellipse{cls} rx="{rx}" ry="9" fill="{SH}"/>')


ax = round(ANKLE[0])
shadows = ('<g opacity=".3">' + shadow(ax - 10, 830, 70) + shadow(ax - 28, 848, 76) + shadow(440, 846, 110, ' class="fb-shade"')
           + shadow(420, 860, 150) + shadow(565, 848, 125) + shadow(765, 847, 100) + '</g>')
defs = between('<pattern', '\n', 0) + mat_def + hair + source_def('face') + source_def('ear') + source_def('sleeve-near')
defs += ''.join(f'<path id="ponte-{n}" d="{d}"/><clipPath id="ponte-{n}-clip"><use href="#ponte-{n}"/></clipPath>' for n, d in SHAPES.items())
body = mat + shadows + arm(True) + leg(True) + neck + leg(False) + trunk + head + arm(False)
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMax meet" viewBox="122 568 824 318" aria-hidden="true" stroke-linejoin="round" stroke-linecap="round">'
       f'<style>{CSS}</style><defs>{defs}</defs>{body}</svg>\n')
open(OUT, 'w').write(svg.replace(P, 'ponte-'))
