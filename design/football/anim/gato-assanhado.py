"""Gato assanhado (cat-camel). Run from design/football: python3 anim/gato-assanhado.py
The torso of comic/superhomem.svg is cut into slices chained by joints along the spine. Every pose below is a
difference in degrees from the neutral drawing, so joints stay connected at every moment. Hands, shins and knees
never move: arms turn about the wrists, thighs about the knees, and the whole spine hangs from the near hip."""
import math,re
NAME='gato-assanhado-'; OUT='../../src/assets/football/gato-assanhado.svg'
INK='#17121c'; SH='#1c0a3a'; SKIN='style="fill:var(--skin,#eeb48c)"'
P='comic-superhomem-'
src=open('comic/superhomem.svg').read(); body=src[src.index('</defs>'):]
def grab(a,b): i=body.index(a); return body[i:body.index(b,i)]
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.').replace('-0.','-.') if abs(v)>=.05 else '0'

# ---------- poses (neutral, cat, camel)
LOOP='9s'; EASE='cubic-bezier(.42,0,.42,1)'
N=16; JOINTS=[552-148*i/(N-1) for i in range(N)]      # x of the spine joints in the neutral drawing
BEND=lambda total:round(total/N,2)                      # a bend shared evenly by all of them
HIP=(585,626); KNEE=(585,816); NECK=(358,564); SKULL=(349,522)
POSE=dict(th=(0,-2,-1.3),pel=(0,47,-22),j=(0,BEND(-94),BEND(44)),nk=(0,-55,2),hd=(-14,1,0),an=(0,2,0),af=(0,2,.6))

# ---------- helpers
T=lambda x,y,s:f'<g transform="translate({f(x)} {f(y)})">{s}</g>'
def J(c,x,y,s): return f'<g transform="translate({f(x)} {f(y)})"><g class="fb-gato-{c}">{T(-x,-y,s)}</g></g>'   # joint in drawing coordinates
def ink(i): return f'<use href="#{NAME}{i}" transform="translate(1 1.5)" fill="{INK}" stroke="{INK}" stroke-width="8"/>'
def fill(i,s=SKIN): return f'<use href="#{NAME}{i}" {s}/>'
def sh(i,d,o=.26): return f'<g clip-path="url(#{NAME}{i}c)"><path d="{d}" fill="{SH}" fill-opacity="{o}"/></g>'
def line(d,w=3,x=''): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}"{x}/>'
def shape(i,d): return f'<path id="{NAME}{i}" d="{d}"/><clipPath id="{NAME}{i}c"><use href="#{NAME}{i}"/></clipPath>'
def poly(pts): return 'M'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+'Z'

# ---------- limbs: same shapes as anim/rig.py, but planted
defs=(shape('shorts','M0,-67 C50,-65 100,-58 142,-51 C148,-20 148,14 142,43 C100,50 50,64 0,67 A67 67 0 0 1 0,-67Z')
 +shape('thigh','M90,-39 C130,-37 160,-31 190,-30 A30 30 0 0 1 190,30 C160,33 130,37 90,39Z')
 +shape('shin','M0,-30 C40,-34 90,-28 134,-25 C140,-42 156,-47 168,-35 C184,-16 202,-3 224,7 C236,13 237,25 229,29 C200,33 170,28 142,18 C100,24 40,31 0,30 A30 30 0 0 1 0,-30Z')
 +shape('farm','M-20,-24 C-65,-26 -130,-13 -204,-16 A15 15 0 0 0 -204,15 C-145,20 -85,24 -20,22Z'))
hand=grab('<g fill="none" stroke="#17121c"><path d="M146,572',f'<use href="#{P}arm-far" transform')
a=hand.index('<g style='); hand_ink,hand_skin=hand[:a],hand[a:]
sleeve=T(-402,-592,grab(f'<use href="#{P}sleeve-near"',f'<g id="{P}head"').rstrip()[:-4])
sleeve_near=f'<g transform="rotate(90)">{sleeve}</g>'
sleeve_far=f'<g transform="rotate(90) scale(.92)">{sleeve}<g clip-path="url(#{P}sleeve-near-clip)" transform="translate(-402 -592)"><path d="M350,550 H450 V680 H350Z" fill="{SH}" fill-opacity=".26"/></g></g>'
def arm(x,y,sc,c,sleeve):
  L=204*sc; h=lambda s:f'<g transform="translate({x} {f(y+L)}) scale({sc})">{T(-141,-587,s)}</g>'
  upper=ink('farm')+fill('farm')+sh('farm','M-222,4 H-204 C-140,8 -80,10 -20,6 V40 H-222Z')+sh('farm','M-88,-30 H-20 V40 H-88Z',.28)
  turn=lambda s,k:f'<g transform="translate({x} {f(y+L)})"><g class="fb-gato-{c}"><g transform="translate(0 {f(-L)}) rotate(-90) scale({k})">{s}</g></g></g>'
  return h(hand_ink)+turn(upper,sc)+h(hand_skin)+turn(sleeve,1)
def leg(x,y,sc,dark):
  shade=(lambda i,o:sh(i,'M-90,-90 H300 V90 H-90Z',o)) if dark else (lambda i,o:'')
  at=lambda s:f'<g transform="translate({x} {f(y+190*sc)}) scale({sc})">{s}</g>'
  turn=lambda s:at(f'<g class="fb-gato-th"><g transform="translate(0 -190) rotate(90)">{s}</g></g>')
  shin=fill('shin')+sh('shin','M-32,12 C40,18 100,8 146,2 C180,14 210,18 240,18 V40 H-32Z')+f'<path d="M60,-20 C90,-17 115,-16 130,-15 C110,-7 80,-8 60,-20Z" fill="#fff" fill-opacity=".4"/>'+line('M229,29 Q218,27 212,20 M142,-13 Q150,-9 148,0')+shade('shin',.16)
  white='style="fill:none;stroke:var(--shirt2,#fff)"'
  shorts=ink('shorts')+fill('shorts','style="fill:var(--shorts,#1d2a5b)"')+f'<g clip-path="url(#{NAME}shortsc)"><path d="M142,-51 C148,-20 148,14 142,43" {white} stroke-width="16"/>'+('' if dark else f'<path d="M-64,26 C-40,-2 -10,-9 30,-9 S110,-8 150,-6" {white} stroke-width="10"/>')+f'<path d="M-70,34 C20,40 90,28 150,14 V80 H-70Z" fill="{SH}" fill-opacity=".3"/><path d="M30,-56 L126,-44 V-36 L30,-47Z" fill="#fff" fill-opacity=".22"/></g>'+shade('shorts',.3)
  return at(ink('shin'))+turn(ink('thigh')+fill('thigh')+sh('thigh','M90,-45 H160 L166,50 H90Z')+shade('thigh',.16))+at(shin)+turn(shorts)

# ---------- torso: outline of the comic drawing, sampled
def sample(d,n=14):
  nums=[float(v) for v in re.findall(r'-?\d+(?:\.\d+)?',d)]; p=list(zip(nums[::2],nums[1::2])); out=[p[0]]
  for i in range(1,len(p)-2,3):
    q=[p[i-1],p[i],p[i+1],p[i+2]]
    out+=[tuple((1-t)**3*q[0][k]+3*t*(1-t)**2*q[1][k]+3*t*t*(1-t)*q[2][k]+t**3*q[3][k] for k in(0,1)) for t in[(m+1)/n for m in range(n)]]
  return out
top=sample('M380,534 C400,526 420,532 442,538 C490,550 540,554 594,558')
bot=sample('M572,697 C520,694 470,684 432,668 C396,656 362,642 340,622')[::-1]
front=sample('M340,622 C330,600 324,580 322,556 C346,564 372,556 382,534',6)
shadow=sample('M330,610 C400,650 480,664 600,656')
dots1=sample('M340,590 C420,630 500,640 600,634'); dots2=sample('M340,610 C400,650 500,666 600,660')
def at(curve,x):
  for (x0,y0),(x1,y1) in zip(curve,curve[1:]):
    if x0<=x<=x1: return y0+(y1-y0)*(x-x0)/(x1-x0)
  return curve[0][1] if x<curve[0][0] else curve[-1][1]
mid=lambda x:at(top,x)+.5*(at(bot,x)-at(top,x))
HEM=[(584,557),(583,585),(579,625),(571,665),(562,697)]
OV=3.8; IN=.15
tp,bt=(lambda x:at(top,x)),(lambda x:at(bot,x))
def foot(curve,x):
  """x of the point of the curve nearest to the joint: only there two slices meet without a step"""
  y=mid(x); return min((k/10 for k in range(3400,5900)),key=lambda u:(u-x)**2+(at(curve,u)-y)**2)
CUT=[(foot(top,x),foot(bot,x)) for x in JOINTS]
def across(j,side):
  """cut across the body at joint j, moved by the overlap: function giving x on any curve between back and belly"""
  if j<0:
    hem=[(y,x) for x,y in HEM]
    def h(c):
      u=575
      for _ in range(20): u=at(hem,c(u))
      return u-1
    return h
  a,b=CUT[j][0]+side*OV,CUT[j][1]+side*OV; ya,yb=tp(a),bt(b)
  def x(c):
    u=(a+b)/2
    for _ in range(20): u=a+(b-a)*(c(u)-ya)/(yb-ya)
    return u
  return x
def strip(upper,lower,k,inset=0):
  l,r=across(k,-1),across(k-1,1); o=[]
  for c,m in((upper,1),(lower,-1)):
    x0,x1=l(c),r(c); xs=[x0+(x1-x0)*i/4 for i in range(5)]
    o.append([(x,c(x)+(m*inset if x in(x0,x1) else 0)) for x in xs])
  return o[0]+o[1][::-1]
def outline(k):
  """slice k: 0 = pelvis (shirt hem), last = chest with the neckline"""
  if k==len(JOINTS):
    r=across(k-1,1); a,b=r(tp),r(bt)
    return [(a,tp(a)+IN)]+[p for p in top[::-1] if p[0]<a-3]+front[::-1][1:]+[p for p in bot if 341<p[0]<b-3]+[(b,bt(b)-IN)]
  s=strip(tp,bt,k,IN)
  return s if k else s[:5]+HEM+s[5:]
def detail(k):
  dk=lambda d,v:f'<path d="{d}" fill="{SH}" fill-opacity="{v}"/>'
  sd=lambda x:at(shadow,x); d1=lambda x:at(dots1,x); d2=lambda x:at(dots2,x)
  if k==len(JOINTS):
    r=across(k-1,1); band=lambda u,l:poly([(p,u(p)) for p in(340,360,380,r(u))]+[(p,l(p)) for p in(r(l),380,360,340)])
    o=dk(band(sd,bt),.27)
  else: band=lambda u,l:poly(strip(u,l,k)); o=dk(band(sd,bt),.27)
  if k==len(JOINTS): o+=f'<path d="{band(d1,d2)}" fill="url(#{NAME}dots)" fill-opacity=".3"/>'
  else:   # one staggered column of whole dots per slice: a pattern would be cut to pieces where slices overlap
    x=(JOINTS[k]+(JOINTS[k-1] if k else 562))/2+1.4
    o+='<path d="'+''.join(f'M{f(x)},{f(d2(x)-3-u)}h0' for u in((0,9.8,19.6) if k%2 else (4.9,14.7)))+f'" stroke="{SH}" stroke-opacity=".3" stroke-width="5"/>'
  if k==0: o+=dk('M568,556 L584,557 L583,585 L579,625 L571,665 L562,697 L551,696 C557,650 572,600 568,556Z',.2)+line('M584,557 Q584,630 562,697',4.5)
  return o
def chain(own,tip,after=None,reverse=False):
  """nest the slices from the pelvis to the chest; own(k) is drawn in drawing coordinates"""
  s=tip
  for k in range(len(JOINTS),-1,-1):
    s=(s+own(k) if reverse else own(k)+s)+(after(k) if after else '')
    x,y,c=(JOINTS[k-1],mid(JOINTS[k-1]),'j') if k else (*HIP,'pel')
    s=J(c,x,y,s)
  return J('th',*KNEE,s)
defs+=''.join(f'<path id="{NAME}s{k}" d="{poly(outline(k))}"/>' for k in range(len(JOINTS)+1))
shirt=lambda k:fill(f's{k}','style="fill:var(--shirt,#d7263d)"')+detail(k)
collar=grab('<path d="M383,534','</g>')

# neck: a tapered capsule, round at both joints
defs+=shape('nk','M313,498 C317,515 320,535 322,552 L326,568 A32.5 32.5 0 0 0 391,560 C388,536 386,516 384,490 Z')
neck=J('nk',*NECK,ink('nk')+fill('nk')+sh('nk','M300,480 L395,470 L400,535 C370,528 340,528 306,540Z',.3))

# head: comic drawing, with a blink
head=grab(f'<g id="{P}head"','</svg>').rstrip()
head=head.replace('<g transform="translate(5 1)">','<g transform="translate(5 7)"><g class="fb-gato-eye"><g transform="translate(0 -6)">',1)
end='stroke-width="2.6"/>\n</g>'; a=head.index(end,head.index('fb-gato-eye')); head=head[:a]+end[:-4]+'</g></g></g>'+head[a+len(end):]
head=J('nk',*NECK,J('hd',*SKULL,head))

number=f'''<text class="kit-number" x="506" y="646" font-size="74" stroke-width="11" stroke="{INK}" fill="#fff" text-anchor="middle" style="font-family:'Arial Black',Arial,sans-serif;font-weight:900;paint-order:stroke" transform="rotate(5 506 620)">10</text>'''
near=lambda x:min(range(1,N),key=lambda k:abs((JOINTS[k-1]+JOINTS[k])/2-x))   # slice lying over x
RIB=near(491)
folds={near(518):line('M517,685 Q511,674 515,664',3,' class="fb-gato-cat"'),near(464):line('M461,674 Q457,663 462,655',3,' class="fb-gato-cat"')}
spine=(chain(lambda k:ink(f's{k}'),neck,reverse=True)
 +chain(lambda k:shirt(k)+(collar if k==len(JOINTS) else ''),head,lambda k:folds.get(k,'')+(number if k==RIB else '')))
# highlight along the back: solid pieces in a chain of their own, so one opacity covers them all without seams
SHINE=[k for k in range(N) if CUT[k][0]>444]
def shine(k):
  a=CUT[k][0]-3; b=CUT[k-1][0]+3 if k else 568
  return 'M'+' '.join(f'{f(x)},{f(tp(x)+11)}' for x in(a,(a+b)/2,b))
gloss=''
for k in SHINE[::-1]:
  x,y,c=(JOINTS[k-1],mid(JOINTS[k-1]),'j') if k else (*HIP,'pel')
  gloss=J(c,x,y,f'<path d="{shine(k)}"/>'+gloss)
spine+='<g opacity=".4" fill="none" stroke="#fff" stroke-width="8">'+J('th',*KNEE,gloss)+'</g>'

# ---------- animation
def kf(n,n0,c,m,fn='rotate(%sdeg)'):
  g=lambda v:'{transform:'+fn%v+'}' if fn else '{opacity:%s}'%v
  return f'@keyframes fb-gato-{n}{{0%,3%,98%,100%{g(n0)}33%,42%{g(c)}78%,86%{g(m)}}}\n'
css=','.join(f'.fb-gato-{n}' for n in(*POSE,'eye','cat'))+f'{{animation:{LOOP} {EASE} infinite;transform-origin:0 0}}\n'
css+=''.join(f'.fb-gato-{n}{{animation-name:fb-gato-{n}}}' for n in(*POSE,'eye','cat'))+'\n'
css+=''.join(kf(n,*v) for n,v in POSE.items())+kf('cat',0,1,0,None)
css+='@keyframes fb-gato-eye{0%,22%,24.5%,60%,62.5%,91%,93.5%,100%{transform:scaleY(1)}23%,23.5%,61%,61.5%,92%,92.5%{transform:scaleY(.08)}}'

mat=grab(f'<g id="{P}mat">','<path d="M270,858')
shade=''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="9" fill="{SH}" fill-opacity=".3"/>' for x,y,rx in((290,824,70),(345,852,86),(690,853,140),(700,827,140)))
player=arm(345,592,1,'af',sleeve_far)+leg(592,628,.895,1)+leg(*HIP,1,0)+spine+arm(402,592,1.12,'an',sleeve_near)
art=mat+shade+player
# keep only the comic definitions that are really used
old=src[src.index('<defs>')+6:src.index('</defs>')]
defs=re.search(r'<pattern.*?</pattern>',old,re.S)[0]+''.join(m[0] for m in re.finditer(r'<path id="([^"]+)".*?</clipPath>',old,re.S) if f'#{m[1]}' in art)+defs
out=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="8 286 1010 602" aria-hidden="true" stroke-linejoin="round" stroke-linecap="round"><style>{css}</style><defs>{defs}</defs>{art}</svg>'
out=out.replace(P,NAME)
open(OUT,'w').write(out); print(len(out.encode()),'bytes')

# where the drawn shoulder and the chest meet in each pose
for i,label in enumerate(('neutral','cat','camel')):
  R=lambda p,o,a:(o[0]+(p[0]-o[0])*math.cos(a)-(p[1]-o[1])*math.sin(a),o[1]+(p[0]-o[0])*math.sin(a)+(p[1]-o[1])*math.cos(a))
  p=(402,592)
  for x in JOINTS[::-1]: p=R(p,(x,mid(x)),math.radians(POSE['j'][i]))
  p=R(R(p,HIP,math.radians(POSE['pel'][i])),KNEE,math.radians(POSE['th'][i]))
  q=R((402,592),(402,820.5),math.radians(POSE['an'][i]))
  print(label,'chest',f(p[0]),f(p[1]),'arm',f(q[0]),f(q[1]))
