"""Equilíbrio numa perna: front view on one leg, keeping his balance. 6 s loop.

Run from design/football:  python3 anim/equilibrio-numa-perna.py
The pose is `balance` from comic-src with slimmer legs. The app mirrors the whole
picture for the other leg; `fb-unmirror` is what has to stay readable then.
"""
import re
OUT = '../../src/assets/football/equilibrio-numa-perna.svg'
ID = 'equilibrio-numa-perna-'

ns = {}
exec(open('comic-src/build.py').read().split('exec(open(')[0], ns)
exec(open('comic-src/head.py').read(), ns)
exec(open('comic-src/poses.py').read().replace('\nhero();balance();superh()', '\n'), ns)
S, SH, dark, light, ink, solid, band = (ns[k] for k in 'S SH dark light ink solid band'.split())
poses = open('comic-src/poses.py').read()
body = poses[poses.index('def balance():'):poses.index('# ---------- hero')]

def piece(start, end):
    """Lines of the finished pose, from one marker up to the next."""
    i = body.index(start); return body[i:body.index(end, i)]
def run(code):
    code = '\n'.join(l[2:] for l in ('  '+code.lstrip()).split('\n'))
    n = len(s.b); exec(code, {**ns, 's': s}); out = s.b[n:]; del s.b[n:]
    return '\n'.join(out)
def group(name, x, y, content):
    return '<g transform="translate(%s %s)"><g class="fb-eq-%s"><g transform="translate(%s %s)">%s</g></g></g>' % (x, y, name, -x, -y, content)

s = S('x', ''); s.p = ID
# the mat of respiracao-profunda.py, so that both fit the same view
CX, t, b, h = 517, 880, 962, 398
s.part('mat', 'M%d,%d H%d Q%d,%d %d,%d L%d,%d Q%d,%d %d,%d H%d Q%d,%d %d,%d L%d,%d Q%d,%d %d,%dZ' % (
    CX-h+88, t, CX+h-88, CX+h-72, t, CX+h-62, t+9, CX+h, b-10, CX+h+6, b, CX+h-6, b, CX-h+6, CX-h-6, b, CX-h, b-10, CX-h+62, t+9, CX-h+72, t, CX-h+88, t),
    '#8b8f98', light('M0,%d H680 L610,%d H0Z' % (t, b), .16)+dark('M0,%d H1024 V%d H0Z' % (b-9, b+5), .35))
mat = '\n'.join(s.b); s.b.clear()
n = len(s.b)
s.part('leg-stand', 'M460,670 C461,705 464,722 465,742 C461,778 474,830 481,876 C480,892 464,904 458,918 C453,930 459,938 468,935 C472,942 481,943 486,938 C490,945 499,946 504,940 C510,948 531,948 534,932 C536,912 523,892 517,872 C519,830 523,790 519,750 C516,730 518,705 518,670 Z', 'skin',
    dark('M440,660 H540 V708 L500,703 L446,708Z', .3)+dark('M530,700 C512,760 514,820 501,870 C508,890 516,910 512,944 L545,944 V700Z', .26)+light('M470,762 C470,800 479,830 485,854 C474,830 466,790 470,762Z', .4),
    ink('M476,728 Q485,737 499,733 M468,934 Q469,926 474,920 M486,937 Q485,928 489,920 M504,939 Q502,928 505,918 M514,938 Q513,930 519,930 Q526,930 526,937', 3))
# The sole lies along the standing leg, toes down; the ankle is the thinnest place.
s.part('leg-up', 'M650,592 C684,588 706,604 710,626 C713,645 699,659 680,670 C646,690 606,712 574,738 C565,746 559,757 557,771 C555,793 554,808 550,824 C549,833 543,835 540,830 C537,837 531,837 529,831 C524,834 519,829 519,822 C518,800 520,776 517,755 C515,739 524,728 538,721 C570,703 604,682 628,651 Z', 'skin',
    dark('M640,570 L684,580 L664,660 L600,692 L610,640Z', .28)+dark('M722,638 C690,662 632,684 590,716 C566,734 548,752 545,790 L541,840 L600,840 L740,690Z', .24)+light('M690,606 C703,613 706,626 702,634 C697,621 694,613 690,606Z', .5),
    ink('M529,830 Q528,823 530,817 M540,829 Q539,822 542,816 M549,741 Q557,744 559,752 M678,656 Q687,649 687,640', 2.8))
s.part('shorts-shape', 'M442,540 C438,600 441,650 446,690 C470,701 504,701 527,691 C528,668 531,645 538,628 C572,640 610,650 644,660 C663,644 676,622 682,600 C650,590 620,570 598,535 Z', 'shorts',
    band('M446,690 C470,701 504,701 527,691 M644,660 C663,644 676,622 682,600', 'shirt2', 15)
    + dark('M430,560 H610 L620,590 L540,592 L500,584 L440,592Z', .32)+dark('M538,626 L518,640 L509,708 L538,708Z M538,626 L600,628 L662,640 L644,672Z', .3)
    + light('M451,600 C448,630 450,655 453,670 L462,670 C458,650 458,620 461,598Z M610,574 L668,596 L664,606 L618,588Z', .22),
    ink('M538,628 Q534,610 523,600 M544,620 Q564,616 578,604', 3.4))
legs = '\n'.join(s.b[n:]); del s.b[n:]

neck = run('  neck(s)\n')
arms = run(piece("for lab,m in(('arm-l'", '  torso(s)'))
torso = run('  torso(s)\n')
sleeves = run(piece("for lab,m in(('sleeve-l'", '  text(s,517'))
kit = run('  text(s,517,384,472)\n').replace(' class="kit-name"', '')
back = run(piece("s.g('head-back'", "  s.g('legs')"))
head = run("  s.g('head','translate(517 192) scale(.89)'); head_front(s,'calm'); s.end()\n")

def halves(x):
    """The two mirrored groups a loop in the pose draws, left one first."""
    cut = [m.start() for m in re.finditer(r'<g id="%s(?:arm|sleeve)-[lr]"' % ID, x)]
    return x[cut[0]:cut[1]], x[cut[1]:]
(arm_l, arm_r), (sl_l, sl_r) = halves(arms), halves(sleeves)

# Seen from the front the whole body tips over the standing foot, the arms answer.
upper = (group('head', 517, 300, back) + neck + group('al', 436, 356, arm_l) + group('ar', 598, 356, arm_r) + torso
    + group('al', 436, 356, sl_l) + group('ar', 598, 356, sl_r)
    + '<g class="fb-unmirror">%s</g>' % kit + group('head', 517, 300, head))
figure = group('sway', 494, 930, legs + group('chest', 517, 560, upper))
shadow = '<path d="M436,936 C466,923 552,923 592,934 C562,949 466,951 436,936Z" fill="%s" fill-opacity=".3"/>' % SH

def kf(name, steps): return '@keyframes fb-eq-%s{%s}' % (name, ''.join('%s{transform:%s}' % (k, v) for k, v in steps))
r = lambda a: 'rotate(%sdeg)' % a
CSS = '\n'.join([
    '.fb-eq-sway,.fb-eq-chest,.fb-eq-head,.fb-eq-al,.fb-eq-ar{animation:6s cubic-bezier(.45,0,.55,1) infinite;transform-origin:0 0}',
    ''.join('.fb-eq-%s{animation-name:fb-eq-%s}' % (n, n) for n in 'sway chest head al ar'.split()),
    '.fb-unmirror{transform-origin:517px 0}',
    kf('sway', [('0%,100%', r(-.9)), ('22%', r(1.1)), ('38%', r(.2)), ('55%', r(1.5)), ('78%', r(-1.4))]),
    kf('chest', [('0%,100%', r(.8)+' scale(1)'), ('22%', r(-1.1)+' scale(1.006,1.012)'), ('38%', r(0)+' scale(1.008,1.016)'), ('55%', r(-1.7)+' scale(1)'), ('78%', r(1.6)+' scale(1.006,1.012)')]),
    kf('head', [('0%,100%', r(.6)), ('22%', r(-.8)), ('55%', r(-1.6)), ('78%', r(1.6))]),
    kf('al', [('0%,100%', r(-3)), ('22%', r(4)), ('38%', r(1)), ('55%', r(9)), ('78%', r(-7))]),
    kf('ar', [('0%,100%', r(-3)), ('22%', r(3)), ('38%', r(0)), ('55%', r(7)), ('78%', r(-9))])])
svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="104 34 826 948" stroke-linejoin="round" stroke-linecap="round"><style>%s</style><defs>\n<pattern id="%sdots" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="4.5" cy="4.5" r="2.5" fill="%s"/></pattern>\n%s</defs><g aria-hidden="true">%s</g></svg>\n' % (
    CSS, ID, SH, '\n'.join(s.defs), mat+shadow+figure)
open(OUT, 'w').write(svg)
print(len(svg.encode()), 'bytes')
