import math
import crowd as C
TITLE='Polo gelado'
_T="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='520' height='260' fill='none' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M80 0H180V260H80ZM340 0H380V260H340Z' fill='%23fff' fill-opacity='.06'/%3E%3Cpath d='M30 70L78 92 96 134 150 150M78 92L118 74M330 40L372 66 430 58 470 92M372 66L364 104M240 200L300 214 330 246M300 214L352 196' stroke='%231d4f78' stroke-opacity='.55' stroke-width='3'/%3E%3Cpath d='M180 40Q230 66 290 30M400 160Q440 196 500 170M40 200Q90 226 130 196' stroke='%23bfe4fa' stroke-opacity='.4' stroke-width='3'/%3E%3C/svg%3E"
PITCH=f'background:url("{_T}") 0 0/520px 260px,linear-gradient(#4183b1,#2b6592);border-top-color:#c3dff2'
CSS='''#v-gelo .gelo-a,#v-gelo .gelo-b{overflow:visible}#v-gelo .gelo-a{animation:gelo-aur 9s ease-in-out infinite alternate}#v-gelo .gelo-b{animation:gelo-aur 7s ease-in-out -3s infinite alternate-reverse}
#v-gelo .gelo-s{overflow:visible;opacity:.8;animation:gelo-snow 12s linear infinite}#v-gelo .gelo-t{animation-delay:-6s}
#v-gelo .gelo-c{animation:gelo-drop 6s ease-in infinite}
@keyframes gelo-aur{from{transform:translateX(-2.5%);opacity:.65}to{transform:translateX(2.5%);opacity:1}}
@keyframes gelo-snow{0%{transform:translate(1.5%,-22%);opacity:0}15%,85%{opacity:.85}100%{transform:translate(-1.5%,22%);opacity:0}}
@keyframes gelo-drop{0%,38%{transform:none;opacity:1}44%{transform:translate(-1px,2px) rotate(-14deg)}56%{transform:translate(-5px,52px) rotate(-20deg)}61%{transform:translate(-7px,45px) rotate(-10deg)}66%,84%{transform:translate(-8px,52px) rotate(-4deg);opacity:1}89%{transform:translate(-8px,52px) rotate(-4deg);opacity:0}90%{transform:none;opacity:0}100%{transform:none;opacity:1}}
@media(prefers-reduced-motion:reduce){#v-gelo .gelo-a,#v-gelo .gelo-b,#v-gelo .gelo-s,#v-gelo .gelo-c{animation:none}}'''
I='#17121c'
def p(d,f='none',w=3,s=I,x=''): return f'<path d="{d}" fill="{f}"'+(f' stroke="{s}" stroke-width="{w}"' if w else '')+f'{x}/>'
def c(x,y,r,f,w=0,s=I,x2=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"'+(f' stroke="{s}" stroke-width="{w}"' if w else '')+f'{x2}/>'
def e(x,y,a,b,f,w=0,s=I,x2=''): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}"'+(f' stroke="{s}" stroke-width="{w}"' if w else '')+f'{x2}/>'
def limb(d,col,w): return p(d,'none',w+5.5)+p(d,'none',w,col)
def at(x,y,s,g,r=0): return f'<g transform="translate({x} {y}) scale({s})'+(f' rotate({r})' if r else '')+f'">{g}</g>'
def eye(x,y,r=2.6): return c(x,y,r,I)+c(round(x-r*.3,1),round(y-r*.35,1),round(r*.36,1),'#fff')
BK='#33406b'; WH='#dfeaf4'; OR='#f0973a'; FUR='#b4d0e8'; FSH='#8fb2d4'; SK='#6f93c4'

def penguin(acc='',look=0):
  'side view, facing left, doing the same bird-dog pose as the player'
  o=limb('M20,-27 L39,-33',OR,5)+p('M37,-39 C45,-45 50,-41 49,-36 C53,-32 49,-27 45,-28 C42,-24 36,-27 37,-31Z',OR,2.8)      # raised leg
  o+=limb('M17,-16 V-4',OR,5)+p('M7,0 C5,-6 13,-8 19,-7 C24,-6 24,0 21,0Z',OR,2.8)                                          # standing leg
  o+=p('M22,-38 L36,-47 L31,-30Z',BK,2.8)
  o+=p('M-27,-30 C-25,-48 6,-50 22,-39 C33,-31 30,-17 17,-13 C2,-8 -26,-10 -27,-30Z',WH)
  o+=p('M-27,-30 C-25,-48 6,-50 22,-39 C32,-32 30,-22 25,-18 C22,-28 0,-34 -27,-30Z',BK,0)
  o+=p('M-27,-30 C-25,-48 6,-50 22,-39 C33,-31 30,-17 17,-13 C2,-8 -26,-10 -27,-30Z')
  o+=p('M-14,-24 C-6,-22 -5,-10 -8,-2 C-9,2 -21,2 -20,-3 C-18,-10 -20,-18 -14,-24Z',BK)                                     # supporting flipper
  o+=p('M-8,-27 C-20,-34 -44,-31 -56,-25 C-59,-22 -55,-19 -50,-20 C-36,-18 -18,-14 -9,-18Z',BK)                              # flipper forward
  o+=c(-27,-47,14.5,BK,3)+p('M-39,-54 C-31,-60 -23,-54 -25,-46 C-25,-38 -34,-34 -38,-39 C-42,-43 -42,-50 -39,-54Z',WH,0)
  o+=p('M-39,-48 C-46,-49 -52,-46 -54,-42 C-48,-40 -42,-39 -38,-41Z',OR,2.6)+p('M-52,-43 L-40,-44','none',1.8)
  o+=(eye(-32,-49,2.8) if look==0 else c(-31.5,-49,4.6,'#fff',2)+c(-29,-48,2.3,I))
  o+=e(-30,-42,3,1.8,'#e98fa0',0)
  return o+acc
def pfront(eyes,extra=''):
  'front view penguin, standing, 62 high'
  o=p('M-3,0 C-6,-7 -17,-7 -17,0Z M3,0 C6,-7 17,-7 17,0Z',OR,2.8)
  o+=p('M-19,-34 C-30,-30 -37,-20 -36,-12 C-30,-9 -22,-16 -17,-22Z M19,-34 C30,-30 37,-20 36,-12 C30,-9 22,-16 17,-22Z',BK)
  o+=p('M-21,-20 C-23,-42 -19,-62 0,-62 C19,-62 23,-42 21,-20 C20,-6 11,-3 0,-3 C-11,-3 -20,-6 -21,-20Z',BK)
  o+=p('M0,-36 C12,-40 16,-26 15,-18 C14,-8 7,-6 0,-6 C-7,-6 -14,-8 -15,-18 C-16,-26 -12,-40 0,-36Z M0,-50 C6,-57 14,-52 13,-44 C12,-37 5,-35 0,-35 C-5,-35 -12,-37 -13,-44 C-14,-52 -6,-57 0,-50Z',WH,0)
  return o+eyes+p('M-6,-41 Q0,-46 6,-41 Q0,-33 -6,-41Z',OR,2.2)+e(-10,-39.5,2.6,1.7,'#e98fa0')+e(10,-39.5,2.6,1.7,'#e98fa0')+extra
def furry(cx,cy,rx,ry,n,a0=0,a1=360,d=.07):
  out=[]
  for i in range(n+1):
    a=math.radians(a0+(a1-a0)*i/n); b=math.radians(a0+(a1-a0)*(i-.35)/n); k=1+d
    P=(cx+rx*math.cos(a),cy+ry*math.sin(a)); Q=(cx+rx*k*1.05*math.cos(b),cy+ry*k*1.05*math.sin(b))
    out.append(f'M{P[0]:.0f},{P[1]:.0f}' if i==0 else f'Q{Q[0]:.0f},{Q[1]:.0f} {P[0]*1.0:.0f},{P[1]:.0f}')
    if i<n:
      t=math.radians(a0+(a1-a0)*(i+.3)/n); out.append(f'L{cx+rx*(1+d)*math.cos(t):.0f},{cy+ry*(1+d)*math.sin(t):.0f}')
  return ''.join(out)+'Z'
def yeti():
  o=p('M-40,0 C-46,-16 -10,-18 -6,0Z M6,0 C10,-18 46,-16 40,0Z',SK,3.2)
  # left arm on the hip, right arm waving
  o+=p('M-36,-74 C-58,-68 -66,-46 -56,-32 L-49,-35 L-46,-27 L-38,-32 L-32,-26 L-30,-40 C-42,-42 -42,-52 -32,-54Z',FUR,3.2)
  o+=p('M30,-66 C48,-62 60,-76 60,-96 L66,-99 L62,-107 L42,-107 L38,-99 L43,-96 C42,-88 38,-84 28,-86Z',FUR,3.2)
  o+=p('M42,-105 C36,-112 35,-122 40,-122 C43,-122 44,-118 45,-116 C43,-126 45,-131 49,-131 C52,-131 53,-126 53,-120 C54,-127 57,-130 60,-128 C63,-126 62,-120 60,-115 C63,-119 67,-119 68,-116 C69,-112 65,-104 60,-103Z',SK)
  o+=p('M39,-101 H65',s=I,w=11)+p('M41,-101 H63',s='#ffc93c',w=6)
  body='M-32,-104 L-38,-96 L-34,-92 C-42,-80 -44,-62 -44,-48 L-50,-40 L-44,-36 L-49,-25 L-42,-23 L-44,-11 L-33,-15 L-27,-5 L-18,-13 L-10,-4 L-1,-12 L9,-4 L17,-13 L27,-5 L33,-15 L44,-11 L42,-23 L49,-25 L44,-36 L50,-40 L44,-48 C44,-62 42,-80 34,-92 L38,-96 L32,-104 C32,-122 20,-133 8,-134 L9,-142 L1,-136 L-5,-143 L-7,-134 C-20,-132 -32,-122 -32,-104Z'
  o+=p(body,FUR,3.4)
  o+=p('M34,-92 C42,-80 44,-62 44,-48 L50,-40 L44,-36 L49,-25 L42,-23 L44,-11 L33,-15 L27,-5 L20,-11 C32,-30 34,-60 26,-84Z',FSH,0)
  o+=p('M-26,-58 l5,8 l5,-7 M-12,-42 l5,8 l5,-7 M8,-54 l5,8 l5,-7 M-28,-30 l5,8 l5,-7 M10,-30 l5,8 l5,-7','none',2.4,'#6d92ba')
  o+=p('M0,-116 C10,-124 26,-118 25,-102 C24,-84 12,-76 0,-76 C-12,-76 -24,-84 -25,-102 C-26,-118 -10,-124 0,-116Z',SK)
  o+=p('M-33,-119 C-14,-128 14,-128 33,-119 L32,-109 C14,-118 -14,-118 -32,-109Z','#ffc93c')+p('M-32,-114 C-14,-123 14,-123 32,-114','none',2.6,'#fff')
  o+=c(-10,-103,5.4,'#fff',2.2)+c(10,-103,5.4,'#fff',2.2)+c(-11,-102,2.7,I)+c(9,-102,2.7,I)
  o+=e(0,-96,5,3.4,'#3f5f92',2.2)
  o+=p('M-14,-92 C-8,-88 8,-88 14,-92 C14,-78 -14,-78 -14,-92Z','#57203a',2.6)+p('M-8,-89.500 l1,5 h4 l1,-4.500 M3,-88.700 l1,4.500 h4 l1,-5.500','#fff',1.6)
  o+=e(-18,-95,3.6,2.4,'#d98bb0')+e(18,-95,3.6,2.4,'#d98bb0')
  return o
def walrus():
  W='#8b6b6a'; D='#6e5257'
  o=p('M26,-8 C40,-20 52,-14 56,-22 C62,-14 58,-2 44,0 H20Z',D)
  o+=p('M-38,0 C-46,-26 -34,-50 -28,-62 C-24,-84 24,-84 28,-62 C34,-50 46,-26 38,0Z',W,3.4)+p('M20,-74 C28,-68 29,-60 32,-52 C40,-34 43,-18 38,0 H22 C30,-24 28,-50 20,-74Z',D,0)
  o+=p('M-24,-24 Q-8,-16 10,-22 M-26,-14 Q-6,-6 12,-12','none',2.2,D)
  o+=p('M-9,-50 L-13,-24 C-8,-20 -4,-26 -3,-50Z M9,-50 L13,-24 C8,-20 4,-26 3,-50Z','#f0e8d2',2.6)
  o+=p('M0,-58 C6,-66 24,-62 23,-51 C22,-41 6,-40 0,-48 C-6,-40 -22,-41 -23,-51 C-24,-62 -6,-66 0,-58Z','#b89386')
  o+=e(0,-60,6,4,I)+c(-2,-61.5,1.2,'#fff')
  o+=''.join(c(x,y,1.1,I) for x,y in[(-15,-54),(-11,-50),(-16,-48),(15,-54),(11,-50),(16,-48)])
  o+=p('M-17,-67 q4,-6 9,0 M8,-67 q4,-6 9,0','none',2.8)          # blissful closed eyes
  # knitted hat
  o+=at(0,-7,1,p('M-22,-74 C-20,-96 20,-96 22,-74Z','#3f9c94')+p('M-23,-75 H23','none',10)+p('M-22,-75 H22','none',5,'#d9eee6')+p('M-9,-90 l5,7 5,-7 5,7 5,-7','none',2.6,'#d9eee6')+c(0,-95,6,'#d9eee6',2.6))
  # flipper + steaming cocoa
  o+=p('M39,-42 C44,-42 47,-31 39,-28','none',8)+p('M39,-42 C44,-42 47,-31 39,-28','none',3.2,'#ffc93c')
  o+=p('M17,-47 H40 L38,-22 H19Z','#ffc93c')+e(28.5,-47,11.5,3.8,'#5a3226',2.6)+e(25,-48,3,1.8,'#fff')+e(32,-47,3,1.8,'#fff')
  o+=p('M32,-6 C46,-16 42,-32 30,-31 C22,-30 21,-23 27,-21 C28,-14 24,-10 18,-6Z',W)
  o+=p('M24,-56 q-5,-6 0,-11 q5,-6 0,-11 M34,-56 q-5,-6 0,-11','none',2.8,'#cfe0ef',' stroke-opacity=".75"')
  return o
def bear():
  B='#d3dfea'; S='#a4bdd6'
  o=p('M-26,0 C-34,-24 -26,-42 0,-44 C26,-42 34,-24 26,0Z',B,3.4)+p('M14,-40 C30,-34 32,-18 26,0 H14 C20,-14 20,-28 14,-40Z',S,0)
  o+=e(-14,-2,10,6,B,3)+e(14,-2,10,6,B,3)+e(-14,-1.5,4,2.6,'#6d86a8')+e(14,-1.5,4,2.6,'#6d86a8')
  o+=c(-19,-76,7.5,B,3)+c(19,-76,7.5,B,3)+c(-19,-76,3.2,'#d996a6')+c(19,-76,3.2,'#d996a6')
  o+=p('M-25,-60 C-26,-84 26,-84 25,-60 C25,-44 13,-38 0,-38 C-13,-38 -25,-44 -25,-60Z',B,3.2)
  o+=e(0,-52,12,9,'#eef3f8',0)+p('M-5,-58 C-3,-61 3,-61 5,-58 C4,-54 -4,-54 -5,-58Z',I,0)+p('M0,-55 V-51 M-7,-52 Q-4,-46 0,-51 Q4,-46 7,-52','none',2.4)
  o+=eye(-11,-64,2.9)+eye(11,-64,2.9)+e(-18,-55,3.6,2.2,'#e3a0b0')+e(18,-55,3.6,2.2,'#e3a0b0')
  # very long stripy scarf
  o+=p('M8,-38 L22,-36 L25,-8 L11,-7Z','#7a4fa3')+p('M11,-29 L23,-30 M11,-19 L24,-20','none',4.5,'#ffd166')+p('M12,-7 v5 M17,-7.500 v5 M22,-8 v5','none',2.4)
  o+=p('M-24,-45 C-10,-35 10,-35 24,-45 L25,-35 C10,-24 -10,-24 -25,-35Z','#7a4fa3')+p('M-14,-39 l-1,8 M0,-36 v8 M14,-39 l1,8','none',4.5,'#ffd166')
  return o
def snowman():
  W='#cfdeed'; S='#9fbbd8'
  o=p('M-20,-50 L-46,-66 M-36,-60 l-3,-10 M-36,-60 l-11,1 M20,-50 L42,-44 M34,-46 l3,-8 M34,-46 l6,6','none',7)+p('M-20,-50 L-46,-66 M-36,-60 l-3,-10 M-36,-60 l-11,1 M20,-50 L42,-44 M34,-46 l3,-8 M34,-46 l6,6','none',3,'#8a5f43')
  o+=c(0,-20,25,W,3.2)+p('M10,-43 A25,25 0 0 1 10,3 C22,-10 20,-30 10,-43Z',S,0)+c(0,-52,18,W,3.2)+p('M8,-68 A18,18 0 0 1 8,-36 C16,-46 15,-58 8,-68Z',S,0)
  o+=c(0,-26,2.6,I)+c(0,-15,2.6,I)
  o+=c(0,-80,16,W,3.2)
  o+=p('M-19,-91 H19','none',7.5)+p('M-12,-92 L-10,-110 H12 L12,-92Z','#454f7d')+p('M-11,-97 H12','none',4.5,'#ffc93c')
  o+=c(-6.5,-84,4.2,'#fff',2)+c(6.5,-84,4.2,'#fff',2)+c(-6.5,-82,2,I)+c(6.5,-82,2,I)+c(0,-77.5,2.4,'#6f8fb4')   # just a hole where the nose was
  o+=e(0,-70,3.4,2.8,I)+p('M-13,-93 l0,0','none',1)
  return o

def aurora(pts,h,col,op,n):
  'curtain made of flat vertical bands under a wavy top edge'
  o=''
  for k in range(3):
    top=[(x,y+k*h*.16) for x,y in pts]; bot=[(x+8,y+h*(1-k*.24)) for x,y in pts][::-1]
    def cur(q,s): 
      r=f'{s}{q[0][0]:.0f},{q[0][1]:.0f}'
      for a,b in zip(q,q[1:]): m=(a[0]+b[0])/2; r+=f'C{m:.0f},{a[1]:.0f} {m:.0f},{b[1]:.0f} {b[0]:.0f},{b[1]:.0f}'
      return r
    o+=f'<path d="{cur(top,"M")}{cur(bot,"L")}Z" fill="url(#gelo-{n})" fill-opacity="{op}"/>'
  return o
def berg(d,shade,light,x=0,y=0,s=1,sw=2.6):
  return at(x,y,s,p(d,'#5f94c4',0)+p(shade,'#3f6ea6',0)+p(light,'#93c3e2',0)+p(d,'none',sw,'#1a2550'))

def scene():
  C.R.seed(77); R=C.R; V=C.V
  J='fill="none" stroke-linecap="round" stroke-linejoin="round"'
  # 1 sky
  st=lambda n,a,b:''.join(c(R.randint(-20,620),R.randint(a,b),R.choice([.9,1.2,1.7]),'#dbe8ff') for _ in range(n))
  h=f'<svg {V}><defs><linearGradient id="gelo-k" x2="0" y2="1"><stop stop-color="#0b1038"/><stop offset=".6" stop-color="#1b2a66"/><stop offset="1" stop-color="#2b4d8c"/></linearGradient>'
  h+=''.join(f'<linearGradient id="gelo-{n}" x2="0" y2="1"><stop stop-color="{a}" stop-opacity="0"/><stop offset=".62" stop-color="{b}" stop-opacity=".6"/><stop offset=".92" stop-color="{b}" stop-opacity=".95"/><stop offset="1" stop-color="{b}" stop-opacity="0"/></linearGradient>' for n,a,b in[('g','#4f7bd6','#3fe39c'),('r','#5a3fc0','#d85aa8')])
  h+=f'</defs><rect x="-300" width="1200" height="345" fill="url(#gelo-k)"/>{st(60,5,290)}<g class="tw">{st(12,10,280)}</g>'
  h+=c(250,207,22,'#e8eccb')+c(242,201,4.5,'#cfd3b0')+c(256,214,6,'#cfd3b0')+c(258,198,2.6,'#cfd3b0')+'</svg>'
  # 2,3 aurora curtains
  ray=lambda n,y0,y1,l,g:''.join(f'M{x},{y0+30*math.sin(x/47+g):.0f}h{R.randint(5,16)}l8,{l}h-{R.randint(4,12)}Z' for x in range(-90+g*7,700,int(790/n)))
  h+=f'<svg class="gelo-a" {V}>{aurora([(-140,170),(-20,150),(90,185),(200,150),(320,200),(440,160),(560,195),(760,160)],120,0,.72,"g")}<path d="{ray(26,150,0,110,1)}" fill="url(#gelo-g)" fill-opacity=".34"/></svg>'
  h+=f'<svg class="gelo-b" {V}>{aurora([(-140,60),(60,95),(190,45),(320,80),(440,30),(560,85),(760,50)],120,0,.4,"r")}{aurora([(-140,225),(80,205),(230,228),(350,205),(450,232),(600,208),(760,225)],62,0,.3,"r")}<path d="{ray(20,60,0,100,2)}" fill="url(#gelo-r)" fill-opacity=".3"/></svg>'
  # 4 sea and icebergs
  b1=('M-70,60 L-52,8 L-34,-4 L-18,-46 L6,-70 L22,-34 L44,-22 L58,20 L78,60Z','M6,-70 L22,-34 L44,-22 L58,20 L78,60 H30 L18,10Z','M-18,-46 L6,-70 L10,-30 L-8,-14Z M-52,8 L-34,-4 L-30,22 L-46,34Z')
  s=f'<svg {V} {J}><path d="M-300,322 H900 V500 H-300Z" fill="#1d3f78"/>'
  s+=p('M-300,322 L-20,322 L20,296 L48,306 L80,284 L120,322 L230,322 L262,300 L292,312 L330,322 L500,322 L540,298 L574,308 L604,286 L650,322Z','#33568f',0)
  s+=p('M10,334 h60 M180,340 h44 M240,332 h30 M452,338 h54 M560,344 h50 M120,352 h40 M500,356 h60','none',2.6,'#4fae9f',' stroke-opacity=".65"')
  s+=berg(*b1,x=48,y=292,s=.92)+berg(*b1,x=592,y=302,s=.78)
  # flat iceberg with the frozen football
  s+=p('M400,352 L408,300 L422,292 H474 L486,302 L496,352Z','#5f94c4',0)+p('M474,292 L486,302 L496,352 H468 L464,306Z','#3f6ea6',0)+p('M408,300 L422,292 H474 L464,306Z','#93c3e2',0)+p('M400,352 L408,300 L422,292 H474 L486,302 L496,352','none',2.6,'#1a2550')
  s+=p('M392,352 q7,-5 14,0 t14,0 t14,0 t14,0 t14,0 t14,0 t14,0 t14,0 M-20,348 q7,-5 14,0 t14,0 t14,0 t14,0 t14,0 t14,0 t14,0 t14,0 t14,0 t14,0 M548,349 q7,-5 14,0 t14,0 t14,0 t14,0','none',2.6,'#8fc4e6')
  # whale tail
  s+=p('M530,350 C534,338 530,330 516,326 C510,320 522,318 534,325 C542,316 556,314 552,321 C542,328 540,338 544,350Z','#4a68a6',2.6,'#141b40')+p('M518,350 q8,-5 16,0 t16,0 t10,0','none',2.6,'#8fc4e6')
  # sun-bathing penguin on top of the iceberg
  s+=at(446,293,.62,p('M-30,0 L-8,-18 M10,0 L-22,-18 M22,0 L4,-14','none',4.5,'#141b40')+p('M-34,-34 L-12,-12 L30,-10','none',8,'#141b40')+p('M-34,-34 L-12,-12 L30,-10','none',4,'#ffc93c')
    +p('M-22,-36 C-10,-38 14,-26 18,-16 C10,-10 -12,-12 -20,-20Z',BK)+p('M-14,-34 C-2,-33 12,-25 16,-18 C6,-18 -8,-22 -14,-34Z',WH,0)+p('M17,-20 l10,-5 l3,9 l-9,3Z',OR,2.4)
    +c(-26,-42,11,BK,3)+p('M-22,-51 C-14,-50 -12,-38 -20,-34 C-26,-36 -27,-46 -22,-51Z',WH,0)+p('M-15,-43 l9,3 l-10,3Z',OR,2.2)+p('M-26,-46 H-12 L-14,-40 H-20Z',I,1.5)+p('M-6,-30 L8,-38','none',6,I)+p('M-6,-30 L8,-38','none',3,BK)+p('M4,-52 h11 l-2,13 h-7Z','#e88bb2',2.4)+p('M10,-52 l4,-9','none',2.4,'#fff'))
  # overlay keeps counter and labels readable
  s+='<linearGradient id="gelo-d"><stop stop-color="#0b1038" stop-opacity=".5"/><stop offset=".2" stop-color="#0b1038" stop-opacity=".42"/><stop offset=".42" stop-color="#0b1038" stop-opacity="0"/><stop offset=".6" stop-color="#0b1038" stop-opacity="0"/><stop offset=".82" stop-color="#0b1038" stop-opacity=".42"/><stop offset="1" stop-color="#0b1038" stop-opacity=".5"/></linearGradient><path d="M0,0 H600 V400 H0Z" fill="url(#gelo-d)"/><path d="M-300,0 H0 V400 H-300Z M600,0 H900 V400 H600Z" fill="#0b1038" fill-opacity=".5"/></svg>'
  # 5 snow field, igloo, signpost
  s+=f'<svg {V} {J}>'+p('M-300,392 C-120,362 20,372 120,386 C230,402 300,372 400,376 C500,380 560,364 900,392 V500 H-300Z','#6f9cc8',3,'#1a2550')
  s+=p('M-300,416 C-60,396 120,424 250,412 C380,400 480,420 900,402 V500 H-300Z','#83afd6',0)+p('M-300,446 C-60,430 160,452 330,440 C470,432 560,448 900,436 V500 H-300Z','#6f9fca',0)
  s+=p('M150,398 q14,-6 28,0 M250,424 q16,-7 34,0 M566,396 q12,-5 24,0 M190,430 q12,-5 22,0','none',2.6,'#b4d5ee')
  ig=p('M-66,0 C-70,-100 70,-100 66,0Z','#a9cbe6',3.4)+p('M28,-64 C56,-52 66,-26 65,0 H34 C44,-20 43,-46 28,-64Z','#7fa8d0',0)
  ig+=p('M-65,-19 H65 M-58,-39 H58 M-46,-56 H46 M-40,-19 V0 M44,-19 V0 M-52,-39 V-19 M52,-38 V-20 M-30,-56 V-39 M30,-56 V-39 M0,-74 V-56 M-20,-39 V-19','none',2.2,'#4f78a8')
  ig+=p('M-26,0 V-22 C-26,-52 34,-52 34,-22 V0Z','#c1dcef',3.2)+p('M-15,0 V-20 C-15,-40 23,-40 23,-20 V0Z','#ffc65a',3)+p('M-6,0 V-16 C-6,-30 14,-30 14,-16 V0Z','#ffe39a',0)
  ig+=p('M-30,-68 V-94 M-42,-92 H-18 M-38,-84 H-22','none',3)
  ig+=p('M-28,-62 L36,-64 L37,-49 L-27,-47Z','#a8764c',2.8)+'<text x="4.500" y="-51.500" text-anchor="middle" transform="rotate(-1.8 4 -52)" fill="#fff3d6" style="font:11.500px \'Lilita One\',\'Arial Black\',sans-serif">GELADOS</text>'
  s+=''.join(e(x,y,a,5,'#5c8bbd',0) for x,y,a in[(336,424,56),(420,414,50),(114,441,30),(304,439,33),(374,440,24),(438,439,33),(512,439,33),(581,436,22)])
  s+=at(44,436,.98,ig)+p('M32,436 L62,436 L92,452 L18,452Z','#ffd888',0,x=' fill-opacity=".5"')
  s+='</svg>'
  h+=s
  # 6 back row
  h+=C.layer(at(332,424,1.0,yeti())+at(420,412,1.03,walrus()),0,0)
  # 7,8 snowman, then the front row: penguins (one of them has it all wrong) and the bear
  hat=p('M-40,-56 C-38,-72 -16,-72 -14,-54Z','#d06aa0',2.8)+c(-28,-70,4.5,'#f2d5e4',2.4)+p('M-41,-55 L-13,-53','none',7)+p('M-40,-55 L-14,-53','none',3.4,'#f2d5e4')
  band=p('M-40,-55 C-33,-61 -20,-62 -14,-55','none',8)+p('M-40,-55 C-33,-61 -20,-62 -14,-55','none',4,'#5fd0b0')
  fan=p('M-40,-55 L-43,-64 L-35,-62 L-34,-71 L-27,-64 L-20,-70 L-19,-61 L-10,-61 L-12,-50 C-20,-57 -32,-57 -41,-53Z','#2e2430',2.6)+c(-32,-49,6,'none',2.2)+p('M-26,-50 L-15,-51','none',2.2)
  up=pfront(c(-6,-46,4,'#fff',1.8)+c(6,-46,4,'#fff',1.8)+c(-5,-47,1.9,I)+c(7,-47,1.9,I))
  wrong=f'<g transform="translate(0 -62) scale(1 -1)">{up}</g>'
  h+=f'<svg {V} {J}>'+at(579,435,.73,snowman())+'<g class="gelo-c" style="transform-origin:573px 382px">'+p('M580,376 C586,376 587,384 581,386 C574,388 566,388 559,386 C564,382 573,377 580,376Z','#f58a35',2.2)+p('M572,381 l1.500,3','none',1.4)+'</g></svg>'
  h+=C.layer(at(305,438,.77,penguin(hat))+at(440,438,.77,penguin(band,1))+at(114,440,.88,bear()),1,0)
  h+=C.layer(at(374,440,.87,wrong)+at(514,438,.77,penguin(fan)),0,1)
  # snow
  fl=lambda n,r:''.join(c(R.randint(-10,610),R.randint(120,470),round(R.uniform(*r),1),'#e8f4ff') for _ in range(n))
  h+=f'<svg class="gelo-s" {V}>{fl(34,(1.2,2.6))}</svg><svg class="gelo-s gelo-t" {V}>{fl(34,(1.2,2.6))}</svg>'
  # frozen ball goes into the iceberg layer
  ball=f'<g transform="translate(456 325) rotate(14)" opacity=".62">'+c(0,0,10,'#cfe6f5',2.2,'#1a2550')+p('M0,-5 l5,4 -2,5.500 h-6 l-2,-5.500Z','#1a2550',0)+p('M0,-5 V-10 M5,-1 l5,-2 M3,4.500 l3,4 M-3,4.500 l-3,4 M-5,-1 l-5,-2','none',1.8,'#1a2550')+'</g>'
  return h.replace('<path d="M530,350',ball+'<path d="M530,350',1)
