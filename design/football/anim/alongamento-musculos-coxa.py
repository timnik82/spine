"""Alongamento dos músculos de trás da coxa: seated hamstring stretch, side view facing right. 6 s loop.

Run from design/football:  python3 anim/alongamento-musculos-coxa.py
Head, sleeve and far hand come from comic/superhomem.svg, turned round to face right. Pelvis and legs are planted.
With each breath out the trunk tips 3 degrees further about the hip, in one piece, so the back stays straight;
the hands slide along the shin and the arms follow by two-bone inverse kinematics.
"""
import re
from math import acos, atan2, cos, degrees, hypot, pi, radians, sin

SRC = open('comic/superhomem.svg').read()
OUT = '../../src/assets/football/alongamento-musculos-coxa.svg'
ID, P = 'alongamento-musculos-coxa-', 'comic-superhomem-'
INK, SH = '#17121c', '#1c0a3a'
SKIN, SHIRT, WHITE, SHORTS = 'var(--skin,#eeb48c)', 'var(--shirt,#d7263d)', 'var(--shirt2,#fff)', 'var(--shorts,#1d2a5b)'

# ---------------------------------------------------------------- skeleton
HIP = (300, 790)
LEAN = (27, 30)               # trunk from the vertical: breath in, breath out
SHOULDER, SKULL = (9, -216), (13, -276)   # in the trunk: hip at 0,0, upright, chest on +x
UPPER, FORE = 105, 103
WRIST = ((528, 766), (542, 768))          # near wrist, sliding along the shin
FAR = (13, -8)                # far arm (depth)
HEAD, HAND = 15, 11           # their own tilt


def smooth(u):
    u = min(1, max(0, u)); return u * u * (3 - 2 * u)


def out(t):
    """0 lungs full, back long ... 1 breathed out, deepest"""
    return smooth((t - .06) / .46) - smooth((t - .6) / .36)


def pose(t):
    e, air = out(t), 1 - out((t + .02) % 1)
    r = LEAN[0] + (LEAN[1] - LEAN[0]) * e
    sx, sy = 1 + .028 * air, 1 + .014 * air
    a = radians(r)
    at = lambda p: (HIP[0] + p[0] * sx * cos(a) - p[1] * sy * sin(a), HIP[1] + p[0] * sx * sin(a) + p[1] * sy * cos(a))
    s, w = at(SHOULDER), tuple(p + (q - p) * e for p, q in zip(*WRIST))
    dx, dy = w[0] - s[0], w[1] - s[1]
    d = hypot(dx, dy)
    assert d < UPPER + FORE - .5, d
    u = degrees(atan2(dy, dx) + acos((UPPER ** 2 + d * d - FORE ** 2) / (2 * UPPER * d)))
    k = (s[0] + UPPER * cos(radians(u)), s[1] + UPPER * sin(radians(u)))
    f = degrees(atan2(w[1] - k[1], w[0] - k[0]))
    nod = HEAD + 1.6 * e + .7 * sin(4 * pi * t)
    return {'trunk': f'rotate({r:.2f}deg) scale({sx:.4f},{sy:.4f})', 'upper': move(s, u), 'fore': move(k, f),
            'hand': move(w, HAND), 'head': move(at(SKULL), nod), 'bend': u - f}


def move(p, r): return f'translate({p[0]:.2f}px,{p[1]:.2f}px) rotate({r:.2f}deg)'


N = 24
MOVING = ('trunk', 'upper', 'fore', 'hand', 'head')


def frames(n):
    steps = {}
    for i in range(N + 1):
        steps.setdefault(pose(i / N)[n], []).append(f'{100 * i / N:.2f}'.rstrip('0').rstrip('.') + '%')
    return f'@keyframes fb-coxa-{n}{{' + ''.join(f'{",".join(k)}{{transform:{v}}}' for v, k in steps.items()) + '}'


NUM = (-3, -103)
CSS = '\n'.join([
    ','.join(f'.fb-coxa-{n}' for n in (*MOVING, 'eye')) + '{animation:6s linear infinite;transform-origin:0 0}',
    ''.join(f'.fb-coxa-{n}{{animation-name:fb-coxa-{n}}}' for n in (*MOVING, 'eye')),
    f'.fb-unmirror{{transform-origin:{NUM[0]}px 0}}',
    *map(frames, MOVING),
    '@keyframes fb-coxa-eye{0%,30%,34%,79%,83%,100%{transform:scaleY(1)}31.5%,32.5%,80.5%,81.5%{transform:scaleY(.08)}}',
])

# ---------------------------------------------------------------- shapes
SHAPES = {
    # the straight leg: kneecap up, calf and heel on the mat, toes up; his right foot seen from outside
    'leg': 'M400,773 C425,776 440,779 452,779 C462,775 478,775 488,782 C530,788 575,796 611,798 C628,797 637,786 643,768 '
           'C646,757 650,749 656,741 C662,733 674,736 675,745 C676,752 674,757 675,765 C677,780 670,792 669,806 '
           'C669,820 674,830 672,840 C669,852 655,854 643,852 C631,850 626,839 612,837 C596,834 574,843 550,846 '
           'C515,850 490,841 470,841 C445,842 425,846 400,846Z',
    'shorts': 'M262,742 C310,742 380,758 440,769 C447,790 446,822 439,847 C400,852 340,853 290,852 C254,852 235,834 235,802 C235,776 246,756 262,742Z',
    'far-leg': 'M375,727 C391,719 408,716 422,718 C436,720 445,730 452,740 C458,749 466,754 475,755 C483,755 489,753 496,757 C505,761 510,769 508,778 C506,786 500,790 493,790 L480,815 L375,815Z',
    'far-shorts': 'M330,748 C348,732 366,719 386,711 C397,733 401,764 398,800 L330,800Z',
    # hip joint at 0,0, upright
    'shirt': 'M-23,-268 C-38,-261 -49,-247 -53,-224 C-57,-176 -51,-116 -52,-70 C-53,-44 -56,-24 -57,-4 C-22,-8 22,-24 52,-54 '
             'C50,-94 56,-142 55,-190 C54,-220 46,-241 33,-253 C16,-247 -10,-253 -23,-268Z',
    'neck': 'M-27,-314 C-23,-292 -23,-274 -27,-257 L0,-230 L36,-247 C32,-261 31,-278 34,-314Z',
    # bones along +x
    'upper': 'M0,-20 C40,-22 80,-20 110,-18.500 A18.500 18.500 0 0 1 110,18.500 C80,21 40,22 0,20Z',
    'fore': 'M0,-18.500 C30,-20 70,-16 110,-14 A14 14 0 0 1 110,14 C70,18 30,21 0,18.500 A18.500 18.500 0 0 1 0,-18.500Z',
    'mat': 'M192,800 H738 Q754,800 763,809 L812,862 Q818,872 806,872 H114 Q102,872 108,862 L157,809 Q166,800 182,800Z',
}


def between(a, b, start=SRC.index('</defs>')):
    i = SRC.index(a, start); return SRC[i:SRC.index(b, i)]


def source_def(name): return between(f'<path id="{P}{name}"', '\n', 0) + between(f'<clipPath id="{P}{name}-clip"', '\n', 0)
def T(x, y, inner, extra=''): return f'<g transform="translate({x} {y}){extra}">{inner}</g>'
def mv(n, inner): return f'<g class="fb-coxa-{n}">{inner}</g>'
def ink(n, by='1 1.5'): return f'<use href="#{ID}{n}" transform="translate({by})" fill="{INK}" stroke="{INK}" stroke-width="8"/>'
def fill(n, c=SKIN): return f'<use href="#{ID}{n}" style="fill:{c}"/>'
def clip(n, inner): return f'<g clip-path="url(#{ID}{n}-clip)">{inner}</g>'
def dark(d, o=.27): return f'<path d="{d}" fill="{SH}" fill-opacity="{o}"/>'
def light(d, o=.4): return f'<path d="{d}" fill="#fff" fill-opacity="{o}"/>'
def line(d, w=3): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}"/>'
def band(d, w): return f'<path d="{d}" style="fill:none;stroke:{WHITE}" stroke-width="{w}" stroke-linecap="butt"/>'


ALL = 'M0,300 H1000 V900 H0Z'
# ---------------------------------------------------------------- legs
near_leg = (ink('leg') + fill('leg') + clip('leg',
        dark('M390,826 C440,822 480,826 520,828 C560,830 600,822 628,826 C650,832 660,815 661,790 C662,775 668,760 668,730 L700,730 V870 H390Z')
        + dark('M390,760 H456 C460,790 460,820 454,860 H390Z', .28)
        + light('M500,791 C530,794 565,800 598,804 C570,806 525,802 500,791Z'))
    + line('M466,789 Q478,787 484,795 M622,816 Q629,809 633,817 M656,752 Q663,751 667,755 M651,764 Q659,762 663,766')
    + ink('shorts') + fill('shorts', SHORTS) + clip('shorts',
        band('M440,769 C447,790 446,822 439,847', 16) + band('M225,800 C300,800 380,805 446,808', 10)
        + dark('M220,826 C300,832 380,830 450,830 V860 H220Z', .3) + light('M372,763 L428,773 V781 L372,771Z', .22)))
far_leg = T(6, 0, ink('far-leg') + fill('far-leg') + clip('far-leg', dark(ALL, .24) + dark('M375,756 C408,760 440,764 470,772 C490,776 510,776 536,778 V815 H375Z') + dark('M376,700 H400 C410,730 412,770 406,800 H376Z', .28))
    + line('M424,731 Q436,736 438,748 M468,766 Q473,761 478,766 M495,768 Q501,768 503,774', 2.8)
    + ink('far-shorts') + fill('far-shorts', SHORTS) + clip('far-shorts', band('M386,711 C397,733 401,764 398,800', 16) + dark(ALL, .32)))

# ---------------------------------------------------------------- trunk
FONT = "font-family:'Arial Black',Arial,sans-serif;font-weight:900;paint-order:stroke"
COLLAR = 'M-23,-268 C-10,-253 16,-247 33,-253'
neck = ink('neck') + fill('neck') + clip('neck', dark('M-40,-328 H50 V-266 C20,-258 0,-266 -8,-288 L-40,-288Z', .3))
trunk = (ink('shirt') + fill('shirt', SHIRT) + clip('shirt',
        dark('M70,-216 C34,-160 34,-100 32,-62 C10,-36 -20,-22 -70,-16 V10 H70Z')
        + f'<path d="M40,-216 C16,-160 10,-100 8,-40 L20,-48 C30,-60 34,-90 34,-110 C36,-160 50,-190 70,-206Z" fill="url(#{ID}dots)" fill-opacity=".3"/>'
        + light('M-44,-214 C-48,-172 -42,-116 -43,-72 L-35,-72 C-34,-116 -40,-172 -36,-214Z'))
    + line('M50,-60 Q34,-62 26,-54 M50,-78 Q40,-80 34,-76')
    + f'<path d="{COLLAR}" fill="none" stroke="{INK}" stroke-width="16"/>' + band(COLLAR, 8.5)
    + f'<g class="fb-unmirror"><text class="kit-number" x="{NUM[0]}" y="{NUM[1] + 24}" font-size="68" stroke-width="11" stroke="{INK}" fill="#fff" text-anchor="middle" style="{FONT}">10</text></g>')

# ---------------------------------------------------------------- arms
far_hand = between('<g fill="none" stroke="#17121c"><path d="M146,572', f'<use href="#{P}arm-far" transform')
cut, end = far_hand.index('<g style='), far_hand.index('<path d="M108,584')
flip = lambda x: f'<g transform="scale(-.88 .88)">{x}</g>'
PALM = 'M6,-14 C-10,-16 -30,-14 -42,-8 C-52,2 -46,17 -20,17 C-10,17 -2,14 6,12Z'
THUMB, FINGERS = 'M-14,-7 L-46,-14 L-58,-12', 'M-36,-5 L-86,1 L-101,5 M-36,4 L-92,10 M-28,11 L-76,14'


def near_hand(part):
    if part == 'ink':
        return flip(f'<g fill="none" stroke="{INK}" stroke-width="20"><path d="{THUMB}"/><path d="{FINGERS}"/><path d="{PALM}" fill="{INK}" stroke-width="9"/></g>')
    skin = lambda d: f'<path d="{d}" style="fill:none;stroke:{SKIN}" stroke-width="11"/>'
    return flip(skin(THUMB) + skin(FINGERS) + f'<path d="{PALM}" style="fill:{SKIN}"/>'
                + dark('M4,13 C-12,8 -28,7 -44,10 C-40,16 -30,17 -20,17 C-10,17 -2,14 6,12Z', .26)
                + line('M-48,-.500 L-88,5 M-46,7.500 L-78,9.500 M-46,-7 C-40,-10 -34,-11 -27,-10', 2.8))


sleeve = between(f'<use href="#{P}sleeve-near"', f'<g id="{P}head"').rstrip()[:-4]


def arm(far):
    hand = (lambda k: flip(T(-141, -587, far_hand[:cut] if k == 'ink' else far_hand[cut:] + dark('M136,569.500 C126,568 108,569 98,571 L52,570.500 L38,572.500 L33,576 V582 L40,585 L56,593 L82,607 L122,605 L136,604.500Z', .2)))) if far else near_hand
    dim = lambda n: clip(n, dark('M-60,-60 H200 V60 H-60Z', .2)) if far else ''
    sl = '<g transform="rotate(-90) scale(-.92 .92)">' + T(-402, -590, sleeve
         + (f'<g clip-path="url(#{P}sleeve-near-clip)">{dark("M340,540 H460 V690 H340Z", .28)}</g>' if far else '')) + '</g>'
    x = (mv('upper', ink('upper')) + mv('fore', ink('fore')) + mv('hand', hand('ink'))
         + mv('upper', fill('upper') + clip('upper', dark('M-10,7 C40,10 80,9 140,6 V40 H-10Z', .26) + dark('M60,-40 H88 V40 H60Z', .28)) + dim('upper'))
         + (mv('hand', hand('fill')) if far else '')   # the far wrist closes over the hand
         + mv('fore', fill('fore') + clip('fore', dark('M-30,6 C30,9 70,7 106,14 V40 H-30Z', .26)
                                           + ('' if far else light('M16,-12 C45,-14 70,-10 92,-8 C70,-5 40,-6 16,-12Z'))) + dim('fore'))
         + ('' if far else mv('hand', hand('fill'))) + mv('upper', sl))
    return T(*FAR, x) if far else x


# ---------------------------------------------------------------- head
head = between(f'<g id="{P}head"', '</svg>')
head = head[head.index('>') + 1:].rstrip()[:-4]
# blink: squash the eye group
head = head.replace('<g transform="translate(5 1)">', '<g transform="translate(5 7)"><g class="fb-coxa-eye"><g transform="translate(0 -6)">', 1)
i = head.index('stroke-width="2.6"/>\n</g>', head.index('fb-coxa-eye')) + len('stroke-width="2.6"/>')
head = head[:i] + '</g></g>' + head[i:]
head = head.replace('translate(2 3)', 'translate(-2 3)')   # keeps the heavy side of the line below on the right
head = mv('head', f'<g transform="scale(-.89 .89) translate(-25 -90)">{head}</g>')

mat = (ink('mat', '2 3') + fill('mat', '#8b8f98') + clip('mat', light('M100,800 H600 L540,872 H100Z', .16) + dark('M0,863 H1024 V877 H0Z', .35))
       + f'<use href="#{ID}mat" fill="none" stroke="{INK}" stroke-width="4.5"/>')
shadow = f'<g fill="{SH}" fill-opacity=".3"><path d="M212,850 C240,838 660,836 700,850 C690,862 240,864 212,850Z"/></g>'

defs = between('<pattern', '\n', 0) + ''.join(map(source_def, ('hair', 'face', 'ear', 'sleeve-near')))
defs += ''.join(f'<path id="{ID}{n}" d="{d}"/><clipPath id="{ID}{n}-clip"><use href="#{ID}{n}"/></clipPath>' for n, d in SHAPES.items())
body = (mat + shadow + far_leg + arm(True) + near_leg + T(*HIP, mv('trunk', neck + trunk)) + head + arm(False))
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="96 324 728 558" stroke-linejoin="round" stroke-linecap="round">'
       f'<style>{CSS}</style><defs>{defs}</defs><g aria-hidden="true">{body}</g></svg>\n').replace(P, ID)
open(OUT, 'w').write(svg)
print(len(svg.encode()), 'bytes, elbow', *(round(pose(t)['bend']) for t in (0, .25, .55)))
