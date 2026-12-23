"""Crescer até ao teto: front view, standing, a golden thread draws him taller. 10 s loop.

Run from design/football:  python3 anim/crescer-ate-ao-teto.py
Head, neck, shirt and number come from comic-src; slim legs, shorts, hanging arms and
the thread are drawn here. Every moving part is computed from the same two values per
keyframe (grow, breath), so the joints stay closed between keyframes as well.
"""
import math
OUT = '../../src/assets/football/crescer-ate-ao-teto.svg'
ID = 'crescer-ate-ao-teto-'

ns = {}
exec(open('comic-src/build.py').read().split('exec(open(')[0], ns)
exec(open('comic-src/head.py').read(), ns)
exec(open('comic-src/poses.py').read().replace('\nhero();balance();superh()', '\n'), ns)
S, INK, SH, V, dark, light, ink, solid, band = (ns[k] for k in 'S INK SH V dark light ink solid band'.split())

def capture(f, *a):
    """What a drawing function would add, as one string."""
    n = len(s.b); f(*a); out = s.b[n:]; del s.b[n:]
    return '\n'.join(out)
def group(name, x, y, content):
    """An animated group whose origin is the point x, y of the drawing."""
    return '<g transform="translate(%s %s)"><g class="fb-ct-%s"><g transform="translate(%s %s)">%s</g></g></g>' % (x, y, name, -x, -y, content)
MIRROR = '<g transform="translate(1034 0) scale(-1 1)">'
def both(x): return '<g>'+x+'</g>'+MIRROR+x+'</g>'

s = S('x', ''); s.p = ID
CX, SOLE, HIP, NECK = 517, 936, 566, 308

# ---------- movement: (per cent, grow 0..1, breath 0..1). He grows with the breath in.
BEATS = [(0, 0, 0), (2, 0, 0), (16, 1, .9), (35, .97, 0), (54, 1, 1), (73, .97, 0), (89, 1, .9), (92, 1, .8), (100, 0, 0)]
def mix(a, b, t): return a+(b-a)*t
def state(g, b):
    leg = mix(.98, 1.02, g)                           # knees: from a little soft to straight
    hip = -(SOLE-590)*(leg-1)                         # what the pelvis gains
    ty, tx = mix(.987, 1.055, g), mix(.99, 1, g)+.055*b  # spine: longer; ribs: wider with the breath
    top = lambda y: (y-HIP)*(ty-1)
    neck = mix(8, -15, g)                             # head away from the collar
    tilt = mix(3.4, 0, g)
    crown = hip+top(NECK)+neck
    return dict(leg=leg, hip=hip, tx=tx, ty=ty, top=top, neck=neck, tilt=tilt, crown=crown)
def kf(name, f):
    steps = {}
    for p, g, b in BEATS: steps.setdefault(f(state(g, b), g, b), []).append('%d%%' % p)
    return '@keyframes fb-ct-%s{%s}' % (name, ''.join('%s{transform:%s}' % (','.join(k), v) for v, k in steps.items()))
def move(x, y): return 'translate(%.2fpx,%.2fpx)' % (x, y)

# ---------- mat
t, b, h = 880, 962, 350
s.part('mat', 'M%d,%d H%d Q%d,%d %d,%d L%d,%d Q%d,%d %d,%d H%d Q%d,%d %d,%d L%d,%d Q%d,%d %d,%dZ' % (
    CX-h+88, t, CX+h-88, CX+h-72, t, CX+h-62, t+9, CX+h, b-10, CX+h+6, b, CX+h-6, b, CX-h+6, CX-h-6, b, CX-h, b-10, CX-h+62, t+9, CX-h+72, t, CX-h+88, t),
    '#8b8f98', light('M0,%d H680 L610,%d H0Z' % (t, b), .16)+dark('M0,%d H1024 V%d H0Z' % (b-9, b+5), .35))
s.add('<path d="M390,934 C414,921 478,921 512,927 C546,921 620,921 644,934 C616,949 560,949 517,942 C474,949 418,949 390,934Z" fill="%s" fill-opacity=".3"/>' % SH)
mat = '\n'.join(s.b); s.b.clear()

# ---------- slim legs, toes a little outwards
leg = capture(s.part, 'leg', 'M438,660 C438,695 438,715 439,732 C439,750 435,762 435,780 C435,815 441,845 441,872 C440,890 426,905 419,919 C414,930 420,937 429,935 C432,941 440,942 444,938 C448,944 456,945 460,940 C465,948 482,949 485,934 C487,915 481,896 478,872 C480,838 487,808 487,778 C487,760 494,748 495,730 C497,710 499,690 499,660 Z', 'skin',
    dark('M420,650 H520 V715 L480,710 L420,717Z', .3)
    + dark('M510,700 C486,760 482,820 468,872 C472,892 474,916 466,948 L500,948 L510,700Z', .26)
    + light('M442,762 C441,796 448,832 450,856 C441,830 436,790 442,762Z', .4),
    ink('M452,731 Q462,740 477,734 M430,934 Q431,926 436,920 M444,937 Q444,928 448,920 M460,939 Q459,928 462,918 M469,938 Q468,930 474,930 Q480,930 480,937', 3))

# feet as wide as the shoulders: the leg leans out from the hip
leg = '<g transform="matrix(1 0 -.036 1 23.8 0)">'+leg+'</g>'

# ---------- shorts
shorts = capture(s.part, 'shorts', 'M443,540 C437,590 428,645 425,692 C450,704 482,705 508,697 C510,672 513,652 517,636 C521,652 524,672 526,697 C552,705 584,704 609,692 C606,645 600,590 592,535 Z', 'shorts',
    band('M425,692 C450,704 482,705 508,697 M526,697 C552,705 584,704 609,692', 'shirt2', 15)
    + dark('M430,560 H610 L612,592 L540,592 L500,584 L434,592Z', .32)
    + dark('M517,632 L498,656 L488,712 L511,712Z M620,600 L590,610 C592,650 586,690 576,712 L620,712Z M517,632 L536,656 L540,712 L524,712Z', .28)
    + light('M448,604 C443,634 440,656 438,676 L449,678 C451,654 454,626 458,602Z', .22),
    ink('M517,636 Q516,614 508,600 M522,628 Q542,622 554,608', 3.4))

# ---------- hanging arm (viewer's left; the other one is its mirror image)
def draw_arm():
    # shoulder to finger tips in one outline: four fingers, the thumb in front of them
    s.part('arm', 'M412,360 C405,400 394,445 391,480 C386,512 387,556 390,584 C387,600 380,612 380,632 L382,652 C383,661 390,662 392,656 C392,675 401,677 403,669 C404,681 413,680 414,669 C414,674 422,673 422,662 L421,642 C428,645 433,638 432,628 C431,612 419,602 415,586 C420,558 431,532 432,496 C437,455 450,410 460,372 Z', 'skin',
        dark('M390,350 H470 V446 L430,440 L390,428Z', .28)+dark('M470,400 C430,430 424,520 404,592 C410,610 418,620 416,650 L434,650 L440,600 L470,440Z', .22)
        + light('M399,476 C393,506 393,530 394,556 C399,530 402,504 399,476Z', .4),
        ink('M392,656 L391,628 M403,669 L401.500,626 M414,669 L411.500,628 M421,643 Q416,630 417,615', 2.8))
arm = capture(draw_arm)
sleeve = capture(s.part, 'sleeve', 'M456,314 C414,320 401,350 388,424 C402,435 426,440 447,436 C451,410 458,385 458,360 Z', 'shirt',
    band('M388,420 C404,431 428,436 450,431.500', 'shirt2', 17)+dark('M464,340 L441,360 L428,450 L466,450Z', .25)
    + light('M424,333 C411,346 404,368 399,390 C413,372 421,354 424,333Z', .35))

# ---------- shirt, neck, number
torso = capture(ns['torso'], s)
neck = capture(s.part, 'neck', 'M492,230 L491,284 C486,300 474,308 464,314 Q490,346 517,350 Q544,346 570,314 C560,308 548,300 543,284 L542,230Z', 'skin',
    dark('M480,220 H560 V303 L540,294 Q514,297 488,276Z', .32))
kit = capture(ns['text'], s, 517, 384, 472).replace(' class="kit-name"', '')

# ---------- head: the calm face with a blink
back = '<g transform="translate(517 192) scale(.89)">'+capture(ns['head_back'], s)+'</g>'
n = len(s.b); ns['head_front'](s, 'calm'); parts = s.b[n:]; del s.b[n:]
i = next(k for k, x in enumerate(parts) if x.startswith('<g transform="translate(-36 13)'))
j = next(k for k, x in enumerate(parts) if 'M2,28 L13,47' in x)
parts[i:j] = [group('eye', 0, 16, ''.join(parts[i:j]))]
head = '<g transform="translate(517 192) scale(.89)">'+'\n'.join(parts)+'</g>'

# ---------- golden thread: short upright pieces. Each is only shifted and skewed, which keeps
# its width, so together they form a slack wave that goes straight when he is tall. The straight part above
# leaves the viewBox: the picture is overflow=visible, so in the app the thread reaches the screen's edge.
CROWN = (519, 80)
STEP, COUNT, AMP = 6, 24, 10
def wave(k): return AMP*min(1, (COUNT-k)/8)*math.sin(2*math.pi*k*STEP/96)   # dies out where the straight part begins
def slack(g): return (1-g)
def thread():
    lines = ''
    for col, w in ((INK, 14.5), ('#ffc21f', 8.5)):
        lines += '<g stroke="%s" stroke-width="%s" >' % (col, w)+''.join(
            '<g transform="translate(0 %d)"><path class="fb-ct-t%d" d="M0,0 V%s"/></g>' % (-k*STEP, k, -STEP) for k in range(COUNT))+'<path d="M0,%d V-1100"/></g>' % (-COUNT*STEP)
    knot = '<circle r="9.500" fill="#ffc21f" stroke="%s" stroke-width="4"/><circle cx="-3" cy="-3" r="2.600" fill="#fff"/>' % INK
    star = '<path d="M0,-17 Q2,-2 13,0 Q2,2 0,17 Q-2,2 -13,0 Q-2,-2 0,-17Z" fill="#fff6c8" stroke="%s" stroke-width="2.500"/>' % INK
    return lines+''.join('<g class="fb-ct-s%d">%s</g>' % (k, star) for k in (1, 2))+knot
rope = '<g transform="translate(%d %d)"><g class="fb-ct-rope">%s</g></g>' % (*CROWN, thread())

# ---------- upward chevrons beside him
chev = ''.join('<g transform="translate(308 %d)"><path class="fb-ct-c%d" d="M-34,16 L0,-18 L34,16 L34,30 L0,-4 L-34,30Z"/></g>' % (y, k)
               for k, y in ((1, 470), (2, 415), (3, 360)))
chev = both('<g fill="#fff" stroke="%s" stroke-width="4.500">%s</g>' % (INK, chev))

upper = (shorts + group('neck', CX, NECK, neck) + both(group('arm', 436, 356, arm)) + group('torso', CX, HIP, torso)
    + both(group('arm', 436, 356, sleeve)) + group('kit', CX, 440, '<g class="fb-unmirror">%s</g>' % kit)
    + group('head', CX, 290, head))
figure = group('sway', CX, SOLE, group('hip', CX, HIP, group('head', CX, 290, back)) + both(group('leg', 462, SOLE, leg))
    + group('hip', CX, HIP, upper) + rope)

# ---------- styles
def shine(n, start, count, step=20.5):
    """A glint that runs up the thread again and again while he is tall."""
    o = ['0%%,%s%%{transform:translateY(-12px) scale(.4);opacity:0}' % start]
    for q in range(count):
        a = start+q*step; at = lambda f, y, z, op: '%.1f%%{transform:translateY(%dpx) scale(%s);opacity:%s}' % (a+step*f, y, z, op)
        if q: o.append(at(0, -12, .4, 0))
        o += [at(.2, -34, 1, 1), at(.6, -78, 1, 1), at(.92, -118, .5, 0)]
    return '@keyframes fb-ct-%s{%s100%%{transform:translateY(-12px) scale(.4);opacity:0}}' % (n, ''.join(o))
def chevron(k):
    a = 2+k*2
    return '@keyframes fb-ct-c%d{0%%,%d%%{transform:translateY(34px);opacity:0}%d%%{opacity:1}%d%%{opacity:1}%d%%,99.9%%{transform:translateY(-34px);opacity:0}100%%{transform:translateY(34px);opacity:0}}' % (k, a, a+4, a+13, a+20)
def piece(k):
    def f(st, g, b):
        q = slack(max(0, min(1, (g-0)/.97))); x0, x1 = wave(k)*q, wave(k+1)*q
        return 'translateX(%.2fpx) skewX(%.2fdeg)' % (x0, -math.degrees(math.atan((x1-x0)/STEP)))
    return kf('t%d' % k, f)
names = 'sway hip leg torso neck arm kit head rope eye s1 s2 c1 c2 c3'.split()+['t%d' % k for k in range(COUNT)]
CSS = '\n'.join([
    ','.join('.fb-ct-'+n for n in names)+'{animation:10s cubic-bezier(.42,0,.58,1) infinite;transform-origin:0 0}',
    ''.join('.fb-ct-%s{animation-name:fb-ct-%s}' % (n, n) for n in names),
    '.fb-unmirror{transform-origin:517px 0}',
    '@keyframes fb-ct-sway{0%,16%,100%{transform:skewX(0)}30%{transform:skewX(.3deg)}52%{transform:skewX(-.3deg)}74%{transform:skewX(.25deg)}92%{transform:skewX(0)}}',
    kf('hip', lambda q, g, b: move(0, q['hip'])),
    kf('leg', lambda q, g, b: 'scaleY(%.4f)' % q['leg']),
    kf('torso', lambda q, g, b: 'scale(%.4f,%.4f)' % (q['tx'], q['ty'])),
    kf('neck', lambda q, g, b: move(0, q['top'](NECK))+' scaleY(%.3f)' % mix(1, 1.3, g)),
    kf('arm', lambda q, g, b: move((436-CX)*(q['tx']-1)+mix(3, 0, g), q['top'](356)+mix(1, 0, g))+' rotate(%.2fdeg)' % (mix(-1.6, .2, g)+.7*b)),
    kf('kit', lambda q, g, b: move(0, q['top'](440))+' scale(%.3f)' % (1+.04*b)),
    kf('head', lambda q, g, b: move(0, q['top'](NECK)+q['neck'])+' rotate(%.2fdeg)' % q['tilt']),
    kf('rope', lambda q, g, b: move(math.sin(math.radians(q['tilt']))*(290-CROWN[1]), q['crown'])),
    '@keyframes fb-ct-eye{0%,26%,28.4%,60%,62.4%,95%,97.4%,100%{transform:scaleY(1)}27.2%,61.2%,96.2%{transform:scaleY(.08)}}',
    shine('s1', 8, 4), shine('s2', 18.25, 3), *map(chevron, (1, 2, 3)), *map(piece, range(COUNT))])

VIEW = '156 -52 722 1024'
svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" overflow="visible" stroke-linejoin="round" stroke-linecap="round"><style>%s</style><defs>\n<pattern id="%sdots" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="4.5" cy="4.5" r="2.5" fill="%s"/></pattern>\n%s</defs><g aria-hidden="true">%s</g></svg>\n' % (
    VIEW, CSS, ID, SH, '\n'.join(s.defs), mat+chev+figure)
open(OUT, 'w').write(svg)
low, tall = state(0, 0)['crown'], state(1, 1)['crown']
print(len(svg.encode()), 'bytes; grows %.1f units, %.1f %% of his height' % (low-tall, (low-tall)/(SOLE-57)*100))
