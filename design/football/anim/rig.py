import re
src=open('comic/superhomem.svg').read()
INK='#17121c';SK='style="fill:var(--skin,#eeb48c)"';SH='#1c0a3a'
def grab(a,b): i=src.index(a, 0 if a=='<defs>' else src.index('</defs>')); return src[i:src.index(b,i)]
defs=grab('<defs>','</defs>')+'''
<path id="shorts" d="M0,-67 C50,-65 100,-58 142,-51 C148,-20 148,14 142,43 C100,50 50,64 0,67 A67 67 0 0 1 0,-67Z"/><clipPath id="shortsc"><use href="#shorts"/></clipPath>
<path id="thigh" d="M90,-39 C130,-37 160,-31 190,-30 A30 30 0 0 1 190,30 C160,33 130,37 90,39Z"/><clipPath id="thighc"><use href="#thigh"/></clipPath>
<path id="shin" d="M0,-30 C40,-34 90,-28 134,-25 C140,-42 156,-47 168,-35 C184,-16 202,-3 224,7 C236,13 237,25 229,29 C200,33 170,28 142,18 C100,24 40,31 0,30 A30 30 0 0 1 0,-30Z"/><clipPath id="shinc"><use href="#shin"/></clipPath>
<path id="farm" d="M-20,-24 C-65,-26 -130,-13 -204,-16 A15 15 0 0 0 -204,15 C-145,20 -85,24 -20,22Z"/><clipPath id="farmc"><use href="#farm"/></clipPath>
'''
def ink(i): return f'<use href="#{i}" transform="translate(1 1.5)" fill="{INK}" stroke="{INK}" stroke-width="8"/>'
def fill(i): return f'<use href="#{i}" {SK}/>'
def sh(i,d,o=.26): return f'<g clip-path="url(#{i}c)"><path d="{d}" fill="{SH}" fill-opacity="{o}"/></g>'
P='comic-superhomem-'
hand=grab('<g fill="none" stroke="#17121c"><path d="M146,572','<use href="#comic-superhomem-arm-far" transform')
hi=hand.index('<g style='); hs=hand.index('<path d="M108,584')
hink,hskin,hover=hand[:hi],hand[hi:hs],hand[hs:]
T='<g transform="translate(%s %s)">'
W=T%(-204,0)+'<g class="hand">'+T%(-141,-587); We='</g></g></g>'
sleeve=T%(-345,-592)+grab('<use href="#comic-superhomem-sleeve-far"','<use href="#comic-superhomem-leg-far"')+'</g>'
def ARM(x,y,sc,c,slv): return T%(x,y)+f'<g transform="scale({sc})"><g class="arm {c}">'+ink('farm')+W.replace('"hand"',f'"hand {c}"')+hink+We+fill('farm')+sh('farm','M-204,4 C-140,8 -80,10 -20,6 V40 H-204Z')+sh('farm','M-88,-30 H-20 V40 H-88Z',.28)+W.replace('"hand"',f'"hand {c}"')+hskin+hover+We+f'<g transform="scale({1/sc:.4f})">'+slv+'</g></g></g></g>'
nsl='<g transform="rotate(90)">'+T%(-402,-592)+grab('<use href="#comic-superhomem-sleeve-near"','<g id="comic-superhomem-head"').rstrip()[:-4]+'</g></g>'
arm=ARM(345,592,1,'a',sleeve); narm=ARM(402,592,1.12,'b',nsl)
def LEG(x,y,sc,c,dark):
  K=T%(190,0)+f'<g class="shin {c}">'; Ke='</g></g>'
  d=lambda i:sh(i,'M-90,-90 H300 V90 H-90Z',.16) if dark else ''
  return T%(x,y)+f'<g transform="scale({sc})"><g class="thigh {c}">'+ink('thigh')+K+ink('shin')+Ke+fill('thigh')+sh('thigh','M90,-45 H160 L166,50 H90Z')+K+fill('shin')+sh('shin','M-32,12 C40,18 100,8 146,2 C180,14 210,18 240,18 V40 H-32Z')+f'<path d="M60,-20 C90,-17 115,-16 130,-15 C110,-7 80,-8 60,-20Z" fill="#fff" fill-opacity=".4"/><path d="M229,29 Q218,27 212,20 M142,-13 Q150,-9 148,0" fill="none" stroke="{INK}" stroke-width="3"/>'+Ke+ink('shorts')+'<use href="#shorts" style="fill:var(--shorts,#1d2a5b)"/>'+'<g clip-path="url(#shortsc)"><path d="M142,-51 C148,-20 148,14 142,43" style="fill:none;stroke:var(--shirt2,#fff)" stroke-width="16"/>'+('' if dark else '<path d="M-20,-10 C50,-10 100,-8 150,-6" style="fill:none;stroke:var(--shirt2,#fff)" stroke-width="10"/>')+'<path d="M-70,34 C20,40 90,28 150,14 V80 H-70Z" fill="'+SH+'" fill-opacity=".3"/><path d="M30,-56 L126,-44 V-36 L30,-47Z" fill="#fff" fill-opacity=".22"/></g>'+(sh('shorts','M-90,-90 H200 V90 H-90Z',.3) if dark else '')+'</g></g></g>'
leg=LEG(585,626,1,'a',0); farleg=LEG(592,628,.895,'b',1)
mat=grab('<g id="comic-superhomem-mat">','<path d="M270,858')
neck=grab('<use href="#comic-superhomem-neck"','<g id="comic-superhomem-far-side">')
torso=grab('<g id="comic-superhomem-torso-side">','<g id="comic-superhomem-near-arm"')
head=grab('<g id="comic-superhomem-head"','</svg>')
# blink: squash the eye group
head=head.replace('<g transform="translate(5 1)">','<g transform="translate(5 7)"><g class="eye">'+T%(0,-6),1)
i=head.index('stroke-width="2.6"/>\n</g>',head.index('class="eye"')); head=head[:i]+'stroke-width="2.6"/></g></g>\n</g>'+head[i+len('stroke-width="2.6"/>\n</g>'):]
m=re.match(r'<g id="comic-superhomem-head" transform="translate\(320 440\) rotate\(-5\) scale\(.89\)">',head)
head='<g transform="translate(350 520)"><g class="head"><g transform="translate(-30 -80) rotate(-5) scale(.89)">'+head[m.end():].rstrip()+'</g></g>'
D='11s'
def kf(n,a,b):
  return (f'@keyframes {n}a{{0%,3%{{transform:{a}}}17%,31%{{transform:{b}}}46%,100%{{transform:{a}}}}}'
   f'@keyframes {n}b{{0%,53%{{transform:{a}}}67%,81%{{transform:{b}}}96%,100%{{transform:{a}}}}}')
names=''.join(f'.{n}.{c}{{animation-name:{n}{c}}}' for n in('arm','hand','thigh','shin','sd') for c in 'ab')
css=f'''.arm,.hand,.thigh,.shin,.head,.eye,.sd{{animation:{D} cubic-bezier(.45,0,.3,1) infinite;transform-origin:0 0}}
{names}.head{{animation-name:head}}.eye{{animation-name:eye}}
{kf('arm','rotate(-90deg)','rotate(0deg)')}
{kf('hand','rotate(90deg)','rotate(0deg)')}
{kf('thigh','rotate(90deg)','rotate(-2deg)')}
{kf('shin','rotate(-90deg)','rotate(1deg)')}
{kf('sd','scale(1)','scale(0)')}
@keyframes head{{0%,3%,46%,53%,96%,100%{{transform:rotate(-9deg)}}17%,31%,67%,81%{{transform:rotate(0)}}}}
@keyframes eye{{0%,24%,27%,72%,75%,100%{{transform:scaleY(1)}}25%,26%,73%,74%{{transform:scaleY(.08)}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}'''
sha=''.join(T%(x,y)+f'<ellipse class="sd {c}" rx="{rx}" ry="9" fill="{SH}" fill-opacity=".3"/></g>' for x,y,rx,c in((290,824,70,'a'),(345,852,86,'b'),(690,853,140,'a'),(700,827,140,'b')))
out=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" stroke-linejoin="round" stroke-linecap="round"><style>{css}</style>{defs}</defs>{mat}{sha}{arm}{neck}{farleg}{leg}{torso}{narm}{head}</svg>'''
open('anim/superhomem.svg','w').write(out.replace('comic-superhomem-','cs-'))
