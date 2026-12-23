"""Marcha no lugar: marching on the spot, side view facing right. 2.4 s loop, two steps.

Run from design/football:  python3 anim/marcha-no-lugar.py
Head and sleeve come from comic/superhomem.svg (turned round), the slim legs follow the
measures of equilibrio-numa-perna. The legs are solved by two-bone inverse kinematics from
the bouncing hip to the ankle: a standing foot has no keyframes to slide on, and a lifted
one goes back down along the way it came up, toes first.
Limbs are drawn hanging: the bone runs along +y and +x is the front.
"""
import re
from math import acos, atan2, cos, degrees, hypot, pi, radians, sin

SRC = open('comic/superhomem.svg').read()
OUT = '../../src/assets/football/marcha-no-lugar.svg'
ID, P, C = 'marcha-no-lugar-', 'comic-superhomem-', 'fb-mar-'
INK, SH = '#17121c', '#1c0a3a'
SKIN, SHIRT, WHITE, SHORTS = 'var(--skin,#eeb48c)', 'var(--shirt,#d7263d)', 'var(--shirt2,#fff)', 'var(--shorts,#1d2a5b)'

# ---------------------------------------------------------------- skeleton
THIGH, SHIN, UPPER, FORE = 159, 161, 106, 98
ANKLE = (498, 900)                      # standing, near side; the sole is 36 lower
HIP = (500, ANKLE[1] - 319.2)           # at the top of the bounce
SHOULDER, SKULL = (496, 372), (505, 262)
FAR = (13, -13)                         # depth: the far leg stands further back on the mat
BOUNCE = 3.5
TOE = (70, 36)                          # the foot rolls over this point
FRAMES = 40


def ease(u):
    u = min(1, max(0, u))
    return u * u * u * (10 - 15 * u + 6 * u * u)


def bounce(t):
    """Highest while one leg carries him, lowest when both feet are down."""
    return BOUNCE * (1 + cos(4 * pi * t)) / 2


def lift(t):
    """How far the leg that swings during the first half of the loop is lifted, 0 to 1."""
    t %= 1
    return ease((t - .02) / .215) if t < .26 else 1 - ease((t - .275) / .215)


def turn(p, a):
    a = radians(a)
    return p[0] * cos(a) - p[1] * sin(a), p[0] * sin(a) + p[1] * cos(a)


UP_THIGH, UP_SHIN, ROLL, HANG = 81, -4, 24, 20      # degrees from hanging; pitch of the foot, toes down
PEAK = (HIP[0] + THIGH * sin(radians(UP_THIGH)) + SHIN * sin(radians(UP_SHIN)),
        HIP[1] + THIGH * cos(radians(UP_THIGH)) + SHIN * cos(radians(UP_SHIN)))


def rolled(a):
    x, y = turn((-TOE[0], -TOE[1]), a)
    return ANKLE[0] + TOE[0] + x, ANKLE[1] + TOE[1] + y


def foot(t):
    q, split = lift(t), .16
    if q < split:
        a = ROLL * q / split
        return (*rolled(a), a)
    u, a = (q - split) / (1 - split), rolled(ROLL)
    b = (a[0] + 12, a[1] - 95)
    x, y = ((1 - u) ** 2 * a[i] + 2 * u * (1 - u) * b[i] + u * u * PEAK[i] for i in (0, 1))
    return x, y, ROLL + (HANG - ROLL) * u + 14 * sin(pi * u) ** 2


def leg(t):
    """Angles from hanging, forward positive: thigh and knee."""
    x, y, _ = foot(t)
    dx, dy = x - HIP[0], y - HIP[1] - bounce(t)
    d = hypot(dx, dy)
    assert d < THIGH + SHIN, (t, d)
    th = degrees(atan2(dx, dy) + acos((THIGH ** 2 + d * d - SHIN ** 2) / (2 * THIGH * d)))
    knee = 180 - degrees(acos((THIGH ** 2 + SHIN ** 2 - d * d) / (2 * THIGH * SHIN)))
    return th, knee


def swing(t):
    """-1 with the arm behind, 1 in front; the near arm is behind while the near knee is up."""
    s = -sin(2 * pi * t)
    return s * (1.14 - .14 * s * s)


# ---------------------------------------------------------------- keyframes
num = lambda v, n=1: f'{v:.{n}f}'.rstrip('0').rstrip('.').replace('-0.', '-.') if abs(v) >= .5 * 10 ** -n else '0'
deg = lambda a: f'rotate({num(a)}deg)'
names = []


def frames(name, f, shift=0., tol=.25):
    """Sampled 40 times a loop; moments that lie on the way between their neighbours are left out."""
    names.append(name)
    text = [f((i / FRAMES + shift) % 1) for i in range(FRAMES)]
    text.append(text[0])
    v = [[float(n) for n in re.findall(r'-?[\d.]+', x)] for x in text]
    keep = [0]
    while keep[-1] < FRAMES:
        a = b = keep[-1]
        while b < FRAMES and all(abs(p + (q - p) * (m - a) / (b + 1 - a) - w) <= tol
                                 for m in range(a + 1, b + 1) for p, q, w in zip(v[a], v[b + 1], v[m])):
            b += 1
        keep.append(b)
    steps = {}
    for i in keep:
        steps.setdefault(text[i], []).append(f'{num(100 * i / FRAMES)}%')
    return f'@keyframes {C}{name}{{' + ''.join(f'{",".join(at)}{{transform:{x}}}' for x, at in steps.items()) + '}'


def place(t):
    x, y, a = foot(t)
    return f'translate({num(x)}px,{num(y)}px) rotate({num(a)}deg)'


rules = [
    frames('body', lambda t: f'translate(0,{num(bounce(t))}px)', tol=.1),
    frames('chest', lambda t: f'rotate({num(.5 * sin(4 * pi * t), 2)}deg) scale({num(1 + .009 * (1 - cos(2 * pi * t)), 4)},{num(1 + .003 * (1 - cos(2 * pi * t)), 4)})', tol=.002),
    frames('head', lambda t: deg(.4 + 1.3 * cos(4 * pi * (t - .06))), tol=.1),
]
for side, shift in (('n', 0), ('f', .5)):
    rules += [
        frames('th' + side, lambda t: deg(-leg(t)[0]), shift, .08),
        frames('kn' + side, lambda t: deg(leg(t)[1]), shift, .08),
        frames('ft' + side, place, shift, .15),
        frames('up' + side, lambda t: f'translate({num(4 * swing(t))}px) ' + deg(-(-6 + 34 * swing(t))), shift),
        frames('el' + side, lambda t: deg(-(58 + 29 * swing(t - .025))), shift),
        frames('sh' + side, lambda t: f'scale({num(1 - .45 * lift(t), 2)})', shift, .02),
    ]
names.append('eye')
rules.append(f'@keyframes {C}eye{{0%,56%,63%,100%{{transform:scaleY(1)}}58.5%,60%{{transform:scaleY(.08)}}}}')
CSS = '\n'.join([
    ','.join(f'.{C}{n}' for n in names) + '{animation:2.4s linear infinite;transform-origin:0 0}',
    ''.join(f'.{C}{n}{{animation-name:{C}{n}}}' for n in names),
    '.fb-unmirror{transform-origin:501px 0}', *rules])

# ---------------------------------------------------------------- shapes
SHAPES = {
    'thigh': 'M-35,60 C-34,100 -30,130 -29,157 A29.500 29.500 0 0 0 30,159 C32,130 34,100 35,60Z',
    'shin': 'M-29,0 C-30,18 -33,36 -30,62 C-27,92 -18,122 -17.500,161 A19 19 0 0 0 18.500,161 C18,132 21,98 23,66 C24,42 29,24 30,0 A29.500 29.500 0 0 0 -29,0Z',
    # ankle joint at 0,0, sole at y=36
    'foot': 'M-15,-16 C-16,2 -27,12 -26,24 C-25,34 -16,36 -6,36 C8,36 18,31 32,33 C44,36 58,36 70,36 C81,36 83,25 75,20 C54,13 28,8 15,-16Z',
    'shorts': 'M-54,-8 C-54,30 -48,72 -43,108 C-20,117 22,118 44,110 C47,72 51,30 50,-4 A52 52 0 0 0 -54,-8Z',
    'seat': 'M-48,-46 C-56,-30 -58,-6 -52,14 C-44,36 -20,52 8,52 C24,52 36,48 44,40 C54,20 56,-16 54,-46Z',
    'torso': 'M470,309 C450,316 441,330 438,352 C434,392 446,440 447,486 C447,520 443,548 440,574 C474,586 526,588 560,578 C560,540 562,500 563,462 C568,424 567,386 555,358 C549,346 541,338 535,333 C506,342 480,330 470,309Z',
    'neck': 'M482,236 C484,268 482,292 468,311 Q490,346 534,336 C530,320 530,300 536,268 L538,240Z',
    'upper': 'M-22,0 C-22,40 -21,76 -20,106 A20 20 0 0 0 20,106 C21,76 23,40 23,0Z',
    'palm': 'M-12,-6 C-18,8 -20,22 -17,34 C-13,46 8,49 17,40 C22,30 19,12 13,-6Z',
    'fore': 'M-20,0 C-22,34 -17,68 -13.500,98 L13.500,98 C17,68 22,34 20,0 A20 20 0 0 0 -20,0Z',
}


def between(a, b, start=SRC.index('</defs>')):
    i = SRC.index(a, start)
    return SRC[i:SRC.index(b, i)]


def source_def(name):
    return between(f'<path id="{P}{name}"', '\n', 0) + between(f'<clipPath id="{P}{name}-clip"', '\n', 0)


def T(x, y, inner, extra=''):
    return f'<g transform="translate({num(x)} {num(y)}){extra}">{inner}</g>'


def mv(name, inner):
    return f'<g class="{C}{name}">{inner}</g>'


def path(d, o, colour=SH):
    return f'<path d="{d}" fill="{colour}" fill-opacity="{o}"/>'


dark = lambda d, o=.27: path(d, o)
light = lambda d, o=.4: path(d, o, '#fff')
line = lambda d, w=3: f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}"/>'
band = lambda d, w: f'<path d="{d}" style="fill:none;stroke:{WHITE}" stroke-width="{w}" stroke-linecap="butt"/>'
clip = lambda n, inner: f'<g clip-path="url(#{ID}{n}-clip)">{inner}</g>'
ink = lambda n: f'<use href="#{ID}{n}" transform="translate(-1 1.5)" fill="{INK}" stroke="{INK}" stroke-width="8"/>'
fill = lambda n, c: f'<use href="#{ID}{n}" style="fill:{c}"/>'
shade = lambda n, far, o=.2: clip(n, dark('M-99,-99H99V240H-99Z', o)) if far else ''


def legs(far):
    s = 'f' if far else 'n'
    hip = lambda inner: mv('body', T(*HIP, mv('th' + s, inner)))
    knee = lambda inner: hip(T(0, THIGH, mv('kn' + s, inner)))
    ft = lambda inner: mv('ft' + s, inner)
    out = hip(ink('thigh')) + knee(ink('shin')) + ft(ink('foot'))
    out += hip(fill('thigh', SKIN) + clip('thigh', dark('M-50,50 H50 V122 L0,126 L-50,118Z', .28) + dark('M-50,50 H-8 C-14,100 -12,140 -10,200 H-50Z')) + shade('thigh', far))
    out += ft(fill('foot', SKIN) + clip('foot', dark('M-40,-20 H-8 C-8,4 -2,20 22,25 C44,28 62,28 90,30 V50 H-40Z', .26)
                                       + light('M22,2 C36,12 50,17 64,20 C50,22 34,16 22,2Z')) + shade('foot', far))
    out += knee(fill('shin', SKIN) + clip('shin', dark('M-50,-40 H-14 C-6,20 -12,70 -6,120 L-6,190 H-50Z', .26)
                                          + light('M19,26 C18,60 15,90 13,118 C9,90 10,56 19,26Z')) + shade('shin', far)
                + ('' if far else line('M12,17 Q19,12 20,3')))
    out += ft(line('M79,30 Q73,26 66,27 M70,35 Q65,31 58,32' + ('' if far else ' M-5,4 Q-9,10 -3,13'), 2.8))
    trim = (band('M-43,107 C-20,116 22,117 44,109', 15) + ('' if far else band('M-6,-60 C-3,0 -1,60 0,120', 9))
            + dark('M-70,-60 H-22 C-26,20 -22,70 -18,130 H-70Z', .3) + ('' if far else light('M36,18 L32,92 H25 L28,18Z', .22)))
    shorts = lambda: fill('shorts', SHORTS) + clip('shorts', trim) + shade('shorts', far, .3)
    out += hip(ink('shorts'))
    if far:
        return T(*FAR, out + hip(shorts()))
    seat = lambda inner: mv('body', T(*HIP, inner))
    # one silhouette for the seat and the near leg
    return (seat(ink('seat')) + out + seat(fill('seat', SHORTS) + clip('seat', dark('M-80,-60 H-22 C-30,0 -20,40 -10,80 H-80Z', .3)))
            + hip(shorts()))


def hand(far, part):
    """A loose fist hanging from the wrist at 0,0; the thumb is in front."""
    thumb = 'M10,8 Q21,16 21,27 L15,34'
    if part == 'ink':
        return (f'<g transform="translate(-.6 1)" fill="{INK}" stroke="{INK}"><use href="#{ID}palm" stroke-width="9"/>'
                f'<path d="{thumb}" fill="none" stroke-width="19.500"/></g>')
    out = fill('palm', SKIN)
    if far:     # palm side: the fingers are rolled in
        out += line('M-15,20 C-6,16 3,17 9,22 M-16,29 C-8,26 2,27 9,31 M-13,37 Q-3,35 6,38', 2.6)
    else:       # back of the hand
        out += clip('palm', dark('M-20,-6 H-7 C-12,14 -10,30 4,48 H-20Z', .22)) + line('M-8,45 Q-10,39 -7,33 M1,46.500 Q-1,40 1,34 M10,44 Q8,39 9,34', 2.6)
    out += f'<path d="{thumb}" fill="none" stroke="{INK}" stroke-width="16"/><path d="{thumb}" style="fill:none;stroke:{SKIN}" stroke-width="11"/>'
    return out + (path(SHAPES['palm'], .2) if far else '')


sleeve = between(f'<use href="#{P}sleeve-near"', f'<g id="{P}head"').rstrip()[:-4]


def arm(far):
    s = 'f' if far else 'n'
    x, y = (SHOULDER[0] + 14, SHOULDER[1] - 4) if far else SHOULDER
    up = lambda inner: T(x, y, mv('up' + s, inner))
    el = lambda inner: up(T(0, UPPER, mv('el' + s, inner)))
    wrist = lambda part: T(0, FORE, hand(far, part))
    dim = f'<g clip-path="url(#{P}sleeve-near-clip)">{dark("M340,540H460V680H340Z", .26)}</g>' if far else ''
    return (up(ink('upper')) + el(ink('fore') + wrist('ink'))
            + up(fill('upper', SKIN) + clip('upper', dark('M-40,-10 H40 V82 L-40,74Z', .28) + dark('M-40,40 H-7 C-9,80 -8,110 -6,140 H-40Z', .25)) + shade('upper', far))
            + el(fill('fore', SKIN) + clip('fore', dark('M-40,-30 H-8 C-10,30 -7,60 -5,110 H-40Z', .25) + light('M13,14 C13,40 10,60 8,78 C5,58 6,34 13,14Z')) + shade('fore', far) + wrist('skin'))
            + up('<g transform="scale(-.92 .92)">' + T(-402, -596, sleeve + dim) + '</g>'))


def chest(inner):
    return mv('body', T(500, 576, mv('chest', T(-500, -576, inner))))


FONT = "font-family:'Arial Black',Arial,sans-serif;font-weight:900;paint-order:stroke"
NECKLINE = 'M470,309 C480,330 506,342 535,333'
neck = ink('neck') + fill('neck', SKIN) + clip('neck', dark('M460,230 H545 V286 C520,282 506,290 500,350 H460Z', .3))
torso = (ink('torso') + fill('torso', SHIRT)
         + clip('torso', dark('M430,300 H474 C462,360 480,440 478,500 C478,540 472,560 470,600 H430Z')
                + f'<path d="M474,330 C466,380 482,440 480,500 C480,540 474,560 472,600 H500 C506,520 500,420 494,330Z" fill="url(#{ID}dots)" fill-opacity=".3"/>'
                + dark('M430,556 C480,572 520,572 570,560 V600 H430Z', .2)
                + light('M546,366 C558,400 560,440 555,478 L548,478 C552,440 551,404 540,372Z'))
         + line('M449,556 Q462,546 474,548 M556,556 Q546,546 536,547')
         + f'<path d="{NECKLINE}" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="butt"/>' + band(NECKLINE, 8.5))
number = (f'<g class="fb-unmirror"><text class="kit-number" x="501" y="550" font-size="64" stroke-width="11" stroke="{INK}" fill="#fff" '
          f'text-anchor="middle" style="{FONT}">10</text></g>')

head = between(f'<g id="{P}head"', '</svg>')
head = head[head.index('>') + 1:].rstrip()[:-4]
# blink: squash the eye group
head = head.replace('<g transform="translate(5 1)">', f'<g transform="translate(5 7)"><g class="{C}eye"><g transform="translate(0 -6)">', 1)
i = head.index('stroke-width="2.6"/>\n</g>', head.index(C + 'eye')) + len('stroke-width="2.6"/>')
head = head[:i] + '</g></g>' + head[i:]
head = T(*SKULL, mv('head', T(530 - SKULL[0], 200 - SKULL[1], head, ' scale(-.89 .89)')))

# ---------------------------------------------------------------- mat of equilibrio-numa-perna.py
CX, t, b, h = 517, 880, 962, 398
SHAPES['mat'] = (f'M{CX-h+88},{t} H{CX+h-88} Q{CX+h-72},{t} {CX+h-62},{t+9} L{CX+h},{b-10} Q{CX+h+6},{b} {CX+h-6},{b} '
                 f'H{CX-h+6} Q{CX-h-6},{b} {CX-h},{b-10} L{CX-h+62},{t+9} Q{CX-h+72},{t} {CX-h+88},{t}Z')
mat = (f'<use href="#{ID}mat" transform="translate(2 3)" fill="{INK}" stroke="{INK}" stroke-width="6"/>' + fill('mat', '#8b8f98')
       + clip('mat', light(f'M0,{t} H680 L610,{b} H0Z', .16) + dark(f'M0,{b-9} H1024 V{b+5} H0Z', .35))
       + f'<use href="#{ID}mat" fill="none" stroke="{INK}" stroke-width="4.5"/>')
shadow = lambda x, y, side: T(x, y, f'<ellipse class="{C}sh{side}" rx="82" ry="9.500" fill="{SH}"/>')
shadows = '<g opacity=".3">' + shadow(ANKLE[0] + 26 + FAR[0], 935 + FAR[1], 'f') + shadow(ANKLE[0] + 22, 937, 'n') + '</g>'

defs = between('<pattern', '\n', 0) + ''.join(source_def(n) for n in ('hair', 'face', 'ear', 'sleeve-near'))
defs += ''.join(f'<path id="{ID}{n}" d="{d}"/><clipPath id="{ID}{n}-clip"><use href="#{ID}{n}"/></clipPath>' for n, d in SHAPES.items())
body = mat + shadows + chest(arm(True)) + legs(True) + legs(False) + chest(neck + torso + number + head + arm(False))
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="104 34 826 948" stroke-linejoin="round" stroke-linecap="round">'
       f'<style>{CSS}</style><defs>{defs}</defs><g aria-hidden="true">{body}</g></svg>\n').replace(P, ID)
open(OUT, 'w').write(svg)
print(len(svg.encode()), 'bytes')
