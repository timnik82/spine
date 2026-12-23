"""Prancha (forearm plank on the toes), side view, 5 s loop.

Run from design/football:  python3 anim/prancha-de-joelhos.py
Shoulder, hip, knee and ankle lie on one straight line, the elbow stands exactly under
the shoulder. Forearms and feet never move. The trunk hangs from the shoulder and the
straight leg turns about the ankle to follow the hip, so both joints stay closed while
he breathes and trembles. Head, sleeves and far hand come from comic/superhomem.svg.
The file keeps the id of the exercise, which began as a plank on the knees.
"""
import re
from math import asin, atan2, cos, degrees, hypot, pi, radians, sin

SRC = open('comic/superhomem.svg').read()
OUT = '../../src/assets/football/prancha-de-joelhos.svg'
ID, P = 'prancha-de-joelhos-', 'comic-superhomem-'
INK, SH = '#17121c', '#1c0a3a'
SKIN, SHIRT, WHITE, SHORTS = 'var(--skin,#eeb48c)', 'var(--shirt,#d7263d)', 'var(--shirt2,#fff)', 'var(--shorts,#1d2a5b)'

# ---------------------------------------------------------------- skeleton
GROUND = 850                                  # contact line of the near side
UPPER, FORE, TRUNK, THIGH, SHIN = 128, 106, 186, 176, 166
LEG = THIGH + SHIN
ELBOW = (402, GROUND - 20)
S = (ELBOW[0], ELBOW[1] - UPPER)              # shoulder exactly over the elbow
ANKLE_Y = GROUND - 57                         # on the ball of the foot, heel up
SLOPE = degrees(asin((ANKLE_Y - S[1]) / (TRUNK + LEG)))
ANKLE = (S[0] + (TRUNK + LEG) * cos(radians(SLOPE)), ANKLE_Y)
FAR_ARM, FAR_LEG = (-26, -21), (16, -15)      # depth of the far side
HEAD, NECK = -52, (-34, -8)                   # turn of the head, foot of the neck on the trunk

f = lambda v: f'{v:.2f}'.rstrip('0').rstrip('.').replace('-0.', '-.') if abs(v) >= .005 else '0'

# ---------------------------------------------------------------- movement
N = 40


def pose(t):
    """t: 0..1 -> lift of the shoulder girdle, turn of trunk and thigh, breath 0..1."""
    breath = (1 - cos(2 * pi * t)) / 2
    effort = sin(pi * t) ** 2 * .17 + .05
    turn = -.12 + .3 * sin(2 * pi * t + .6) + effort * sin(2 * pi * 10 * t)
    lift = -2.4 * breath
    a = radians(SLOPE + turn)
    hip = S[0] + TRUNK * cos(a), S[1] + lift + TRUNK * sin(a)
    d = hypot(ANKLE[0] - hip[0], ANKLE[1] - hip[1])
    assert abs(d - LEG) < 1.2, d
    thigh = degrees(atan2(ANKLE[1] - hip[1], ANKLE[0] - hip[0])) - SLOPE
    return dict(lift=lift, turn=turn, thigh=thigh, breath=breath)


def frames(name, fn):
    o = ''
    for i in range(N):
        at = '0%,100%' if i == 0 else f(100 * i / N) + '%'
        o += f'{at}{{transform:{fn(pose(i / N))}}}'
    return f'@keyframes fb-pj-{name}{{{o}}}'


NAMES = 'trunk thigh sleeve ribs head eye'.split()
NUMBER_X = 118
CSS = '\n'.join([
    ','.join(f'.fb-pj-{n}' for n in NAMES) + '{animation:5s linear infinite;transform-origin:0 0}',
    ''.join(f'.fb-pj-{n}{{animation-name:fb-pj-{n}}}' for n in NAMES),
    f'.fb-unmirror{{transform-origin:{NUMBER_X}px 0}}',
    frames('trunk', lambda p: f'translate(0,{f(p["lift"])}px) rotate({f(p["turn"])}deg)'),
    frames('thigh', lambda p: f'rotate({f(p["thigh"])}deg)'),
    frames('sleeve', lambda p: f'translate(0,{f(p["lift"] * .8)}px)'),
    '@keyframes fb-pj-ribs{0%,100%{transform:scale(1);animation-timing-function:ease-in-out}45%,52%{transform:scale(1.01,1.055);animation-timing-function:ease-in-out}}',
    '@keyframes fb-pj-head{0%,100%{transform:rotate(-.5deg);animation-timing-function:ease-in-out}35%{transform:rotate(.7deg);animation-timing-function:ease-in-out}70%{transform:rotate(-1deg);animation-timing-function:ease-in-out}}',
    '@keyframes fb-pj-eye{0%,27%,31%,78%,82%,100%{transform:scaleY(1)}28.500%,29.500%,79.500%,80.500%{transform:scaleY(.08)}}',
])

# ---------------------------------------------------------------- shapes
SHAPES = {
    # elbow at 0,0: upper arm up, forearm flat on the mat to the left
    'arm': 'M-22,-126 C-22,-90 -20,-56 -19,-23 C-40,-20 -72,-16 -106,-15 A15 15 0 0 0 -106,15 C-76,19 -45,20 -8,20 C12,21 22,10 22,-6 C24,-38 25,-84 24,-126Z',
    # hip at 0,0, knee at THIGH,0; the back of the leg is on -y
    'thigh': 'M70,-34 C110,-34 145,-31 176,-30 A30 30 0 0 1 176,30 C160,31 148,27 132,28 C110,30 90,31 70,32Z',
    # the far one stays behind the near hip, so that the bottom does not look raised
    'shorts-far': 'M-20,-20 C20,-30 70,-40 110,-41 C115,-15 114,15 108,41 L-20,40Z',
    'shorts': 'M-34,-49 C-8,-55 22,-56 50,-51 C72,-47 92,-44 110,-43 C115,-15 114,15 108,41 C70,44 20,47 -34,46Z',
    # knee at 0,0, ankle at SHIN,0; the calf is on -y
    'shin': 'M0,-29 C18,-26 34,-29 54,-28 C88,-26 126,-19 166,-18 A18 18 0 0 1 166,18 C130,19 98,25 60,26 C36,28 18,28 0,29 A29 29 0 0 1 0,-29Z',
    # ankle at 0,0: heel up behind, ball on the mat, toes tucked towards the head
    'foot': 'M-20,-17 C-4,-18 12,-20 25,-15 C38,-9 41,5 36,17 C32,28 31,36 29,45 C26,55 16,57 6,57 L-25,57 C-36,57 -38,45 -28,42 C-18,39 -13,34 -13,26 C-13,21 -16,18 -20,17Z',
    # shoulder at 0,0, spine along +x, belly on +y
    'trunk': 'M-36,-51 C-18,-57 10,-59 40,-58 C85,-56 130,-52 174,-52 C181,-20 181,16 174,49 C135,49 98,55 62,58 C28,61 -8,58 -32,44 C-48,20 -50,-22 -36,-51Z',
    'ribs': 'M-28,-49 C-6,-57 16,-58.500 40,-57.700 C78,-56 116,-52 150,-48 C158,-20 158,16 150,45 C122,49 92,55 62,57.700 C34,60 0,57 -24,42 C-38,18 -40,-22 -28,-49Z',
}


def between(a, b, start=SRC.index('</defs>')):
    i = SRC.index(a, start)
    return SRC[i:SRC.index(b, i)]


def source_def(name):
    return between(f'<path id="{P}{name}"', '\n', 0) + between(f'<clipPath id="{P}{name}-clip"', '\n', 0)


def T(p, inner, extra=''):
    return f'<g transform="translate({f(p[0])} {f(p[1])}){extra}">{inner}</g>'


def ink(n, by='1 1.5'):
    return f'<use href="#{ID}{n}" transform="translate({by})" fill="{INK}" stroke="{INK}" stroke-width="8"/>'


def fill(n, c):
    return f'<use href="#{ID}{n}" style="fill:{c}"/>'


def clip(n, inner):
    return f'<g clip-path="url(#{ID}{n}-clip)">{inner}</g>'


def dark(d, o=.27):
    return f'<path d="{d}" fill="{SH}" fill-opacity="{o}"/>'


def light(d, o=.4):
    return f'<path d="{d}" fill="#fff" fill-opacity="{o}"/>'


def line(d, w=3):
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}"/>'


def band(d, w):
    return f'<path d="{d}" style="fill:none;stroke:{WHITE}" stroke-width="{w}" stroke-linecap="butt"/>'


def mv(n, inner):
    return f'<g class="fb-pj-{n}">{inner}</g>'


def veil(n, on):
    return clip(n, dark('M-200,-200 H300 V100 H-200Z', .2)) if on else ''


# ---------------------------------------------------------------- arms
hand = between('<g fill="none" stroke="#17121c"><path d="M146,572', f'<use href="#{P}arm-far" transform')
hi, hs = hand.index('<g style='), hand.index('<path d="M108,584')
# near hand of anim/ponte.py: palm down, the thumb lies on the far side
PALM = 'M6,-13 C-10,-15 -30,-14 -42,-8 C-52,2 -46,17 -20,17 C-10,17 -2,14 6,10Z'
THUMB, FINGERS = 'M-14,-7 L-46,-14 L-58,-12', 'M-36,-5 L-86,1 L-101,5 M-36,4 L-92,10 M-28,11 L-76,14'
HAND_INK = (f'<g fill="none" stroke="{INK}" stroke-width="19.500"><path d="{THUMB}"/><path d="{FINGERS}"/>'
            f'<path d="{PALM}" fill="{INK}" stroke-width="9"/></g>')
HAND = (''.join(f'<path d="{d}" style="fill:none;stroke:{SKIN}" stroke-width="11"/>' for d in (THUMB, FINGERS))
        + f'<path d="{PALM}" style="fill:{SKIN}"/>'
        + dark('M6,2.600 C-12,5 -28,8 -44,10 C-40,16 -30,17 -20,17 C-10,17 -2,14 6,10Z', .26)
        + line('M-48,-.500 L-88,5 M-46,7.500 L-78,9.500 M-46,-7 C-40,-10 -34,-11 -27,-10', 2.6))
sleeve = between(f'<use href="#{P}sleeve-near"', f'<g id="{P}head"').rstrip()[:-4]


def arm(far):
    w = (-FORE, 0)
    old = lambda x: T(w, T((-141, -587), x))
    limb = (old(hand[:hi]) if far else T(w, HAND_INK)) + ink('arm') + fill('arm', SKIN)
    limb += clip('arm', dark('M-140,1.500 C-90,4 -50,7 -14,5 C-2,2 5,-10 6,-30 L10,-140 H60 V60 H-140Z', .26)
                 + dark('M-40,-140 H40 V-43 L4,-51 L-40,-43Z', .28)
                 + ('' if far else light('M-88,-11 C-64,-14 -40,-16 -20,-17 C-40,-9 -66,-7 -88,-11Z')))
    limb += veil('arm', far) + (old(hand[hi:] + dark('M146,570 C126,568 108,569 98,571 L52,570.500 L38,572.500 L33,576 V582 L40,585 L56,593 L82,607 L122,605 L146,604Z', .2)) if far else T(w, HAND))
    s = T((-402, -592), sleeve)
    if far:
        s += T((-402, -592), f'<g clip-path="url(#{P}sleeve-near-clip)">' + dark('M340,540 H460 V690 H340Z', .26) + '</g>')
    s = T(S, mv('sleeve', f'<g transform="scale(.92 .82)">{s}</g>'))
    out = T(ELBOW, limb) + s
    return T(FAR_ARM, out) if far else out


# ---------------------------------------------------------------- legs
def leg(far):
    sh = 'shorts-far' if far else 'shorts'
    turn = lambda x: T(ANKLE, mv('thigh', f'<g transform="rotate({f(SLOPE)}) translate({-LEG} 0)">{x}</g>'))
    shin = lambda x: T((THIGH, 0), x)
    o = turn(ink('thigh') + shin(ink('shin'))) + T(ANKLE, ink('foot'))
    o += T(ANKLE, fill('foot', SKIN) + clip('foot', dark('M20,-30 C24,0 14,20 12,34 C6,48 -20,48 -50,50 V70 H60 V-30Z', .24)) + veil('foot', far)
           + ('' if far else line('M-24,49 Q-14,48 -8,43 M6,-2 Q14,-6 18,2', 2.8)))
    o += turn(shin(fill('shin', SKIN) + clip('shin', dark('M-40,6 C20,10 90,8 200,4 V60 H-40Z', .26)
                                             + light('M22,-22 C54,-23 90,-19 124,-13 C92,-14 54,-14 22,-22Z')) + veil('shin', far))
              + fill('thigh', SKIN) + clip('thigh', dark('M60,8 C110,12 150,10 220,8 V60 H60Z', .26) + dark('M60,-60 H124 L130,60 H60Z')) + veil('thigh', far)
              + ('' if far else line('M168,20 Q180,16 182,6', 2.8)))
    o += turn(ink(sh) + fill(sh, SHORTS) + clip(sh, band('M110,-44 C115,-15 114,15 108,42', 15)
              + ('' if far else band('M-30,1 C20,3 70,2 112,1', 10))
              + dark('M-40,20 C10,24 70,22 120,16 V60 H-40Z', .3) + ('' if far else light('M20,-46 L92,-36 V-28 L20,-38Z', .22))) + veil(sh, far)
              + ('' if far else line('M12,44 Q8,32 14,22', 3)))
    return T(FAR_LEG, o) if far else o


# ---------------------------------------------------------------- trunk, neck, head
FONT = "font-family:'Arial Black',Arial,sans-serif;font-weight:900;paint-order:stroke"
SHADE = dark('M-60,20 C0,34 90,26 190,20 V80 H-60Z')
at = lambda x: T(S, mv('trunk', f'<g transform="rotate({f(SLOPE)})">{x}</g>'))
trunk = (ink('trunk') + mv('ribs', ink('ribs')) + fill('trunk', SHIRT) + clip('trunk', SHADE)
         + mv('ribs', fill('ribs', SHIRT) + clip('ribs', SHADE))
         + clip('trunk', f'<path d="M-60,2 C0,12 90,8 190,2 V46 H-60Z" fill="url(#{ID}dots)" fill-opacity=".3"/>'
                + dark('M160,-60 C172,-20 168,20 156,60 H190 V-60Z', .2) + light('M40,-50 C80,-48 120,-45 158,-44 V-36 C120,-37 80,-40 40,-42Z'))
         + line('M158,46 Q150,34 156,22')
         + f'<path d="M-37.500,-49.500 C-49,-22 -47,20 -32,42 L-30,45" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="butt"/>' + band('M-39,-46 C-49,-22 -47,20 -32,42', 8.5)
         + f'<g class="fb-unmirror"><text class="kit-number" x="{NUMBER_X}" y="17" font-size="66" stroke-width="11" stroke="{INK}" fill="#fff" text-anchor="middle" style="{FONT}">10</text></g>')

head = between(f'<g id="{P}head"', '</svg>')
head = head[head.index('>') + 1:].rstrip()[:-4]
# blink: squash the eye group
head = head.replace('<g transform="translate(5 1)">', '<g transform="translate(5 7)"><g class="fb-pj-eye"><g transform="translate(0 -6)">', 1)
i = head.index('stroke-width="2.6"/>\n</g>', head.index('fb-pj-eye')) + len('stroke-width="2.6"/>')
head = head[:i] + '</g></g>' + head[i:]
# neck in trunk coordinates; the head turns about the top of the neck
SHAPES['neck'] = 'M-20,-44 C-50,-42 -76,-42 -104,-46 L-112,16 C-84,16 -58,22 -24,38Z'
TOP = (-104, -13)
nod = lambda x: T(NECK, mv('head', T((-NECK[0], -NECK[1]), x)))
neck = nod(ink('neck') + fill('neck', SKIN) + clip('neck', dark('M-120,-10 C-90,-8 -66,-2 -52,-60 H-130 V60 H0 V20 C-40,8 -80,4 -120,-10Z', .3)))
head = nod(T(TOP, f'{T((-26, -58), head)}', f' rotate({f(HEAD - SLOPE)}) scale(.89)'))

# ---------------------------------------------------------------- mat and shadows
mat = between(f'<g id="{P}mat">', '<path d="M270,858').replace('H1024', 'H1120')
L, R = 74, 1034
MAT = f'M{L+94},800 H{R-94} Q{R-78},800 {R-68},809 L{R},862 Q{R+6},872 {R-6},872 H{L+6} Q{L-6},872 {L},862 L{L+68},809 Q{L+78},800 {L+94},800Z'
mat_def = source_def('mat-top')
mat_def = mat_def.replace(re.search(r' d="([^"]*)"', mat_def)[1], MAT)
shadows = f'<g fill="{SH}" fill-opacity=".3">' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="8"/>' for x, y, rx in (
    (290, 829, 104), (330, 851, 122), (934, 832, 40), (918, 851, 46))) + '</g>'

defs = between('<pattern', '\n', 0) + mat_def + ''.join(source_def(n) for n in ('hair', 'face', 'ear', 'sleeve-near'))
defs += ''.join(f'<path id="{ID}{n}" d="{d}"/><clipPath id="{ID}{n}-clip"><use href="#{ID}{n}"/></clipPath>' for n, d in SHAPES.items())
body = mat + shadows + arm(True) + leg(True) + at(neck) + leg(False) + at(trunk) + at(head) + arm(False)
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="62 476 984 406" preserveAspectRatio="xMidYMax meet" stroke-linejoin="round" stroke-linecap="round">'
       f'<style>{CSS}</style><defs>{defs}</defs><g aria-hidden="true">{body}</g></svg>\n').replace(P, ID)
open(OUT, 'w').write(svg)
print(len(svg.encode()), 'bytes, slope', f(SLOPE), 'ankle', f(ANKLE[0]))
