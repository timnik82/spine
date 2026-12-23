"""Alongamento lateral: front view, standing side stretch with one arm over the head. 6 s loop, one breath.

Run from design/football:  python3 anim/alongamento-lateral.py
Head, neck, shirt, sleeve and leg come from comic-src and equilibrio-numa-perna.py. Everything above the hips is
drawn upright and then laid along a curved spine by `warp`, so the stretched side really is longer. What moves is
small: the shirt is cut into overlapping bands chained along that spine, and each joint adds a fraction of a degree.
The app mirrors the whole picture for the other side; `fb-unmirror` is what has to stay readable then.
"""
import math, re
OUT = '../../src/assets/football/alongamento-lateral.svg'
ID = 'alongamento-lateral-'

ns = {}
exec(open('comic-src/build.py').read().split('exec(open(')[0], ns)
exec(open('comic-src/head.py').read(), ns)
exec(open('comic-src/poses.py').read().replace('\nhero();balance();superh()', '\n'), ns)
S, INK, SH, V, dark, light, ink, solid, band = (ns[k] for k in 'S INK SH V dark light ink solid band'.split())
s = S('x', ''); s.p = ID

def capture(f, *a):
    """What a part function would add, as one string."""
    n = len(s.b); f(*a); out = s.b[n:]; del s.b[n:]
    return '\n'.join(out)
n1 = lambda v: ('%.1f' % v).rstrip('0').rstrip('.').replace('-0.', '-.') if abs(v) >= .05 else '0'
T = lambda x, y, c: '<g transform="translate(%s %s)">%s</g>' % (n1(x), n1(y), c)
R = lambda a, c: '<g transform="rotate(%s)">%s</g>' % (n1(a), c)
def joint(name, p, c):
    """Content in picture coordinates that turns about p."""
    return T(*p, '<g class="fb-al-%s">%s</g>' % (name, T(-p[0], -p[1], c)))

# ---------- the spine: u runs from the shirt hem (0) up to the head, in the upright drawing u = 566 - y
CX, HEM = 517, 566
LOW, HIGH, TOP = 4, 30, 290                  # lean in degrees at the hem and at the skull, height of the skull
def lean(u): return LOW+(HIGH-LOW)*math.sin(math.pi/2*max(-.1, min(1, u/TOP)))
SPINE = [(CX, HEM)]
for i in range(800):
    a = math.radians(lean(i/2+.25)); x, y = SPINE[-1]; SPINE.append((x+.5*math.sin(a), y-.5*math.cos(a)))
def spine(u):
    a = math.radians(lean(u))
    if u < 0: return CX+u*math.sin(a), HEM-u*math.cos(a)
    i = min(int(u*2), 799); k = u*2-i; (x, y), (z, w) = SPINE[i], SPINE[i+1]
    return x+(z-x)*k, y+(w-y)*k
def bent(x, y):
    u = HEM-y; a = math.radians(lean(u)); c = spine(u)
    return c[0]+(x-CX)*math.cos(a), c[1]+(x-CX)*math.sin(a)
def redraw(d, f, n=2):
    """Path data moved by f; every segment is split first, so that straight lines may become curves."""
    o, cur, start = [], None, None
    for c, args in re.findall(r'([MLHVCQZ])([^MLHVCQZ]*)', d):
        v = [float(q) for q in re.findall(r'-?(?:\d+\.?\d*|\.\d+)', args)]
        if c == 'Z':
            o.append('Z'); cur = start; continue
        if c == 'M': cur = start = (v[0], v[1]); o.append('M%s,%s' % tuple(map(n1, f(*cur)))); v = v[2:]; c = 'L'
        if c == 'H': v = [q for p in v for q in (p, cur[1])]; c = 'L'
        if c == 'V': v = [q for p in v for q in (cur[0], p)]; c = 'L'
        size = {'L': 2, 'Q': 4, 'C': 6}[c]
        for i in range(0, len(v), size):
            p = [cur]+list(zip(v[i:i+size:2], v[i+1:i+size:2])); e = p[-1]
            mix = lambda a, b, t: (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
            if c == 'L': p = [p[0], mix(cur, e, 1/3), mix(cur, e, 2/3), e]
            if c == 'Q': p = [p[0], mix(p[0], p[1], 2/3), mix(p[2], p[1], 2/3), e]
            m = n if math.dist(cur, e) > 30 else 1
            for k in range(m):                # cut off the first 1/(m-k) of what is left
                t = 1/(m-k); a, b, g = mix(p[0], p[1], t), mix(p[1], p[2], t), mix(p[2], p[3], t)
                h, j = mix(a, b, t), mix(b, g, t); q = mix(h, j, t)
                o.append('C%s,%s %s,%s %s,%s' % tuple(n1(w) for z in (a, h, q) for w in f(*z)))
                p = [q, j, g, p[3]]
            cur = e
    return ''.join(o)
def moved(f, draw, *a, n=2):
    """A part drawn upright, with every outline in it moved by f."""
    k = len(s.defs); out = capture(draw, *a)
    fix = lambda t: re.sub(r' d="([^"]+)"', lambda m: ' d="%s"' % redraw(m[1], f, n), t)
    s.defs[k:] = [fix(t) for t in s.defs[k:]]
    return fix(out)

# ---------- mat, as in respiracao-profunda.py
MX, t, b, h = 517, 880, 962, 398
s.part('mat', 'M%d,%d H%d Q%d,%d %d,%d L%d,%d Q%d,%d %d,%d H%d Q%d,%d %d,%d L%d,%d Q%d,%d %d,%dZ' % (
    MX-h+88, t, MX+h-88, MX+h-72, t, MX+h-62, t+9, MX+h, b-10, MX+h+6, b, MX+h-6, b, MX-h+6, MX-h-6, b, MX-h, b-10, MX-h+62, t+9, MX-h+72, t, MX-h+88, t),
    '#8b8f98', light('M0,%d H680 L610,%d H0Z' % (t, b), .16)+dark('M0,%d H1024 V%d H0Z' % (b-9, b+5), .35))
mat = '\n'.join(s.b); s.b.clear()

# ---------- legs: the standing leg of equilibrio-numa-perna.py, set apart from the hip
FOOT, SPREAD = 424, .205                      # x of the ankle, sideways step per unit of height
def apart(x, y):
    up = 884-y
    if up < 0: return FOOT+(x-499)*(.95-.09*min(1, -up/30)), y
    return FOOT+(x-499)*.95+SPREAD*up*min(1, up/40), y
src = open('anim/equilibrio-numa-perna.py').read()
i = src.index("s.part('leg-stand'"); LEG = src[i:src.index('# The sole', i)]
leg = moved(apart, lambda: exec(LEG, {**ns, 's': s}))
MIRROR = '<g transform="translate(1034 0) scale(-1 1)">'
legs = leg+MIRROR+leg+'</g>'
def shorts():
    s.part('shorts', 'M444,535 C440,590 425,640 419,687 C444,700 474,706 501,703 C506,680 511,655 517,634 C523,655 528,680 533,703 C560,706 590,700 615,687 C609,640 594,590 590,535 Z', 'shorts',
        band('M419,687 C444,700 474,706 501,703 M533,703 C560,706 590,700 615,687', 'shirt2', 15)
        + dark('M430,530 H610 L612,590 C580,600 480,590 438,578Z', .32)
        + dark('M517,632 L496,656 L484,720 L508,720Z M620,600 L588,610 C598,650 590,690 578,720 L640,720Z M517,632 L538,656 L544,720 L528,720Z', .28)
        + light('M446,606 C440,634 434,658 431,678 L442,682 C446,656 451,628 456,604Z', .22),
        ink('M517,634 Q516,614 508,602 M522,626 Q542,620 554,608', 3.4))

# ---------- shirt: one drawing along the curve, shown band by band
# the stretched side is full, the other one draws in at the waist and creases there
ns['TORSO'] = ns['TORSO'].replace('L444,412 C450,460 448,510 438,566', 'L438,412 C434,460 433,515 438,566').replace('C588,510 586,460 591,412', 'C584,520 576,466 589,412')
def shirt():
    x = capture(ns['torso'], s)
    for a, b in (('M440,400 C452,460 450,520 440,580 M594,400 C586,460 590,520 602,575', 'M435,400 C434,460 433,520 440,580 M592,400 C576,460 583,520 602,575'),
                 ('M590,540 Q574,520 580,498 M446,540 Q462,528 474,530', 'M580,474 Q566,479 552,472 M581,498 Q562,506 540,496 M587,528 Q574,531 562,526'),
                 ('M438,420 C470,440 480,430 500,452 C476,448 466,450 450,446Z', 'M424,408 C464,440 480,430 500,452 C476,448 466,450 426,440Z'),
                 (light('M462,322 C456,350 462,380 466,400 C454,380 446,350 446,326Z', .35), ''),
                 # no solid ink below the red: it would shine through where two bands meet
                 ('fill="%s" stroke="%s" stroke-width="6.0"' % (INK, INK), 'fill="none" stroke="%s" stroke-width="6"' % INK)):
        assert a in x; x = x.replace(a, b)
    s.add(x)
shirt = moved(bent, shirt)
s.defs.append('<g id="%sshirt">%s</g>' % (ID, shirt))
JOINTS = [20+15*i for i in range(14)]; OVER = 2.5
WIDE = 9                                     # from this band up the ribs widen all alike
def slice_(k):
    lo = JOINTS[k-1]-OVER if k else -40; hi = JOINTS[k]+OVER if k < len(JOINTS) else 330
    pts = [bent(CX+v, HEM-u) for v, u in ((-130, lo), (130, lo), (130, hi), (-130, hi))]
    s.defs.append('<clipPath id="%sb%d"><path d="M%sZ"/></clipPath>' % (ID, k, ' '.join('%s,%s' % (n1(x), n1(y)) for x, y in pts)))
    c = '<g clip-path="url(#%sb%d)"><use href="#%sshirt"/></g>' % (ID, k, ID)
    if not k: return c
    # ribs widen across the trunk, most at the chest
    u = JOINTS[k-1]+7; p, a = spine(u), lean(u)
    return T(*p, R(a, '<g class="fb-al-w%d">%s</g>' % (min(WIDE, k), R(-a, T(-p[0], -p[1], c)))))
def chain(tip, after=lambda k: '', before=lambda k: ''):
    """Nest the joints from the hips up; tip hangs on the highest one."""
    c = tip+after(len(JOINTS))
    for k in range(len(JOINTS)-1, -1, -1):
        c = before(k)+joint('j', spine(JOINTS[k]), c)+after(k)
    return c

# ---------- arms: lengths of respiracao-profunda.py, drawn along +x
UP, FO = 142, 108
for i, d in (('up', 'M0,-19 C50,-21 100,-19 142,-18 A18 18 0 0 1 142,18 C100,20 50,22 0,21Z'),
             ('fo', 'M0,-18 C30,-22 68,-17 108,-12.5 A12.5 12.5 0 0 1 108,12.5 C70,16 35,20 0,18 A18 18 0 0 1 0,-18Z')):
    s.defs.append('<path id="%s%s" d="%s"/><clipPath id="%s%sc"><use href="#%s%s"/></clipPath>' % (ID, i, d, ID, i, ID, i))
def sil(i): return '<use href="#%s%s" fill="%s" stroke="%s" stroke-width="9"/>' % (ID, i, INK, INK)
def skin(i, inside): return '<use href="#%s%s" style="fill:%s"/><g clip-path="url(#%s%sc)">%s</g>' % (ID, i, V['skin'], ID, i, inside)
def hand(*a):
    s.digits(*a); x = s.b.pop(); i = x.index('<g style='); return x[:i], x[i:]
# both hands: fingers together along +x, thumb on +y
OPEN = hand('M-6,-12 C8,-15 24,-18 36,-17 C44,-8 45,6 40,16 C26,20 8,17 -6,12Z',
    [('M32,-12 L61,-14', 10), ('M36,-4 L74,-5.5', 10), ('M36,4 L77,3.5', 10), ('M34,11 L69,12', 10), ('M10,9 Q25,21 47,21.5', 11)],
    ink('M42,-8.5 L60,-9.5 M43,0 L68,-1 M42,8 L64,8 M17,10 Q25,14 34,14.5', 2.6)+dark('M5,8 C14,15 26,20 48,21.5 L46,27 C28,26 15,20 7,14Z', .22))
LOOSE = hand('M-6,-12 C8,-15 22,-17 32,-15 C40,-8 42,4 37,13 C26,17 8,16 -6,12Z',
    [('M30,-11 Q43,-12 54,-6', 10), ('M33,-4 Q49,-4 62,3', 10), ('M33,3 Q48,4 63,11', 10), ('M30,9 Q44,11 56,17', 10), ('M10,8 Q20,21 34,26', 11)],
    ink('M38,-7.5 Q47,-6.5 53,-2 M39,-.5 Q49,1 57,6.500 M38,6.5 Q47,8 55,12.500 M14,9 Q21,14 24,18', 2.6)+dark('M5,8 C12,16 20,22 35,26 L32.5,30.8 C20,27.5 12,20 7,13Z', .22))
def arm(name, p, up, fo, ha, art, shade_up, shade_fo):
    """Shoulder at p, directions in degrees of the drawn pose; ink of all segments lies under all skin."""
    def layer(a, b, c):
        return a+T(UP, 0, '<g class="fb-al-%s-fo">%s</g>' % (name, R(fo-up, b+T(FO, 0, '<g class="fb-al-%s-ha">%s</g>' % (name, R(ha-fo, c))))))
    return T(*p, '<g class="fb-al-%s">%s</g>' % (name, R(up, layer(sil('up'), sil('fo'), art[0])+layer(skin('up', shade_up), skin('fo', shade_fo), art[1]))))
lit = light('M4,-13 C30,-16 60,-11 84,-8 C60,-7 30,-7 4,-13Z', .4)
raised = arm('r', bent(440, 328), -75, -59, -47, OPEN,
    dark('M0,-40 H69 L63,40 H0Z', .28)+dark('M66,40 V12 C100,12 130,8 170,8 V40Z', .24),
    dark('M-30,40 V9 C0,7 60,4 106,13 V40Z', .24)+lit)
hanging = arm('h', bent(597, 352), 88, 97, 92, LOOSE,
    dark('M0,-40 H84 L90,40 H0Z', .28)+dark('M86,40 V12 C100,12 130,8 170,8 V40Z', .24),
    dark('M-30,40 V9 C0,7 60,4 106,13 V40Z', .24)+lit)

def sleeve_down():
    s.part('sleeve-h', 'M588,319 C620,324 632,350 650,412 C632,428 608,438 586,438 C582,410 576,385 576,360 Z', 'shirt',
        band('M651,408 C632,424 608,433 584,433', 'shirt2', 17)+dark('M570,340 L596,360 L612,450 L570,450Z', .25)+light('M610,332 C624,346 632,366 638,386 C624,370 614,352 610,332Z', .35))
def sleeve_up():
    s.part('sleeve-r', 'M437,412 C424,382 412,344 405,300 C422,288 444,281 466,282 C466,292 470,302 478,308 C482,344 468,386 437,412 Z', 'shirt',
        band('M405,304 C422,292 444,285 468,286', 'shirt2', 17)+dark('M486,300 L464,320 C462,350 450,378 428,396 L436,420 L490,400Z', .25)+light('M415,316 C418,338 424,356 432,372 C432,350 428,332 424,312Z', .35))
sleeves = moved(bent, sleeve_down)+moved(bent, sleeve_up)

# ---------- head: same drawing, with a blink
SKULL = 311                                  # the head turns where the neck enters it
HEAD = spine(SKULL)
def on_neck(c): return joint('head', HEAD, T(*HEAD, R(HIGH, '<g transform="translate(0 -63) scale(.89)">%s</g>' % c)))
back = capture(ns['head_back'], s)
n = len(s.b); ns['head_front'](s, 'calm'); parts = s.b[n:]; del s.b[n:]
for i, x in enumerate(parts):
    if re.match(r'<g transform="translate\(-?36 13\) scale', x):
        parts[i] = x+T(0, 4, '<g class="fb-al-eye">'+T(0, -4, '@'))[:-len('@'+'</g>'*2)]
        j = parts.index('</g>', i); parts[j] = '</g>'*4
face = '\n'.join(parts)
neck = moved(bent, ns['neck'], s)

# ---------- number, set along the trunk
NUM = bent(517, 441); NLEAN = lean(HEM-441)
number = T(*NUM, R(NLEAN, '<g class="fb-unmirror">%s</g>' % capture(ns['text'], s, 0, None, 31)))

figure = (legs+capture(shorts)
    + chain(on_neck(back)+raised+neck, slice_)
    + chain(hanging+sleeves+on_neck(face), before=lambda k: number if k == 7 else ''))
shadow = '<path d="M362,937 C390,924 456,924 484,935 C458,949 390,950 362,937Z M550,935 C578,924 644,924 672,937 C644,950 576,949 550,935Z" fill="%s" fill-opacity=".3"/>' % SH

# ---------- motion: 0 % = deepest (end of the breath out), 46-52 % = longest (end of the breath in)
def kf(name, deep, long, late=0, fn='rotate(%sdeg)'):
    v = lambda q: q if isinstance(q, str) else fn % q
    return '@keyframes fb-al-%s{0%%,%d%%,100%%{transform:%s}%d%%,%d%%{transform:%s}}' % (name, 5+late, v(deep), 46+late, 52+late, v(long))
D = .085                                      # degrees per joint of the trunk, each way
MOVES = [kf('j', 'rotate(%sdeg)' % D, 'translate(.1px,-.4px) rotate(%sdeg)' % -D),
    kf('head', .3, -.3, 3), kf('r', .9, -.9, 1), kf('r-fo', .6, -1.2, 3), kf('r-ha', 1.5, -2.5, 6),
    kf('h', -1.4, 1, 1), kf('h-fo', .6, -.8, 4), kf('h-ha', 1.5, -2, 7)]
MOVES += [kf('w%d' % k, 1, round(1+.002*k, 3), fn='scaleX(%s)') for k in range(1, WIDE+1)]
MOVES.append('@keyframes fb-al-eye{0%,29%,32%,80%,83%,100%{transform:scaleY(1)}30%,31%,81%,82%{transform:scaleY(.08)}}')
names = [re.match(r'@keyframes fb-al-([\w-]+)', m)[1] for m in MOVES]
CSS = '\n'.join([','.join('.fb-al-'+n for n in names)+'{animation:6s cubic-bezier(.42,0,.58,1) infinite;transform-origin:0 0}',
    ''.join('.fb-al-%s{animation-name:fb-al-%s}' % (n, n) for n in names), '.fb-unmirror{transform-origin:0px 0}']+MOVES)
SHIFT = -24                                  # the lean fills the right half, so he stands left of the middle
svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="104 -18 826 1000" stroke-linejoin="round" stroke-linecap="round"><style>%s</style><defs>\n<pattern id="%sdots" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="4.5" cy="4.5" r="2.5" fill="%s"/></pattern>\n%s</defs><g aria-hidden="true">%s</g></svg>\n' % (
    CSS, ID, SH, '\n'.join(s.defs), mat+T(SHIFT, 0, shadow+figure))
open(OUT, 'w').write(svg)
print(len(svg.encode()), 'bytes')
