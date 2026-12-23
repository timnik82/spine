import crowd as C
TITLE='Castelo mágico'
I='#17121c'
def _pitch():
  # worn flagstones in perspective, one stretched picture (no repeat), joints meet at a far point
  import random
  r=random.Random(9); ys=[0,9,22,40,64,96,138,192,262]; vx,vy=300,-150; o=''; moss=''; hi=''
  X=lambda u,y: round(vx+u*(y-vy)/150,1)
  for i in range(8):
    a,b=ys[i],ys[i+1]; u=-330+r.randint(0,40)
    while u<330:
      w=r.randint(52,78); q=r.random(); g=1.2+i*.28
      x=[X(u,a)+g,X(u+w,a)-g,X(u+w,b)-g,X(u,b)+g]
      if x[2]>-5 and x[3]<605:
        c=['%23465663','%23415060','%234b5c68','%23434f63'][int(q*4)]
        o+=f"%3Cpath d='M{x[0]:.0f} {a+g*.6:.1f}H{x[1]:.0f}L{x[2]:.0f} {b-g*.6:.1f}H{x[3]:.0f}Z' fill='{c}'/%3E"
        if q>.62 and i>1: m=(b-a)*.32; moss+=f"M{x[3]:.0f} {b}q{m:.0f} {-m:.0f} {m*2.2:.0f} {-m*.5:.0f}t{m*1.8:.0f} {m*.5:.0f}Z"
        if q<.4 and i>2: hi+=f"M{x[0]+6:.0f} {a+g+3:.0f}h{(x[1]-x[0])*.4:.0f}"
      u+=w
  return ("background:#2c3843 url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 600 262' preserveAspectRatio='none'%3E"+o+
   f"%3Cpath d='{hi}' stroke='%23607382' stroke-width='2' stroke-linecap='round'/%3E%3Cpath d='{moss}' fill='%23456a50'/%3E%3C/svg%3E\") 0 0/100% 100%;border-top-color:#7f9a6a")
PITCH=_pitch()
CSS='''#v-castelo .castelo-w{position:absolute;inset:0;transform-origin:49.3% -22%}#v-castelo .castelo-w svg{overflow:visible}
#v-castelo .castelo-fly{transform-origin:50% 33%;animation:castelo-fly 3.4s ease-in-out infinite alternate}
#v-castelo .castelo-cnd{animation:castelo-cnd 4.2s ease-in-out infinite alternate}
#v-castelo .castelo-mist{animation:castelo-mist 19s ease-in-out infinite alternate}
@keyframes castelo-fly{0%{transform:translate(-1%,.6%) rotate(-5deg)}40%{transform:translate(.4%,-1%) rotate(3deg)}70%{transform:translate(0,.8%) rotate(-3deg)}to{transform:translate(1.4%,-.8%) rotate(6deg)}}
@keyframes castelo-cnd{from{transform:translateY(-.8%)}to{transform:translateY(1%)}}
@keyframes castelo-mist{from{transform:translateX(-5%)}to{transform:translateX(5%)}}
@media(orientation:landscape){#v-castelo .castelo-w{transform:translate(16.6%,38%) scale(.78)}#v-castelo .castelo-fly{transform-origin:50% -22%}#v-castelo::after{content:"";position:absolute;inset:0;background:linear-gradient(#120f2ecc,#120f2e80 30%,#120f2e00 54%)}#v-castelo .castelo-top{z-index:1}}
@media(orientation:portrait) and (max-width:480px){#v-castelo .castelo-w{transform-origin:49.3% 33%;transform:translate(-2%,2%) scale(.82)}}
@media(prefers-reduced-motion:reduce){#v-castelo .castelo-fly,#v-castelo .castelo-cnd,#v-castelo .castelo-mist{animation:none}}
'''
CI='#1b1738'   # softer ink for the far castle
def P(d,f='none',s=None,w=2.5,x=''): return f'<path d="{d}" fill="{f}"'+(f' stroke="{s}" stroke-width="{w}"' if s else '')+x+'/>'
def win(x,y,w,h,f='#ffc65a',ink=CI):
  return P(f'M{x-w/2:.1f},{y+h} V{y+w/2:.1f} Q{x-w/2:.1f},{y:.1f} {x},{y-w*.35:.1f} Q{x+w/2:.1f},{y:.1f} {x+w/2:.1f},{y+w/2:.1f} V{y+h}Z',f,ink,1.6)+P(f'M{x},{y} V{y+h}','none',ink,1)
def tower(x,w,top,base,rh,lean=0,bend=0,st='#51498a',lit='#7a74b8',rf='#2b5870',rl='#4d8a9c',wins=(),flag=None,ink=CI):
  R=C.R; h=base-top; b=w/2; o=[]
  o.append(P(f'M{-b},0 L{-b*.9:.1f},{-h} H{b*.9:.1f} L{b},0Z',st,ink))
  o.append(P(f'M{-b+1.5},-1 L{-b*.9+1.5:.1f},{-h} H{-b*.45:.1f} L{-b*.5:.1f},-1Z',lit)); o.append(P(f'M{b*.45:.1f},0 V{-h} H{b*.9-1:.1f} L{b-1},0Z',ink,x=' fill-opacity=".28"'))
  n=int(h/13)
  o.append(P(''.join(f'M{R.uniform(-b*.6,b*.3):.0f},{-R.uniform(6,h-8):.0f} h{R.randint(3,5)} v3' for _ in range(n)),'none',ink,1.1,' stroke-opacity=".6"'))
  for dx,dy,ww,hh in wins: o.append(win(dx,-h+dy,ww,hh))
  c=b*1.22
  o.append(P(f'M{-b*.9:.1f},{-h+5} L{-c:.1f},{-h-2} V{-h-8} H{c:.1f} V{-h-2} L{b*.9:.1f},{-h+5}Z',st,ink,2.2)+P(f'M{-c+2:.1f},{-h-5} H{-c*.2:.1f}','none',lit,2))
  t=-h-8; e=b*1.42
  o.append(P(f'M{-e:.1f},{t} Q{-b*.35:.1f},{t-rh*.38:.0f} {bend},{t-rh} Q{b*.55:.1f},{t-rh*.36:.0f} {e:.1f},{t} Q0,{t+5} {-e:.1f},{t}Z',rf,ink))
  o.append(P(f'M{-e+4:.1f},{t-.500} Q{-b*.25:.1f},{t-rh*.36:.0f} {bend*.9:.1f},{t-rh*.88:.0f} Q{-b*.05:.1f},{t-rh*.36:.0f} {-e*.35:.1f},{t+1}Z',rl))
  if rh>34: o.append(P(f'M{-b*.5:.1f},{t-rh*.2:.0f} q{b*.55:.1f},5 {b*1.1:.1f},0 M{-b*.2+bend*.3:.1f},{t-rh*.44:.0f} q{b*.25:.1f},3 {b*.5:.1f},0','none',ink,1.3))
  if flag: o.append(P(f'M{bend},{t-rh+2} v-15','none',ink,2)+P(f'M{bend},{t-rh-13} q8,-4 17,1 l-5,4 5,5 q-9,-3 -17,0Z',flag,ink,1.6))
  if flag is None: o.append(f'<circle cx="{bend}" cy="{t-rh}" r="2.4" fill="#e8b84a" stroke="{ink}" stroke-width="1.4"/>')
  return f'<g transform="translate({x} {base}) rotate({lean})">'+''.join(o)+'</g>'

def sky():
  R=C.R
  s=''.join(f'<circle cx="{R.randint(-10,610)}" cy="{R.randint(4,235)}" r="{R.choice([.9,1.2,1.7])}" fill="#efe9ff" fill-opacity="{R.choice([.35,.55,.8])}"/>' for _ in range(52))
  h='<defs><linearGradient id="castelo-s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#130f33"/><stop offset=".3" stop-color="#2a2160"/><stop offset=".52" stop-color="#4b4a8c"/><stop offset=".7" stop-color="#6d8fae"/></linearGradient></defs>'
  h+='<rect x="-300" width="1200" height="500" fill="url(#castelo-s)"/>'+s
  h+=P('M-300,150 Q-60,128 60,146 T330,140 Q250,158 120,160 T-300,166Z M330,214 Q470,190 620,206 T900,200 V214 Q640,226 520,220 T330,214Z','#5a539c',x=' fill-opacity=".45"')
  return f'<svg {C.V}>{h}</svg>'
def moon():
  return f'<div class="castelo-w"><svg {C.V}><circle cx="296" cy="165" r="78" fill="#fff0b8" fill-opacity=".08"/><circle cx="296" cy="165" r="61" fill="#fff0b8" fill-opacity=".16"/><circle cx="296" cy="165" r="47" fill="#f6e7ae" stroke="#fff6d2" stroke-width="2"/>'+P('M331,134 A47,47 0 1 1 262,197 A50,50 0 0 0 331,134Z','#d9c583',x=' fill-opacity=".7"')+'<g fill="#d6c17c" fill-opacity=".8"><circle cx="277" cy="143" r="8"/><circle cx="314" cy="186" r="6"/><circle cx="270" cy="181" r="5"/><circle cx="302" cy="131" r="4"/></g></svg></div>'

def castle():
  R=C.R; o=[]
  # mountains
  o.append(P('M-300,330 L-120,235 L-40,276 L28,214 L74,262 L112,240 L170,296 L236,250 L300,310 L420,228 L500,268 L560,222 L640,270 L900,220 V400 H-300Z','#5e6fa0'))
  o.append(P('M28,214 L74,262 L52,254 L40,266 L30,244 L12,256 L8,232Z M560,222 L596,244 L576,250 L562,240 L544,256 L534,240Z M236,250 l26,25 -14,-2 -10,10 -14,-14 -10,5Z','#a9bbd6',x=' fill-opacity=".65"'))
  o.append(P('M-300,350 L-60,290 L0,312 L60,284 L128,322 L190,296 L262,340 H900 V420 H-300Z','#46588a'))
  # little pines on the ridge
  o.append(P(''.join(f'M{x},{y} l5,-{h} 5,{h}Z' for x,y,h in [(-6,316,17),(4,315,22),(14,310,16),(46,296,15),(70,294,18),(82,300,22),(94,306,16),(140,322,20),(152,318,16),(176,306,18),(188,302,14),(208,312,20)]),'#2f3f6c'))
  # viaduct
  arches=''.join(f'M{x},368 V338 a15,17 0 0 1 30,0 V368Z ' for x in range(-292,262,39))
  o.append(P('M-300,309 H275 V368 H-300Z '+arches,'#4c4683',CI,2.4,' fill-rule="evenodd"'))
  o.append(P('M-300,309 H275 V315 H-300Z','#7a74b8',CI,2)+P(''.join(f'M{x+3},366 V338' for x in range(-262,262,39)),'none','#7a74b8',3))
  o.append(P(''.join(f'M{x},309 v-12' for x in range(-10,262,39)),'none',CI,2)+''.join(f'<circle cx="{x}" cy="296" r="6" fill="#ffc65a" fill-opacity=".25"/><circle cx="{x}" cy="296" r="2.600" fill="#ffd98a"/>' for x in range(-10,262,39)))
  # lake
  o.append(P('M-300,362 H900 V500 H-300Z','#1f3a55')+P('M-300,362 H900 V368 H-300Z','#7fa6bd',x=' fill-opacity=".55"'))
  # castle reflection
  o.append(P('M262,366 H610 V430 L580,412 L560,446 L535,410 L500,440 L470,408 L440,446 L420,412 L392,450 L370,410 L345,452 L326,414 L306,436 L290,404Z','#142740'))
  # cliff
  o.append(P('M250,369 L258,352 L254,340 L268,318 L276,300 H640 V369Z','#2e2c58',CI,3)+P('M258,364 L264,350 L262,340 L274,322 L286,330 L280,346 L290,364Z M312,364 L318,346 L332,338 L330,352 L342,364Z M400,364 L410,348 L424,344 L422,364Z M480,364 l8,-18 14,-6 -2,24Z','#46447c')+P('M296,336 l6,12 -4,14 M360,342 l-6,10 6,12 M448,342 l8,12 -2,10','none',CI,2))
  B=dict(st='#5c5a9a',lit='#8287c2',rf='#3f5f8a',rl='#6b93b4',ink='#2b2857')
  # back row of spires
  for a in [(312,15,236,312,40,-2,-3,[(0,14,4,9)]),(352,17,196,310,54,2,5,[(0,16,5,10),(0,40,5,10)]),(398,14,262,312,26,-3,-4,[(0,12,4,8)]),(446,15,232,312,44,3,5,[(0,14,4,9),(0,38,4,9)]),(478,13,262,312,30,-2,0,[(0,12,4,8)]),(516,17,238,312,46,-3,-5,[(0,14,5,10)]),(544,13,266,312,30,3,3,[(0,12,4,8)])]:
    o.append(tower(*a[:7],wins=a[7],flag=False,**B))
  # curtain wall + great hall
  bat=lambda x0,x1,y:'M%d,336 V%d '%(x0,y)+''.join(f'h5 v-6 h6 v6 ' for _ in range(int((x1-x0)/11)))+f'H{x1} V336Z'
  o.append(P(bat(276,612,300),'#4a4382',CI,2.4)+P('M278,304 H610','none','#6d67ac',2))
  o.append(P('M352,336 V288 L389,258 L426,288 V336Z','#554d90',CI)+P('M346,291 L389,254 L432,291 L426,295 L389,264 L352,295Z','#2b5870',CI,2.2)+P('M349,290 L388,257','none','#5f9caf',2.5))
  o.append(''.join(win(x,300,9,22) for x in (365,413))+win(389,287,15,35,'#ffd06e')+P('M382,305 h14','none',CI,1))
  # main towers
  o.append(tower(290,30,246,338,50,-3,-8,wins=[(-2,20,7,13),(4,44,7,13),(-3,66,7,12)],flag=None))
  o.append(tower(332,24,250,338,40,3,7,rf='#5a3f86',rl='#8566b4',wins=[(0,18,7,12),(2,48,6,12)],flag=None))
  o.append(tower(446,25,280,338,36,-4,-6,rf='#5a3f86',rl='#8566b4',wins=[(0,14,7,13)],flag=None))
  o.append(tower(484,36,246,340,58,3,9,wins=[(-5,22,8,14),(6,46,8,14),(-4,66,7,12)],flag=None))
  o.append(tower(524,22,276,340,34,-3,-5,rf='#5a3f86',rl='#8566b4',wins=[(0,16,7,12)],flag=None))
  # side turret hanging off the big tower, held by a prop: gravity is optional here
  o.append('<g transform="translate(271 292) rotate(-7)">'+P('M-9,0 V-22 H9 V0 L0,11Z','#51498a',CI,2.2)+P('M-7,0 V-21 H-2 V5Z','#7a74b8')+P('M-13,-22 Q-3,-32 -5,-48 Q4,-34 13,-22Z','#2b5870',CI,2.2)+win(0,-16,6,9)+'</g>')
  # ghost waving from a window of the purple tower
  o.append('<g transform="translate(333 306)">'+P('M-6,8 V-4 C-6,-12 6,-12 6,-4 V8 l-3,-3 -3,3 -3,-3Z','#e4ecff',CI,1.6)+P('M6,0 q6,-2 6,-8','none',CI,5)+P('M6,0 q6,-2 6,-8','none','#e4ecff',2.6)+'<circle cx="-2.200" cy="-3" r="1.100" fill="#17121c"/><circle cx="2.200" cy="-3" r="1.100" fill="#17121c"/>'+P('M-1.500,.5 h3 q-1.500,3.500 -3,0Z',I)+'</g>')
  # gate
  o.append(P('M296,338 V318 a9,10 0 0 1 18,0 V338Z','#ffb347',CI,2.2)+P('M302,338 V311 M308,338 V311 M296,322 H314','none',CI,1.4))
  # window reflections in the lake
  o.append('<g class="tw" style="animation-duration:2.8s">'+''.join(P(f'M{x-w},{y} h{2*w}','none','#ffc65a',2.2,f' stroke-opacity="{a}" stroke-linecap="round"') for x in (290,306,365,389,413,484,470) for y,w,a in ((376,5,.8),(384,8,.55),(393,4,.6),(404,7,.35),(416,4,.3)))+'</g>')
  o.append(P('M20,380 h40 M70,390 h26 M-10,396 h34 M110,384 h30 M160,378 h44 M176,392 h60 M150,404 h36 M210,410 h40 M60,408 h44 M228,384 h20','none','#86b3c6',2,' stroke-opacity=".6" stroke-linecap="round"'))
  return f'<svg {C.V} fill="none" stroke-linejoin="round">'+''.join(o)+'</svg>'

def mist():
  return f'<svg class="castelo-mist" {C.V}>'+P('M-300,352 Q-200,338 -60,350 T140,342 T330,356 T560,350 T900,346 V360 Q700,376 540,364 T260,370 T40,360 T-300,368Z','#b9d3e0',x=' fill-opacity=".3"')+P('M60,378 Q130,360 230,372 T420,374 Q330,392 230,386 T60,378Z','#b9d3e0',x=' fill-opacity=".22"')+'<defs><radialGradient id="castelo-m"><stop offset="0" stop-color="#a9c8d8" stop-opacity=".62"/><stop offset=".6" stop-color="#a9c8d8" stop-opacity=".3"/><stop offset="1" stop-color="#a9c8d8" stop-opacity="0"/></radialGradient></defs><ellipse cx="200" cy="370" rx="150" ry="58" fill="url(#castelo-m)"/>'+'</svg>'

def flyer():
  g=P('M-44,14 L34,-3','none',I,7)+P('M-44,14 L34,-3','none','#b07a48',3.4)
  g+=P('M26,-8 C40,-16 56,-14 64,-20 L60,-9 L68,-8 L60,0 L64,7 C52,4 40,8 29,3Z','#d9a54a',I,2.6)+P('M34,-5 L56,-12 M35,-2 L58,-3 M35,1 L56,3','none','#8a5f2a',1.6)+P('M27,-9 L31,4','none',I,6)+P('M27.500,-8 L30.500,3','none','#c2503f',2.6)
  # legs trailing, one shoe already lost
  g+=P('M8,2 L20,18 L32,17','none',I,8.5)+P('M8,2 L20,18 L32,17','none','#46608f',4.5)+P('M30,12 l9,-3 3,7 -10,5Z','#5a3a2a',I,2)
  g+=P('M2,3 L6,22 L16,29','none',I,8.5)+P('M2,3 L6,22 L16,29','none','#3c537f',4.5)+f'<ellipse cx="17" cy="30" rx="5" ry="3.600" fill="#f3e3c0" stroke="{I}" stroke-width="2"/>'
  # robe + cape
  g+=P('M-8,-22 C10,-30 26,-24 40,-30 C38,-20 42,-16 36,-10 C24,-8 16,0 6,2Z','#3f8a86',I,2.6)
  g+=P('M-14,-18 C-4,-26 8,-20 12,4 C2,8 -8,7 -14,2Z','#56a89c',I,2.6)
  g+=P('M-10,-10 L-24,6','none',I,10)+P('M-10,-10 L-24,6','none','#56a89c',5.5)+f'<circle cx="-26" cy="8.500" r="4.600" fill="#eeb48c" stroke="{I}" stroke-width="2.200"/>'
  # head
  g+='<g transform="translate(-20 -30) rotate(-12)">'+P('M-14,-2 C-14,-18 14,-18 14,-2 C14,10 7,14 0,14 C-7,14 -14,10 -14,-2Z','#eeb48c',I,2.6)
  g+=P('M12,-8 C20,-6 18,4 22,8 C14,9 10,4 10,-4Z','#c9663a',I,2.2)
  g+=f'<circle cx="-6" cy="0" r="4.600" fill="#fff" stroke="{I}" stroke-width="1.800"/><circle cx="5" cy="0" r="4.600" fill="#fff" stroke="{I}" stroke-width="1.800"/><circle cx="-7" cy="1" r="1.700" fill="{I}"/><circle cx="4" cy="1" r="1.700" fill="{I}"/>'
  g+=f'<ellipse cx="-1" cy="8.500" rx="4" ry="3.600" fill="#7a2030" stroke="{I}" stroke-width="1.800"/>'
  g+=P('M-21,-8 C-10,-14 10,-14 20,-8 C10,-3 -10,-3 -21,-8Z','#6a4a9e',I,2.4)+P('M-12,-10 C-6,-22 0,-34 18,-40 C14,-30 12,-20 12,-10 C4,-7 -6,-7 -12,-10Z','#6a4a9e',I,2.4)+P('M-11,-13 C-4,-10 6,-10 12,-13','none','#ffd23f',3)+'</g>'
  # falling shoe
  g+='<g transform="translate(-38 40) rotate(35)">'+P('M-5,-5 h7 v5 q7,0 7,5 h-14Z','#5a3a2a',I,2)+'</g>'+P('M-41,28 v-6 M-32,30 v-5','none','#fff6d2',1.8,' stroke-opacity=".8"')
  return f'<div class="castelo-w castelo-top"><svg class="castelo-fly" {C.V} stroke-linecap="round" stroke-linejoin="round" fill="none"><g transform="translate(299 163) scale(.92)">{g}</g></svg></div>'

def candles():
  o=''
  for x,y,s in [(20,300,.8),(58,246,.7),(120,270,.75),(150,232,.7),(232,226,.75),(222,284,.9),(256,338,1.05),(343,336,.85),(379,333,.9),(440,340,.9),(134,342,.95),(48,336,.9),(540,300,.7),(533,224,.7)]:
    o+=f'<g transform="translate({x} {y}) scale({s})"><circle cy="-13" r="15" fill="#ffcf6a" fill-opacity=".17"/><circle cy="-13" r="8" fill="#ffcf6a" fill-opacity=".25"/>'+P('M-4,-5 Q0,-7 4,-5 V13 Q0,16 -4,13Z','#efe4c8',I,2)+P('M-4,-3 v7 q2,3 3,0 v-6Z','#fff8e4')+P('M0,-6 C-5,-10 -2,-15 0,-20 C3,-15 5,-10 0,-6Z','#ffb02e',I,1.5)+P('M0,-7 C-2,-10 0,-12 0,-14 C2,-11 2,-9 0,-7Z','#fff3b0')+'</g>'
  return f'<svg class="castelo-cnd" {C.V}>{o}</svg>'

STAR='l1.800,3.800 4.200,.5 -3.100,2.900 .8,4.100 -3.700,-2 -3.700,2 .8,-4.100 -3.100,-2.900 4.200,-.5Z'
def star(x,y,f='#ffd86b',s=1): return f'<path transform="translate({x} {y}) scale({s})" d="M0,-5 {STAR}" fill="{f}"/>'
def kid(x,y,s,robe,dk,hat,sk,hr,pose,face='open',hair='short',bend=1,deco='star',extra=''):
  o=[]; a=o.append
  L=lambda d,col,w: a(P(d,'none',I,w+5)+P(d,'none',col,w))
  F=lambda px,py: a(f'<circle cx="{px}" cy="{py}" r="6.500" fill="{sk}" stroke="{I}" stroke-width="2.600"/>')
  def sleeve(f,up=1):
    if up:
      a(P(f'M{f*35},6 L{f*37},-20','none',I,13)+P(f'M{f*35},6 L{f*37},-20','none',sk,8)); F(f*37,-24)
      a(P(f'M{f*18},9 C{f*27},10 {f*27},0 {f*26},-6 Q{f*36},-12 {f*47},-5 C{f*48},14 {f*40},34 {f*22},42Z',robe,I,3)+P(f'M{f*28},-5 Q{f*36},-9 {f*45},-4 Q{f*36},0 {f*28},-5Z',dk,I,2))
  a(P('M-28,80 V27 C-28,9 -14,5 0,5 C14,5 28,9 28,27 V80Z',robe,I,3.2)+P('M13,7 C25,10 28,15 28,27 V80 H17Z',I,x=' fill-opacity=".22"'))
  a(P('M-6,-6 H6 V7 Q0,12 -6,7Z',sk,I,2.6)+P('M-13,5 L0,22 L13,5 L17,13 L4,30 H-4 L-17,13Z',dk,I,2.4)+f'<circle cy="26" r="4" fill="#ffd86b" stroke="{I}" stroke-width="2"/>')
  if hair=='long': a(P('M-19,-26 C-24,-6 -20,2 -25,10 C-16,13 -10,8 -9,0 H9 C10,8 16,13 25,10 C20,2 24,-6 19,-26Z',hr,I,2.8))
  if hair=='curly': a(P('M-18,-28 C-30,-26 -30,-14 -24,-11 C-28,-2 -16,3 -12,-3 H12 C16,3 28,-2 24,-11 C30,-14 30,-26 18,-28Z',hr,I,2.8))
  if hair=='plaits': a(P('M-16,-14 q-14,4 -10,14 q-7,8 1,16 q8,-5 5,-15 q7,-6 8,-13Z M16,-14 q14,4 10,14 q7,8 -1,16 q-8,-5 -5,-15 q-7,-6 -8,-13Z',hr,I,2.6)+P('M-27,14 h7 M27,14 h-7','none','#ffd86b',3))
  a(f'<circle cx="-17" cy="-17" r="4.500" fill="{sk}" stroke="{I}" stroke-width="2.400"/><circle cx="17" cy="-17" r="4.500" fill="{sk}" stroke="{I}" stroke-width="2.400"/>'+P('M-17,-24 C-17,-46 17,-46 17,-24 C17,-8 9,0 0,0 C-9,0 -17,-8 -17,-24Z',sk,I,3))
  a(P('M-18,-20 C-19,-34 -10,-36 0,-36 C10,-36 19,-34 18,-20 C15,-26 11,-28 6,-27 L2,-23 L-2,-27 L-7,-23 L-10,-28 C-14,-27 -16,-24 -18,-20Z',hr,I,2.4))
  if face=='soot': a(P('M-14,-10 q-3,-7 3,-8 q2,-6 6,-1 q-2,9 -9,9Z M5,-24 q6,-3 9,2 q3,9 -3,12 q-7,-4 -6,-14Z M-4,-4 q5,-3 9,1 q-4,4 -9,-1Z','#5a4a50',x=' fill-opacity=".75"')+f'<circle cx="-6.500" cy="-18" r="4.800" fill="#fff" stroke="{I}" stroke-width="1.800"/><circle cx="6.500" cy="-18" r="4.800" fill="#fff" stroke="{I}" stroke-width="1.800"/><circle cx="-6" cy="-17.500" r="2" fill="{I}"/><circle cx="6" cy="-17.500" r="2" fill="{I}"/>'+P('M-5,-7 q2.500,-4 5,-1 t5,0','none',I,2.4))
  elif face=='happy': a(P('M-10,-17 q3,-4 6,0 M4,-17 q3,-4 6,0','none',I,2.6)+P('M-7,-11 H7 C7,-1 -7,-1 -7,-11Z','#7a2030',I,2.2)+P('M-5,-10 H5','none','#fff',2.4))
  elif face=='wow': a(f'<circle cx="-6.500" cy="-18" r="2.600" fill="{I}"/><circle cx="6.500" cy="-18" r="2.600" fill="{I}"/><ellipse cy="-8" rx="4" ry="5" fill="#7a2030" stroke="{I}" stroke-width="2.200"/>')
  elif face=='tongue': a(f'<circle cx="-6.500" cy="-18" r="2.500" fill="{I}"/><circle cx="6.500" cy="-18" r="2.500" fill="{I}"/>'+P('M-7,-10 Q0,-3 8,-10','none',I,2.6)+P('M1,-6.500 q1,6 5,4 q3,-2 1,-6Z','#e07a86',I,1.8))
  elif face=='hid': a(P('M-7,-10 H7 C7,0 -7,0 -7,-10Z','#7a2030',I,2.2)+P('M-5,-9 H0','none','#fff',2.6))
  else: a(f'<circle cx="-6.500" cy="-18" r="2.500" fill="{I}"/><circle cx="6.500" cy="-18" r="2.500" fill="{I}"/>'+P('M-7,-11 H7 C7,-1 -7,-1 -7,-11Z','#7a2030',I,2.2)+P('M-5,-10 H5','none','#fff',2.4))
  if face not in('soot','hid'): a('<circle cx="-12" cy="-11" r="2.600" fill="#e0786a" fill-opacity=".5"/><circle cx="12" cy="-11" r="2.600" fill="#e0786a" fill-opacity=".5"/>')
  # hat
  hy=14 if face=='hid' else 0; b=bend; lo,md=hat
  h=P(f'M-19,-34 C-16,-50 {-8+b*2},-62 {b*8},-70 C{b*14},-76 {b*22},-74 {b*27},-66 C{b*18},-66 {b*15},-60 {14 if b>0 else 13},-48 L19,-34 Q0,-27 -19,-34Z',lo,I,3)+P(f'M-15,-38 C-12,-50 {-5+b*2},-60 {b*8},-66 C{-1+b*3},-54 -8,-48 -8,-36Z',md)+P('M-18,-38 Q0,-31 18,-38','none',I,8)+P('M-17.500,-38 Q0,-31 17.500,-38','none','#e2b04a',4)
  h+=P('M-31,-31 C-18,-39 18,-39 31,-31 C18,-23 -18,-23 -31,-31Z',lo,I,3)+P('M-26,-31.500 C-16,-35 -4,-36 4,-35.500','none',md,2.4)
  if deco=='star': h+=star(3,-51)
  if deco=='moon': h+=P('M4,-56 a6,6 0 1 0 4,9 a5,5 0 0 1 -4,-9Z','#ffd86b')
  if deco=='patch': h+=P('M-2,-54 l10,2 -2,9 -9,-2Z','#c98a5a',I,1.8)+P('M-4,-51 l4,1 M6,-45 l4,1','none',I,1.4)
  a(f'<g transform="translate(0 {hy})">{h}</g>')
  if pose=='up': sleeve(1); sleeve(-1)
  if pose=='left': sleeve(-1)
  if pose=='wand':
    a(P('M-37,-24 L-50,-52','none',I,5.5)+P('M-37,-24 L-50,-52','none','#c08a50',2.6)); sleeve(-1)
    a(f'<path transform="translate(-52 -60) scale(1.900)" d="M0,-5 {STAR}" fill="#ffe27a" stroke="{I}" stroke-width="1.300"/>'); 
  if pose=='soot':
    a(P('M37,-24 L46,-44 L42,-52 L49,-55','none',I,5.5)+P('M37,-24 L46,-44 L42,-52 L49,-55','none','#c08a50',2.6)); sleeve(1)
    a(P('M50,-60 q-9,-2 -6,-10 q-6,-9 4,-12 q7,-8 13,0 q10,0 7,10 q2,10 -8,9 q-4,6 -10,3Z','#8f8a9c',I,2.4))
  if pose=='clap':
    for f in(1,-1): a(P(f'M{f*22},14 C{f*36},24 {f*34},44 {f*22},46 L{f*8},38 L{f*9},24 L{f*17},26Z',robe,I,3))
    a(f'<ellipse cy="29" rx="9" ry="10" fill="{sk}" stroke="{I}" stroke-width="2.600"/>'+P('M0,20 V34','none',I,1.8)); a(P('M-16,14 l-5,-5 M16,14 l5,-5','none','#fff6d2',2))
  if pose=='toast':
    a(P('M36,-20 L55,-46','none',I,5)+P('M36,-20 L55,-46','none','#c08a50',2.2)); sleeve(1); a(P('M50,-46 l3,-13 12,3 -3,12Z','#fdf3e2',I,2.4)+P('M52,-49 l1,-4 10,2.500 -1,5Z','#c98a4a'))
  a(extra)
  return f'<g transform="translate({x} {y}) scale({s})">'+''.join(o)+'</g>'

def dragon():
  G,GD,GL='#6fae6c','#3f7a58','#a9d48a'
  o=P('M20,8 C44,14 40,60 34,90 H86 V-10Z',G,I,3.2)
  # horns, ears, spikes
  o+=P('M-16,-30 C-24,-42 -22,-54 -14,-60 C-14,-48 -6,-42 -4,-34Z M18,-34 C18,-46 26,-54 34,-56 C30,-46 32,-38 30,-28Z','#eadfb8',I,2.8)+P('M-17,-42 l6,-2 M-17,-49 l4,-2','none',I,1.6)
  o+=P('M-30,-18 C-46,-26 -54,-18 -58,-8 C-50,-10 -48,-4 -42,-4 C-40,0 -34,0 -28,-4Z',G,I,2.8)+P('M-34,-14 C-42,-18 -48,-14 -51,-11','none',GD,2.4)
  o+=P('M4,-38 l5,-13 8,12Z',"#d9803f",I,2.4)
  o+=P('M-32,-12 C-34,-34 -14,-40 4,-39 C28,-38 40,-24 38,-4 C36,16 22,28 2,28 C-20,28 -40,20 -38,4 C-38,-2 -33,-4 -32,-12Z',G,I,3.4)
  o+=P('M-24,-24 C-16,-33 -4,-35 8,-34','none',GL,4.5)
  o+=P('M-40,8 C-40,-6 -22,-8 -6,-6 C12,-8 26,-4 24,10 C22,26 6,30 -8,30 C-26,30 -40,24 -40,8Z',GL,I,2.8)
  o+=f'<ellipse cx="-24" cy="3" rx="3" ry="2.200" fill="{I}"/><ellipse cx="4" cy="3" rx="3" ry="2.200" fill="{I}"/>'
  o+=P('M-32,13 Q-12,25 16,13','none',I,2.8)+P('M-24,16.500 l3.500,7 4,-5Z M4,18 l4,5.500 3,-7.500Z','#fff',I,1.8)
  for x in(-16,12): o+=f'<ellipse cx="{x}" cy="-17" rx="9.500" ry="11" fill="#fff" stroke="{I}" stroke-width="2.800"/><ellipse cx="{x-3}" cy="-14" rx="4.600" ry="6" fill="{I}"/><circle cx="{x-4.500}" cy="-17" r="1.800" fill="#fff"/>'
  o+=P('M-27,-31 q9,-6 17,0 M4,-33 q9,-4 16,2','none',GD,3)
  o+=f'<circle cx="28" cy="4" r="3" fill="{GD}"/><circle cx="31" cy="-8" r="2" fill="{GD}"/>'
  # helpful little flame for the marshmallow
  o+=P('M-37,13 C-50,16 -64,8 -62,-6 C-61,-12 -56,-14 -56,-24 C-50,-18 -48,-12 -49,-7 L-45,-11 C-42,-4 -46,2 -37,7Z','#ff9a2e',I,2.2)+P('M-41,11 C-50,12 -58,6 -57,-3 C-56,-8 -54,-10 -54,-13 C-51,-8 -53,-4 -51,0 C-49,4 -46,7 -41,8Z','#ffe07a')
  return '<g transform="translate(541 397) scale(.8) rotate(-7)">'+o+'</g>'

def tentacle():
  p='M262,440 C258,414 284,410 276,392 C272,382 262,386 264,394 '
  o=P('M258,446 C250,412 274,408 268,394 C266,390 262,392 264,397 C255,399 252,384 264,380 C280,376 288,394 280,408 C274,420 274,430 280,446Z','#b0608e',I,2.8)
  o+=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#efb3c6" stroke="{I}" stroke-width="1.200"/>' for x,y,r in((264,432,3.4),(267,420,3),(273,410,2.6),(276,400,2.2)))
  o+=P('M273,385 C277,389 279,394 278,401','none','#d68bb0',2.2)
  o+='<g transform="translate(267 381) rotate(-14) scale(.52)">'+P('M-15,0 C-10,-18 -6,-32 8,-40 C10,-26 10,-12 15,0Z','#c98a2f',I,4)+star(1,-17,'#fff2c0',1.2)+P('M-26,1 C-14,-6 14,-6 26,1 C14,8 -14,8 -26,1Z','#c98a2f',I,4)+'</g>'
  o+=P('M244,441 q6,-4 12,0 M280,441 q6,-4 12,0','none','#86b3c6',2.4)
  return '<g transform="translate(8 0)">'+o+'</g>'

def cat(x,y,s):
  F,FD='#8c86a0','#5f5a74'
  o=P('M18,-6 C34,-2 36,18 26,30 C22,36 28,40 32,36','none',I,12)+P('M18,-6 C34,-2 36,18 26,30 C22,36 28,40 32,36','none',F,7)+P('M32,8 l-6,-2 M30,20 l-6,-3','none',FD,3)
  o+=P('M-20,0 C-24,-26 -14,-42 0,-42 C14,-42 24,-26 20,0Z',F,I,3)+P('M-7,-1 C-10,-16 -8,-30 0,-30 C8,-30 10,-16 7,-1Z','#d9d4e2')+f'<ellipse cx="-9" cy="-1" rx="7" ry="4.500" fill="#d9d4e2" stroke="{I}" stroke-width="2.400"/><ellipse cx="9" cy="-1" rx="7" ry="4.500" fill="#d9d4e2" stroke="{I}" stroke-width="2.400"/>'
  o+=P('M-19,-14 l7,2 M-18,-22 l6,1 M19,-14 l-7,2 M18,-22 l-6,1','none',FD,3)
  o+=P('M-22,-52 L-25,-74 L-10,-66 H10 L25,-74 L22,-52 C22,-38 12,-33 0,-33 C-12,-33 -22,-38 -22,-52Z',F,I,3)+P('M-20,-66 l1,-3 5,3Z M20,-66 l-1,-3 -5,3Z','#e0a0a8')
  o+=P('M-14,-54 h10 v2 q-5,6 -10,0Z M4,-54 h10 v2 q-5,6 -10,0Z','#e8d86a',I,2)+P('M-15,-55 h11 M4,-55 h11','none',I,3)+f'<circle cx="-8" cy="-52.500" r="1.700" fill="{I}"/><circle cx="8" cy="-52.500" r="1.700" fill="{I}"/>'
  o+=P('M-2.500,-46 h5 l-2.500,3Z','#e0a0a8',I,1.4)+P('M0,-43 q-3,4 -6,1 M0,-43 q3,4 6,1','none',I,1.8)+P('M-13,-45 l-14,-2 M-13,-42 l-13,2 M13,-45 l14,-2 M13,-42 l13,2','none',I,1.4)
  o+='<g transform="translate(2 -64) rotate(9)">'+P('M-13,0 C-9,-16 -8,-28 6,-36 C16,-40 20,-32 18,-26 C12,-30 9,-22 13,0Z','#4f63a8',I,2.8)+star(0,-14)+P('M-22,1 C-12,-5 12,-5 22,1 C12,7 -12,7 -22,1Z','#4f63a8',I,2.8)+'</g>'
  return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'

def owl(x,y,s):
  B,BD,BL='#a8784c','#7a5236','#ecd9b2'
  o=P('M-3,24 h6 V38 h5 v5 h-16 v-5 h5Z','#6b4a34',I,2.8)+P('M-24,18 H24 V26 H-24Z','#8a5f3e',I,2.8)
  o+=P('M-8,14 l-4,20 h8 l4,-18Z M8,14 l4,20 h-8 l-4,-18Z',BD,I,2.4)
  o+=P('M-22,-6 C-24,-20 -22,-30 -26,-42 C-16,-40 -10,-36 0,-36 C10,-36 16,-40 26,-42 C22,-30 24,-20 22,-6 C22,14 12,22 0,22 C-12,22 -22,14 -22,-6Z',B,I,3)
  o+=P('M-12,-4 C-14,12 -6,18 0,18 C6,18 14,12 12,-4Z',BL)+P('M-7,1 q3,3 6,0 M1,1 q3,3 6,0 M-7,7 q3,3 6,0 M1,7 q3,3 6,0 M-3,13 q3,3 6,0','none',BD,1.8)
  o+=P('M-22,-8 C-28,2 -24,14 -15,18 C-14,8 -16,0 -22,-8Z M22,-8 C28,2 24,14 15,18 C14,8 16,0 22,-8Z',BD,I,2.4)
  o+=f'<circle cx="-9" cy="-20" r="10" fill="#fff8e2" stroke="{I}" stroke-width="3.400"/><circle cx="9" cy="-20" r="10" fill="#fff8e2" stroke="{I}" stroke-width="3.400"/>'+'<circle cx="-9" cy="-20" r="10" stroke="#e2b04a" stroke-width="1.400"/><circle cx="9" cy="-20" r="10" stroke="#e2b04a" stroke-width="1.400"/>'
  o+=f'<circle cx="-7.500" cy="-19" r="4.400" fill="{I}"/><circle cx="7.500" cy="-19" r="4.400" fill="{I}"/><circle cx="-9" cy="-20.500" r="1.500" fill="#fff"/><circle cx="6" cy="-20.500" r="1.500" fill="#fff"/>'
  o+=P('M-3.500,-14 h7 l-3.500,8Z','#f0a53a',I,2)+P('M-10,20 v5 M-6,21 v5 M10,20 v5 M6,21 v5','none','#f0a53a',3)
  return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'

def front():
  R=C.R; S,SL,SD='#5d6072','#84899c','#3f4152'; o=[]
  # right gate tower
  o.append(P('M556,500 L560,252 H760 V500Z','#4d4c68',I,4)+P('M558,440 L562,254 H572 L569,440Z','#7c7ca0'))
  o.append(P('M548,254 V238 h12 v-9 h13 v9 h12 v-9 h13 v9 h12 v-9 H760 V254Z','#5b5a7a',I,3.6))
  o.append(P(''.join(f'M{x},{y} h{w} v8' for x,y,w in((574,276,14),(590,300,16),(570,330,12),(586,352,15),(566,372,12),(604,318,14),(574,428,16))),'none',I,2,' stroke-opacity=".5"'))
  o.append(P('M578,418 V392 Q580,378 591,374 Q602,378 604,392 V418Z','#ffc65a',I,3.4)+'<g transform="translate(592 408)"><circle r="8.500" fill="#f1eee2" stroke="#17121c" stroke-width="2.600"/><path d="M0,-3.500 l3.500,2.500 -1.300,4 h-4.400 l-1.300,-4Z M0,-3 V-8 M3,-.8 L8,-2 M2,3 L5,7 M-2,3 L-5,7 M-3,-.8 L-8,-2" fill="#17121c" stroke="#17121c" stroke-width="1.500"/></g>'+P('M572,418 H612 V425 H572Z',SL,I,2.8))
  o.append(P('M556,262 q10,8 6,24 q8,14 0,34 q6,12 0,22 l-8,0Z','#4f7350',I,2)+P('M566,280 l5,-3 M567,300 l5,2 M564,318 l5,-2','none','#6f9a60',3))
  # low wall
  y=440
  o.append(P(f'M-300,{y+7} H900 V500 H-300Z',S,I,3.4))
  o.append(P('M-300,476 H900 V500 H-300Z',SD,x=' fill-opacity=".6"'))
  j=''
  for r,(yy,off) in enumerate(((y+8,0),(y+25,28),(y+42,8))):
    x=-20+off
    while x<620: j+=f'M{x},{yy} v17 '; x+=R.randint(40,58)
  o.append(P(f'M-300,{y+25} H900 M-300,{y+42} H900 '+j,'none',I,2.2,' stroke-opacity=".75"'))
  o.append(P(''.join(f'M{R.randint(-10,590)},{y+R.choice((13,30))} h{R.randint(8,16)} ' for _ in range(14)),'none',SL,2.2,' stroke-opacity=".6"'))
  cx=-300
  cap=''
  while cx<900: w=R.randint(46,64); cap+=f'M{cx+1},{y-3} h{w-2} v11 h-{w-2}Z '; cx+=w
  o.append(P(cap,'#777b90',I,3)+P(f'M-300,{y-.5} H900','none','#a3a8ba',2))
  # moss
  for mx,mw in((8,34),(150,44),(236,30),(330,38),(470,46),(520,20)):
    o.append(P(f'M{mx},{y-3} q{mw/2},-6 {mw},0 v6 q-3,7 -7,1 q-3,9 -8,1 q-4,5 -8,0 q-3,6 -{max(4,mw-23)},-2Z','#5f8a55','#2b4a35',1.8))
  # dragon claws round the tower edge
  o.append(''.join(P(f'M574,{yy} C566,{yy-6} 553,{yy-5} 550,{yy+1} C551,{yy+7} 564,{yy+7} 574,{yy+5}Z','#6fae6c',I,2.6)+P(f'M553,{yy-2} l-6,3 6,3Z','#eadfb8',I,1.6) for yy in(398,408,418)))
  o.append(cat(112,440,.72)+owl(420,410,.76))
  # frog who used to be somebody important
  o.append('<g transform="translate(149 436) scale(.6)">'+P('M-20,2 C-26,-16 -14,-24 0,-24 C14,-24 26,-16 20,2Z','#8cb84e',I,3.4)+f'<circle cx="-9" cy="-24" r="7" fill="#8cb84e" stroke="{I}" stroke-width="3"/><circle cx="9" cy="-24" r="7" fill="#8cb84e" stroke="{I}" stroke-width="3"/><circle cx="-9" cy="-24" r="2.600" fill="{I}"/><circle cx="9" cy="-24" r="2.600" fill="{I}"/>'+P('M-11,-10 Q0,-3 11,-10','none',I,2.6)+P('M-9,-32 l-2,-13 6,5 5,-8 5,8 6,-5 -2,13Z','#ffd86b',I,2.6)+'</g>')
  return f'<svg {C.V} fill="none" stroke-linecap="round" stroke-linejoin="round">'+''.join(o)+'</svg>'

def scene():
  C.R.seed(77)
  A=('#6a4f9c','#46336f'); 
  plum=('#604795','#8a70bd'); teal=('#2f7a80','#58a8a6'); must=('#b9802f','#dba850'); blue=('#46599c','#7186c4'); moss=('#5d7f45','#86a865')
  g=['','']
  g[0]+=kid(22,408,.78,'#35808a','#235a64',teal,'#8c5a3c','#2e2430','wand','happy','curly',-1,'moon')
  g[1]+=kid(70,412,.72,'#b98238','#80551f',must,'#f3c6a0','#8a3a22','clap','open','plaits',1,'star')
  g[1]+=kid(319,411,.76,'#6a4f9c','#46336f',plum,'#eeb48c','#5a3822','left','hid','short',1,'patch')
  g[0]+=kid(364,409,.76,'#5d7f45','#40592f',moss,'#f3c6a0','#c98a3a','soot','soot','short',-1,'star')
  g[1]+=kid(454,410,.76,'#4c62a8','#33437a',blue,'#c98a5e','#2e2430','toast','tongue','long',-1,'moon')
  g[0]+=tentacle()
  h=sky()+moon()+castle()+mist()+flyer()+candles()
  h+=C.layer(dragon(),1,1)+C.layer(g[0],0,0)+C.layer(g[1],1,0)+front()
  return h
