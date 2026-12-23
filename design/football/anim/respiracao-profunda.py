"""Respiração profunda: front view, hands on the lower ribs, one breath per 10 s loop.

Run from design/football:  python3 anim/respiracao-profunda.py
Head, neck, shirt, sleeve and leg come from comic-src; shorts, arms and hands are drawn here.
Everything moves with one progress value: 0 = ribs at rest, 1 = lungs full.
"""
import math, re
OUT = '../../src/assets/football/respiracao-profunda.svg'
ID = 'respiracao-profunda-'

# The drawing helpers and parts, without the calls that write the comic poses.
ns = {}
exec(open('comic-src/build.py').read().split('exec(open(')[0], ns)
exec(open('comic-src/head.py').read(), ns)
exec(open('comic-src/poses.py').read().replace('\nhero();balance();superh()', '\n'), ns)
S, INK, SH, V, dark, light, ink, solid, band = (ns[k] for k in 'S INK SH V dark light ink solid band'.split())
poses = open('comic-src/poses.py').read()

def capture(f, *a):
    """What a part function would add, as one string."""
    n = len(s.b); f(*a); out = s.b[n:]; del s.b[n:]
    return '\n'.join(out)
def statement(start, name):
    """One s.part(...) call out of a finished pose."""
    i = poses.index("s.part('%s'" % name, poses.index('def %s():' % start))
    depth, j = 0, i
    while True:
        depth += {'(': 1, ')': -1}.get(poses[j], 0); j += 1
        if poses[j-1] == ')' and depth == 0: return poses[i:j]
def reuse(start, name): return capture(lambda: exec(statement(start, name), {**ns, 's': s}))
def T(x, y): return '<g transform="translate(%s %s)">' % (round(x, 2), round(y, 2))
MIRROR = '<g transform="translate(1034 0) scale(-1 1)">'

s = S('x', ''); s.p = ID
CX = 517

# ---------- joints (viewer's left arm; the other one is its mirror image)
SHO, UP, FO = (434, 352), 138, 104          # shoulder, upper arm, forearm
WR0, WR1 = (433, 506), (402, 502)           # wrist at rest and with full lungs
HAND0, HAND1 = 4, 7                        # slope of the hand on the ribs
def ik(w):
    dx, dy = w[0]-SHO[0], w[1]-SHO[1]; d = math.hypot(dx, dy)
    a = math.atan2(dy, dx) + math.acos((UP*UP + d*d - FO*FO)/(2*UP*d))
    e = (SHO[0]+UP*math.cos(a), SHO[1]+UP*math.sin(a))
    return math.degrees(a), math.degrees(math.atan2(w[1]-e[1], w[0]-e[0]))
(u0, f0), (u1, f1) = ik(WR0), ik(WR1)

# ---------- ribs: the shirt side is cut in horizontal bands. Each band is stretched
# sideways away from its own slanted hinge line; the hinges join up, so the outline
# stays one line, and one keyframe drives them all.
STRETCH = .13
NODES = [(330, 0), (345, 1), (367, 4), (390, 12), (414, 21), (440, 28), (470, 31), (500, 28), (526, 20), (550, 10), (570, 4), (590, 2)]
def edge(y, side):
    pts = [(303, 430), (412, 444), (460, 447), (510, 445), (590, 435)] if side < 0 else [(303, 604), (412, 591), (460, 589), (510, 591), (590, 603)]
    for (a, p), (b, q) in zip(pts, pts[1:]):
        if a <= y <= b: return p+(q-p)*(y-a)/(b-a)
def ribs(content):
    o = []
    for side in (-1, 1):
        for (ya, da), (yb, db) in zip(NODES, NODES[1:]):
            ha, hb = edge(ya, side)-side*da/STRETCH, edge(yb, side)-side*db/STRETCH
            k = (hb-ha)/(yb-ya); c = ha-k*ya
            # A band ends at its hinge, where nothing moves, or near the middle of the plain red front.
            ia, ib = (min(v, 534) if side < 0 else max(v, 500) for v in (ha, hb))
            x = 380 if side < 0 else 654
            cid = ID+'b%d%s' % (ya, 'l' if side < 0 else 'r')
            s.defs.append('<clipPath id="%s"><path d="M%d,%s H%.1f L%.1f,%s H%dZ"/></clipPath>' % (cid, x, ya-.6, ia, ib, yb+.6, x))
            o.append('<g transform="matrix(1 0 %.4f 1 %.2f 0)"><g class="fb-rp-rib"><g transform="matrix(1 0 %.4f 1 %.2f 0)"><g clip-path="url(#%s)">%s</g></g></g></g>' % (k, c, -k, -c, cid, content))
    return ''.join(o)

# ---------- mat
t, b, h = 880, 962, 398
s.part('mat', 'M%d,%d H%d Q%d,%d %d,%d L%d,%d Q%d,%d %d,%d H%d Q%d,%d %d,%d L%d,%d Q%d,%d %d,%dZ' % (
    CX-h+88, t, CX+h-88, CX+h-72, t, CX+h-62, t+9, CX+h, b-10, CX+h+6, b, CX+h-6, b, CX-h+6, CX-h-6, b, CX-h, b-10, CX-h+62, t+9, CX-h+72, t, CX-h+88, t),
    '#8b8f98', light('M0,%d H680 L610,%d H0Z' % (t, b), .16)+dark('M0,%d H1024 V%d H0Z' % (b-9, b+5), .35))
s.add('<path d="M384,934 C414,920 484,920 512,926 C540,920 620,920 652,934 C620,950 560,950 517,942 C470,950 414,950 384,934Z" fill="%s" fill-opacity=".3"/>' % SH)

# ---------- back of the hair, legs, shorts, neck
s.add('<g class="fb-rp-head">'); s.g('hb', 'translate(517 192) scale(.89)'); ns['head_back'](s); s.end(); s.end()
leg = reuse('balance', 'leg-stand')
s.add('<g transform="translate(-39 0)">'+leg+'</g>')
s.add('<g transform="translate(1073 0) scale(-1 1)">'+leg+'</g>')
s.part('shorts', 'M442,540 C430,590 405,650 399,700 C430,713 474,714 502,705 C507,680 511,655 517,634 C523,655 527,680 532,705 C560,714 604,713 635,700 C629,650 608,590 592,535 Z', 'shorts',
    band('M399,700 C430,713 474,714 502,705 M532,705 C560,714 604,713 635,700', 'shirt2', 16)
    + dark('M430,560 H610 L616,592 L540,592 L500,584 L434,592Z', .32)
    + dark('M517,632 L496,656 L482,720 L508,720Z M640,600 L604,610 C614,650 604,690 592,720 L640,720Z M517,632 L540,656 L546,720 L528,720Z', .28)
    + light('M438,604 C430,634 424,660 421,682 L433,684 C436,656 442,626 449,602Z', .22),
    ink('M517,634 Q516,614 508,600 M522,626 Q542,620 554,606', 3.4))
ns['neck'](s)

# ---------- shirt
torso = capture(ns['torso'], s)
cut = torso.index('<path d="M485,304')
shirt, collar = torso[:cut], torso[cut:]
# this fold would cross the seam between the two halves: end it earlier
shirt = shirt.replace('C470,540 500,548 530,536 C510,556 480,562 450,578', 'C458,546 470,548 487,543 C478,556 466,564 450,578')
s.defs.append('<g id="%sshirt">%s</g>' % (ID, shirt))
use = '<use href="#%sshirt"/>' % ID
s.add(use+ribs(use)+collar)
s.add('<g class="fb-rp-chest">'+light('M463,372 Q482,360 506,366 Q486,374 474,394Z M571,372 Q552,360 528,366 Q548,374 560,394Z', .3)+'</g>')
s.add(T(517, 445)+'<g class="fb-rp-num">'); ns['text'](s, 0, None, 0, 80); s.add('</g></g>')

# ---------- arms
for i, d in (('up', 'M0,-20 C50,-25 100,-24 138,-22.500 A22.500 22.500 0 0 1 138,22.500 C100,26 50,27 0,24Z'),
             ('fo', 'M0,-22.500 C35,-26 70,-20 104,-14 A14 14 0 0 1 104,14 C70,19 35,25 0,22.500 A22.500 22.500 0 0 1 0,-22.500Z')):
    s.defs.append('<path id="%s%s" d="%s"/><clipPath id="%s%sc"><use href="#%s%s"/></clipPath>' % (ID, i, d, ID, i, ID, i))
def sil(i): return '<use href="#%s%s" transform="translate(1.5 2)" fill="%s" stroke="%s" stroke-width="8.5"/>' % (ID, i, INK, INK)
def skin(i, inside): return '<use href="#%s%s" style="fill:%s"/><g clip-path="url(#%s%sc)">%s</g>' % (ID, i, V['skin'], ID, i, inside)
# hand lying flat on the ribs, seen from its back: fingers to the middle, thumb up
s.digits('M-6,-13 C10,-18 24,-20 36,-17 C44,-8 46,8 40,20 C26,22 8,17 -6,12Z',
    [('M34,-11 L68,-10', 12), ('M36,0 L74,2', 12), ('M35,10 L70,14', 12), ('M32,17 L59,24', 10.5), ('M14,-10 Q24,-26 42,-32', 12.5)],
    ink('M42,-5.500 L64,-4.500 M42,5 L66,8 M38,14.500 L58,19', 2.8)+dark('M-4,11 C10,10 26,14 40,15 L61,21 L58,28 L36,21 C22,21 8,17 -4,12Z', .22))
hand = s.b.pop()
cutat = hand.index('<g style=')
hink, hskin = hand[:cutat], hand[cutat:]
def chain(up, fo, ha):
    return up+T(UP, 0)+'<g class="fb-rp-fo">'+fo+T(FO, 0)+'<g class="fb-rp-ha">'+ha+'</g></g></g></g>'
arm = (T(*SHO)+'<g class="fb-rp-up">'+chain(sil('up'), sil('fo'), hink)
    + chain(skin('up', dark('M0,-30 H76 L64,30 H0Z', .28)+dark('M40,-30 H170 V-12 C130,-8 90,-10 40,-14Z', .22)),
            skin('fo', dark('M-30,30 V12 C20,13 64,8 102,13 V30Z', .22)+light('M4,-14 C30,-18 60,-13 84,-9 C60,-8 30,-8 4,-14Z', .4)), hskin)
    + '</g></g>')
sleeve = T(*SHO)+'<g class="fb-rp-sl">'+T(-SHO[0], -SHO[1])+reuse('hero', 'sleeve-l')+'</g></g></g>'
for m in ('<g>', MIRROR): s.add(m+arm+sleeve+'</g>')

# ---------- head: same face, eyes closed, a second mouth for the exhale
n = len(s.b); ns['head_front'](s, 'calm'); parts = s.b[n:]; del s.b[n:]
i = next(k for k, x in enumerate(parts) if x.startswith('<g transform="translate(-36 13)'))
j = next(k for k, x in enumerate(parts) if 'M2,28 L13,47' in x)
lids = ''.join('<g transform="translate(%d 13) scale(%d 1)">' % (x, m)
    + dark('M-22,3 C-16,-12 12,-14 21,2 C12,13 -12,14 -22,3Z', .13)
    + solid('M-25,0 C-14,13 10,14 23,1 L25,4 C12,20 -14,19 -27,5Z')
    + ink('M-20,10 L-25,16 M-11,14 L-14,21', 3)+'</g>' for x, m in ((-36, 1), (36, -1)))
parts[i:j] = [lids]
k = next(k for k, x in enumerate(parts) if 'M-22,65' in x)
parts[k] = ('<g class="fb-rp-smile">'+parts[k]+'</g>'+T(3, 68)+'<g class="fb-rp-purse">'
    + '<ellipse rx="8" ry="6" fill="#d98a72" stroke="%s" stroke-width="3.6"/><ellipse cy=".3" rx="3.400" ry="2" fill="#6d1524"/>' % INK
    + ink('M-6,13 Q0,15 6,13', 2.6)+'</g></g>')
k = next(k for k, x in enumerate(parts) if 'M-64,-31' in x)
parts[k] = solid('M-62,-25 C-50,-41 -30,-43 -10,-32 L-12,-25 C-30,-34 -48,-33 -62,-25Z M62,-25 C50,-41 30,-43 10,-32 L12,-25 C30,-34 48,-33 62,-25Z')
s.add('<g class="fb-rp-head">'); s.g('head', 'translate(517 192) scale(.89)'); s.b += parts; s.end(); s.end()

# ---------- air: tapered streaks that slide along their own arc (a rotation about its centre)
def streak(r, head, length, w):
    """Comma shape on radius r: arrow tip at angle `head`, thin tail `length` degrees behind it."""
    P = lambda rr, a: '%.1f,%.1f' % (rr*math.cos(math.radians(a)), rr*math.sin(math.radians(a)))
    mid, c, back = head-length/2, math.cos(math.radians(length/2)), math.copysign(math.degrees(2.6*w/r), length)
    return '<path d="M%s Q%s %s L%s %s %s %s Q%s %sZ"/>' % (P(r, head-length), P((r+w*.4)/c, mid), P(r+w*.8, head-back),
        P(r+w*2, head-back*1.15), P(r, head), P(r-w*2, head-back*1.15), P(r-w*.8, head-back), P((r-w*.4)/c, mid), P(r, head-length))
# name, circle centre, radius, start and end angle of the tip, streak length, half width
AIR = [('i1', (400, 706), 470, 248, 279, 16, 9.5), ('i2', (470, 560), 302, 231, 269, 23, 9),
       ('o1', (395, 115), 158, 97, 147, 42, 9.5), ('o2', (395, 110), 198, 92, 138, 31, 9)]
for m in ('<g>', MIRROR):
    s.add(m+'<g fill="#fff" stroke="%s" stroke-width="4">' % INK)
    for n, c, r, a0, a1, l, w in AIR:
        s.add(T(*c)+'<g class="fb-rp-air fb-rp-%s">' % n+streak(r, a0, math.copysign(l, a1-a0), w)+'</g></g>')
    s.add('</g></g>')

# ---------- motion
REST, FULL = '0%,4%,94%,100%', '42%,48%'
def kf(n, a, b): return '@keyframes fb-rp-%s{%s{transform:%s}%s{transform:%s}}' % (n, REST, a, FULL, b)
def rot(a): return 'rotate(%.2fdeg)' % a
def flow(n, a0, a1, start, end, count, fade, gap=.08):
    """`count` passes of one streak; it jumps back while it is invisible."""
    turn, step, o = a1-a0, (end-start)/count, ['0%%,%.1f%%{transform:rotate(0deg);opacity:0}' % start]
    for q in range(count):
        a = start+q*step; z = a+step*(1-gap)
        at = lambda f: '%.2f%%{transform:%s;opacity:%s}' % (a+(z-a)*f, rot(turn*f), 0 if f in (0, 1) else 1)
        if q: o.append(at(0))
        o += [at(fade[0]), at(fade[1]), at(1)]
    o.append('100%{transform:rotate(0deg);opacity:0}')
    return '@keyframes fb-rp-%s{%s}' % (n, ''.join(o))
# fully visible between these fractions of a pass: up to the nose, and right from the mouth
IN, EX = (.25, .86), (.12, .72)
A = {n: (a0, a1) for n, c, r, a0, a1, l, w in AIR}
CSS = '\n'.join([
    '.fb-rp-rib,.fb-rp-num,.fb-rp-chest,.fb-rp-head,.fb-rp-up,.fb-rp-fo,.fb-rp-ha,.fb-rp-sl,.fb-rp-smile,.fb-rp-purse,.fb-rp-air{animation:10s cubic-bezier(.42,0,.58,1) infinite;transform-origin:0 0}',
    ''.join('.fb-rp-%s{animation-name:fb-rp-%s}' % (n, n) for n in 'rib num chest head up fo ha sl smile purse'.split()),
    ''.join('.fb-rp-%s{animation-name:fb-rp-%s;animation-timing-function:linear}' % (n, n) for n in A),
    kf('rib', 'scaleX(1)', 'scaleX(%s)' % (1+STRETCH)),
    kf('num', 'translate(0,0) scale(1)', 'translate(0,-5px) scale(1.06)'),
    kf('head', 'translate(0,0)', 'translate(0,-3px)'),
    kf('up', rot(u0), rot(u1)), kf('fo', rot(f0-u0), rot(f1-u1)), kf('ha', rot(HAND0-f0), rot(HAND1-f1)),
    kf('sl', rot(3), rot(3+(u1-u0)*.65)),
    '@keyframes fb-rp-chest{%s{opacity:0}%s{opacity:1}}' % (REST, FULL),
    '@keyframes fb-rp-smile{0%,48%,94%,100%{opacity:1}50%,92%{opacity:0}}',
    '@keyframes fb-rp-purse{0%,48%,94%,100%{opacity:0;transform:scale(.5)}50%,92%{opacity:1;transform:scale(1)}}',
    flow('i1', *A['i1'], 5, 41, 3, IN), flow('i2', *A['i2'], 9, 41, 3, IN),
    flow('o1', *A['o1'], 50, 92, 3, EX), flow('o2', *A['o2'], 54, 92, 3, EX)])

VIEW = '104 34 826 948'
svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" stroke-linejoin="round" stroke-linecap="round"><style>%s</style><defs>\n<pattern id="%sdots" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="4.5" cy="4.5" r="2.5" fill="%s"/></pattern>\n%s</defs><g aria-hidden="true">%s</g></svg>\n' % (
    VIEW, CSS, ID, SH, '\n'.join(s.defs), '\n'.join(s.b))
open(OUT, 'w').write(svg)
print(len(svg.encode()), 'bytes; upper arm %.1f -> %.1f, forearm %.1f -> %.1f' % (u0, u1, f0, f1))
# the hand must ride on the shirt: wrist position half-way against the straight line
for p in (.25, .5, .75):
    a, f = math.radians(u0+(u1-u0)*p), math.radians(f0+(f1-f0)*p)
    w = SHO[0]+UP*math.cos(a)+FO*math.cos(f), SHO[1]+UP*math.sin(a)+FO*math.sin(f)
    print('wrist slip at %s: %.2f, %.2f' % (p, w[0]-WR0[0]-(WR1[0]-WR0[0])*p, w[1]-WR0[1]-(WR1[1]-WR0[1])*p))
