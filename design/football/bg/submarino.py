import math
import crowd as C
TITLE='Vinte mil léguas'
PITCH=('background:#59304a url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'120\' height=\'120\' fill=\'none\' stroke=\'%23663a56\' stroke-width=\'4\'%3E'
 '%3Cpath d=\'M60 0Q74 46 120 60 74 74 60 120 46 74 0 60 46 46 60 0Z\'/%3E%3Cpath d=\'M60 34Q76 52 60 74 44 52 60 34ZM60 74V88M60 80Q44 80 42 64M60 80Q76 80 78 64\'/%3E%3Ccircle r=\'13\'/%3E%3Ccircle cx=\'120\' r=\'13\'/%3E%3Ccircle cy=\'120\' r=\'13\'/%3E%3Ccircle cx=\'120\' cy=\'120\' r=\'13\'/%3E%3C/svg%3E") 50% 0/120px;border-top-color:#d9a94e')
CSS='''#v-submarino .sq{overflow:visible}
#v-submarino::after{content:"";position:absolute;inset:0;background:linear-gradient(#1b1226b0,#1b122600 48%)}
#v-submarino .sq{animation:submarino-sq 7s ease-in-out infinite alternate}
#v-submarino .fi{animation:submarino-fi 34s linear infinite}
#v-submarino .bu{animation:submarino-bu 13s linear infinite}
#v-submarino .pu{animation:submarino-pu 9s ease-in-out infinite}
#v-submarino .n1{animation:submarino-n .34s ease-in-out infinite alternate}
#v-submarino .n2{animation:submarino-n .9s ease-in-out infinite alternate}
@keyframes submarino-sq{from{transform:translate(-.5%,-.9%)}to{transform:translate(.6%,1%)}}
@keyframes submarino-fi{to{transform:translateX(300px)}}
@keyframes submarino-bu{to{transform:translateY(-300px)}}
@keyframes submarino-pu{0%,34%{transform:translate(0,0)}42%,70%{transform:translate(-15px,5px)}78%,100%{transform:translate(0,0)}}
@keyframes submarino-n{from{transform:rotate(-7deg)}to{transform:rotate(9deg)}}
@media(prefers-reduced-motion:reduce){#v-submarino .sq,#v-submarino .fi,#v-submarino .bu,#v-submarino .pu,#v-submarino .n1,#v-submarino .n2{animation:none}}'''
I='#17121c'; BR='#c9983f'; BL='#ecc873'; BD='#8d642b'
CX,CY,CR=362,305,122
V=C.V
def svg(g,cls=''): return f'<svg {f"class={cls!r} " if cls else ""}{V} fill="none" stroke-linecap="round" stroke-linejoin="round">{g}</svg>'
def P(d,f='none',w=3,s=I,x=''): return f'<path d="{d}" fill="{f}"'+(f' stroke="{s}" stroke-width="{w}"' if w else '')+f'{x}/>'
def O(x,y,r,f='none',w=3,s=I,x2=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"'+(f' stroke="{s}" stroke-width="{w}"' if w else '')+f'{x2}/>'
def E(x,y,a,b,f='none',w=3,x2=''): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}"'+(f' stroke="{I}" stroke-width="{w}"' if w else '')+f'{x2}/>'
def L(d,c,w,o=5): return P(d,w=w+o)+P(d,w=w,s=c)
def T(x,y,t,sz,f=I,x2=''): return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{sz}" fill="{f}" style="font-family:\'Lilita One\',\'Arial Black\',sans-serif"{x2}>{t}</text>'
def G(x,y,s,g,r=0): return f'<g transform="translate({x} {y})'+(f' rotate({r})' if r else '')+f' scale({s})">{g}</g>'

def tent(pts,w0,w1,col,side=1,suck=True):
  """tapered arm through pts (Catmull-Rom) with suckers along one side"""
  p=[pts[0]]+pts+[pts[-1]]; S=[]; n=6
  for i in range(1,len(p)-2):
    a,b,c,d=p[i-1:i+3]
    for j in range(n):
      t=j/n; S.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in(0,1)))
  S.append(pts[-1]); l=[];r=[];su='';N=len(S)-1
  for i,(x,y) in enumerate(S):
    x0,y0=S[max(0,i-1)]; x1,y1=S[min(N,i+1)]; q=math.hypot(x1-x0,y1-y0) or 1; nx,ny=-(y1-y0)/q,(x1-x0)/q; w=w0+(w1-w0)*i/N
    l.append((x+nx*w,y+ny*w)); r.append((x-nx*w,y-ny*w))
    if suck and i>1 and i%2==0 and i<N: su+=f'<circle cx="{x+side*nx*w*.45:.0f}" cy="{y+side*ny*w*.45:.0f}" r="{max(1.3,w*.36):.1f}"/>'
  j=lambda q:' '.join(f'{a:.0f},{b:.0f}' for a,b in q)
  return P(f'M{j(l)} L{j(r[::-1])}Z',col,3)+f'<g fill="#f6cfae" stroke="{I}" stroke-width="1.1">{su}</g>'

def sea():
  g='<rect x="-20" width="640" height="500" fill="#17567f"/>'
  g+=O(350,270,150,'#1f709a',0)+O(345,235,95,'#2f8db3',0)
  g+=P('M300,120 L225,440 H290Z M350,120 L330,440 H385Z M400,120 L440,440 H500Z','#bfeaf2',0,x=' fill-opacity=".12"')
  # wreck of rocks, weed and a sunken column
  g+=P('M230,440 V392 Q256,372 280,398 Q306,384 330,408 Q372,396 402,410 Q430,378 462,388 L500,370 V440Z','#0f4166',0)
  g+=P('M230,440 V416 Q270,404 306,420 Q372,408 420,422 Q460,404 500,412 V440Z','#0b3151',0)
  g+=P('M455,410 q-9,-18 2,-32 q9,-16 0,-32 M466,412 q9,-20 0,-36','none',5,'#1c7a78')
  return svg(g)

def fishes():
  cols=[('#ffd76a','#c98a2a'),('#8ff0d2','#2f9a86'),('#ffb38a','#b8603c')]
  def f(x,y,s,c,k):
    a,b=cols[c]
    b0=O(4,0,26,a,0,x2=' fill-opacity=".17"')+P('M-14,0 L-27,-10 L-23,0 L-27,10Z',b,2.4)+P('M-16,0 C-8,-14 12,-14 20,0 C12,14 -8,14 -16,0Z',a,2.6)+P('M-3,-9 Q-7,0 -3,9',s=b,w=2.6)
    b0+=O(11,-2,3.4,'#fff',1.6)+O(12,-2,1.4,I,0)
    if k: b0+=P('M10,-9 C12,-26 28,-24 28,-13',w=2)+O(28,-10,4.6,'#fffbd0',1.8)+P('M9,6 l3,-3 2,3 2,-4',w=1.8)
    return G(x,y,s,b0)
  one=f(20,262,.62,0,0)+f(52,276,.5,0,0)+f(34,292,.45,0,0)+f(150,385,.8,1,1)+f(205,232,.55,2,0)+f(236,246,.45,2,0)+f(282,352,.5,1,0)+f(98,404,.5,0,0)
  return svg('<g class="fi">'+''.join(f'<g transform="translate({d} 0)">{one}</g>' for d in(-60,240))+'</g>')

def squid():
  a='#d98b62'; h='#eeb083'; d='#b5663f'
  g=tent([(322,372),(296,392),(300,420),(330,436)],11,5,d,1,False)+tent([(352,374),(384,398),(424,398),(446,426)],11,4,d,-1,False)
  b=P('M-30,-112 C-58,-128 -84,-112 -88,-84 C-70,-92 -56,-84 -44,-70Z M30,-112 C58,-128 84,-112 88,-84 C70,-92 56,-84 44,-70Z',d,3.4)
  b+=P('M-47,8 C-60,-40 -50,-104 0,-162 C50,-104 60,-40 47,8 C44,44 -44,44 -47,8Z',a,3.8)
  b+=P('M16,-138 C52,-96 58,-38 46,10 C44,30 28,36 10,37 C40,8 42,-80 16,-138Z',d,0,x=' fill-opacity=".55"')+P('M-33,-62 C-32,-90 -22,-112 -10,-126',s=h,w=6)
  b+=''.join(E(x,y,r,r*.8,d,0) for x,y,r in[(-14,-92,5),(6,-112,4),(-26,-52,4),(10,-76,6),(-6,-62,3.5),(22,-50,4)])
  g+=G(334,334,1,b,18)
  g+=tent([(318,370),(296,378),(276,366),(272,346),(284,338)],10,3.5,a,1)
  g+=tent([(330,376),(322,404),(296,414),(280,398),(290,388)],10,3,a,-1)
  g+=tent([(346,376),(352,404),(376,418),(396,406),(386,396)],10,3,a,1)
  # a football somebody lost overboard, kept as a treasure
  g+=G(285,325,.5,O(0,0,25,'#eef1ec',5)+P('M0,-11L11,-3 7,10 -7,10 -11,-3Z',I,1)+P('M0,-11V-24M11,-3L23,-8M7,10L14,20M-7,10L-14,20M-11,-3L-23,-8',w=4))
  g+=tent([(276,352),(268,340),(272,328),(280,334)],5,3,a,1,False)
  # the eye
  e=O(334,334,35,'#f3e3c0',3.8)+P('M302,346 A35,35 0 0 0 366,346 Q334,362 302,346Z','#d8b98c',0)
  e+='<g class="pu">'+O(341,338,20,'#3f9a8d',3)+O(341,338,15,'#6cc5ac',0)+O(342,338,11.5,I,0)+O(347,331,5,'#fff',0)+O(336,345,2.4,'#fff',0)+'</g>'
  e+=P('M297,330 C299,287 369,287 371,330 C350,313 318,313 297,330Z',a,3.6)+P('M307,309 Q333,292 360,308',s=h,w=4)
  e+=P('M322,380 Q333,388 345,379',w=3)
  return svg(g+e,'sq')

def glass():
  # the tentacle pressed flat on the window: suckers squashed against the glass
  a='#d98b62'
  g=tent([(356,366),(376,372),(394,360),(404,344)],11,10,a,1,False)
  pad=O(0,0,33,'#dff6fa',0,x2=' fill-opacity=".16"')+P('M-12,30 C-24,16 -24,-16 -12,-32 C-6,-42 8,-42 13,-31 C24,-14 23,16 12,30 C6,38 -6,38 -12,30Z',a,3.4)
  for i,y in enumerate((-25,-9,8,23)):
    r=(5.4,7.2,7.2,5.6)[i]
    for s in(-1,1): pad+=O(s*8.6,y,r,'#f8d9bd',2)+O(s*8.6,y,r*.42,'#c9764f',0)
  pad+=P('M-29,-20 q-6,12 -3,26 M28,-26 q8,14 5,30 M-22,34 q6,8 13,9',s='#e9fbff',w=2.6,x=' stroke-opacity=".7"')
  return svg(g+G(411,322,1,pad,14))

def bubbles():
  R=C.R; g=''
  for _ in range(11):
    x=R.randint(255,470); y=R.randint(190,480); r=R.choice([2.5,3.5,5,6.5])
    for d in(0,300): g+=O(x,y+d,r,'#bfeaf2',1.5,'#dff6fa',' fill-opacity=".25"')+(P(f'M{x-r*.4:.1f},{y+d-r*.4:.1f} h.1',s='#fff',w=1.8) if r>3 else '')
  return svg(f'<g class="bu">{g}</g>')

def pipe(d,w=9,c=BR): return P(d,w=w+5)+P(d,w=w,s=c)+P(d,w=w*.22,s=BL,x=f' transform="translate(-{w*.2:.1f} -{w*.2:.1f})"')

def curtain(m):
  g=P('M-22,162 H34 C32,240 26,300 -2,366 C-6,384 8,410 10,452 H-26 C-30,340 -26,250 -22,162Z','#2f6b5b',3.4)
  g+=P('M20,166 C18,250 8,310 -10,362 M6,166 C4,240 0,310 -14,362 M-9,166 C-10,240 -12,310 -18,362 M-18,384 L-17,448 M-10,384 Q0,410 0,448',w=2.4,s='#1f4d42')
  g+=P('M27,166 C25,240 20,290 4,340',w=3.6,s='#5b9c86')+(P('M-27,366 Q-10,378 3,364 L1,379 Q-12,390 -27,381Z',BR,2.6) if m else '')+(P('M2,376 q8,8 5,18',w=2.6,s=I)+P('M3,392 h8 l3,16 h-14Z',BL,2.4) if m else '')
  return f'<g transform="translate({210 if m else 502} 0) scale({1 if m else -1} 1)">{g}</g>'

def wall():
  W='#75503f'; g=f'<path fill-rule="evenodd" d="M-20,0 H620 V500 H-20Z M{CX-CR},{CY} a{CR},{CR} 0 1 0 {2*CR},0 a{CR},{CR} 0 1 0 -{2*CR},0Z" fill="{W}"/>'
  # iron vault with riveted ribs
  g+=P('M-20,0 H620 V96 Q300,30 -20,96Z','#4a4354',3.4)
  ar=lambda x:round(97-33*(1-((x-300)/320)**2),1)
  for x,k in((70,-60),(200,-24),(400,24),(530,60)):
    d=f'M{x},{ar(x)-4} Q{x+k*.2:.0f},30 {300+(x-300)*.62:.0f},-14'; g+=P(d,w=13)+P(d,w=8,s='#655c70')
  # wood panels
  g+=P('M108,116 H182 V420 H108Z',W,2.4,'#5a3a30')+P('M114,122 H176 V414 H114Z','#7f5a47',0)
  g+=P('M-20,440 H620 V500 H-20Z','#4b2f33',3)+P('M-20,448 H620',s=BD,w=3)
  # pipes
  g+=pipe('M104,80 V196 Q104,208 118,208 H176 Q190,208 190,190 V74',8)+pipe('M556,84 V150 Q556,166 540,166 H528',8)+pipe('M584,90 V196 Q584,210 598,210 H630',10)
  for x,y in((104,140),(190,140),(556,120),(584,150)): g+=P(f'M{x-9},{y-5} h18 v10 h-18Z',BL,2.6)
  g+=P('M-20,97 Q300,31 620,97',w=16)+P('M-20,97 Q300,31 620,97',w=10,s=BR)
  g+=''.join(O(x,round(97-33*(1-((x-300)/320)**2)*1.0,1),2.4,BL,1.4) for x in range(-5,620,34))
  g+=G(147,208,1,O(0,0,10,'#a8483c',2.8)+P('M-10,0 H10 M0,-10 V10',w=2.4)+O(0,0,3,BL,1.8))
  # bookcase
  g+=P('M506,272 H620 V470 H506Z','#3b2530',3.4)
  R=C.R; bc=['#6b3340','#33526b','#3d6353','#80622f','#5b4468','#7a5a4a','#37415f']
  for y in(314,360,406,452):
    x=513
    while x<604:
      w=R.randint(7,12); h=R.randint(27,37); c=R.choice(bc)
      if R.random()<.1 and x<585: g+=P(f'M{x+3},{y} l10,-30 8,3 -9,27Z',c,2); x+=22; continue
      g+=P(f'M{x},{y} v-{h} h{w} v{h}Z',c,2)+P(f'M{x+2},{y-h+7} h{w-4} M{x+2},{y-6} h{w-4}',w=1.6,s=BR); x+=w
    g+=P(f'M502,{y} H620 v6 H502Z','#8a5f42',2.6)
  g+=P('M500,264 H620 v9 H500Z','#9a6c4a',3)
  # globe
  g+=G(546,262,.95,P('M-12,1 Q0,-7 12,1Z',BR,2.6)+P('M0,-4 V-10',w=4)+P('M-15,-41 A21,21 0 1 0 15,-13',w=5.5)+P('M-15,-41 A21,21 0 1 0 15,-13',w=2.4,s=BL)+O(0,-29,16,'#4c93a8',2.8)+P('M-13,-36 q6,-8 13,-6 q3,5 -3,7 q-1,6 -6,5Z M2,-28 q8,-6 12,-1 q-2,10 -8,11 q-5,-4 -4,-10Z','#c9b06a',1.6))
  # family photo of the squid
  g+=G(585,262,.85,P('M-19,0 V-46 H19 V0Z',BR,3)+P('M-13,-6 V-40 H13 V-6Z','#d9ccab',2.2)+P('M-8,-7 q-2,-8 3,-10 q-8,-10 5,-20 q13,10 5,20 q5,2 3,10 M-2,-7 v-7 M3,-7 v-7','#c98a6c',2)+O(0,-20,4,'#fff',1.6)+O(1,-20,1.6,I,0)+P('M-6,-37 h12 M-4,-38 v-6 h8 v6',I,2))
  # gauges
  def gauge(x,y,r,t,cls,a):
    s=O(x,y,r+4,BR,3)+O(x,y,r,'#efe3c4',2.4)+P(' '.join(f'M{x+math.cos(q)*r*.72:.1f},{y+math.sin(q)*r*.72:.1f} L{x+math.cos(q)*r*.9:.1f},{y+math.sin(q)*r*.9:.1f}' for q in[math.radians(z) for z in range(-210,31,30)]),w=1.8)
    s+=P(f'M{x+math.cos(-.75)*r*.8:.1f},{y+math.sin(-.75)*r*.8:.1f} A{r*.8:.1f},{r*.8:.1f} 0 0 1 {x+math.cos(.5)*r*.8:.1f},{y+math.sin(.5)*r*.8:.1f}',w=3.4,s='#c8503c')+T(x,y+r*.72,t,r*.4)
    return s+f'<g transform="rotate({a} {x} {y})"><g class="{cls}" style="transform-origin:{x}px {y}px"><path d="M{x},{y+4} V{y-r*.74:.1f}" stroke="#a8322c" stroke-width="2.8"/></g></g>'+O(x,y,2.8,I,0)
  g+=gauge(157,246,20,'FUNDO','n1',62)+gauge(117,240,13,'CHÁ','n2',-20)
  # plaque
  g+=P('M108,274 H181 V301 H108Z',BL,3)+T(144.5,285.5,'NÃO ALIMENTAR',8.2)+T(144.5,296.5,'A LULA',9)+''.join(O(x,y,1.2,BD,0) for x in(111.5,177.5) for y in(277.5,297.5))
  # window frame
  g+=O(CX,CY,CR+5,w=25)+O(CX,CY,CR+5,w=19,s=BR)+O(CX,CY,CR+11,w=3,s=BL)+O(CX,CY,CR-2,w=3,s=BD)
  g+=''.join(O(round(CX+math.cos(a*math.pi/14)*(CR+5),1),round(CY+math.sin(a*math.pi/14)*(CR+5),1),4,BL,2.2) for a in range(28))
  g+=P('M262,262 A110,110 0 0 1 312,206 M272,276 A98,98 0 0 1 286,248',s='#fff',w=6,x=' stroke-opacity=".22"')
  # curtains
  g+=curtain(1)+curtain(0)
  g+=P('M182,150 H542 V166 C520,196 490,196 470,168 C440,190 400,186 382,164 C350,190 320,190 300,164 C270,192 230,190 210,170 C200,190 190,190 182,180Z','#2f6b5b',3.4)+P('M182,176 C190,186 200,186 210,166 C230,186 270,188 300,160 C320,186 350,186 382,160 C400,182 440,186 470,164 C490,192 520,192 542,162',w=4,s=BR)
  g+=pipe('M178,150 H546',6)+O(178,150,7,BL,3)+O(546,150,7,BL,3)
  # pipe organ
  g+=P('M-20,424 V236 H96 V424Z','#5b3a34',3.4)
  for i in range(7):
    x=3+i*14.6; t=(196,172,150,136,150,172,196)[i]
    g+=P(f'M{x-6:.1f},384 V{t} Q{x:.1f},{t-7} {x+6:.1f},{t} V384Z','#a88244',2.8)+P(f'M{x-3:.1f},{t+7} V376',w=2.2,s='#d3b06a')+P(f'M{x-4:.1f},362 q4,-9 8,0 q-4,4 -8,0Z',I,0)
  g+=P('M-20,270 H98 v9 H-20Z M-20,384 H98 v10 H-20Z','#8a5f42',2.8)
  # lamp
  g+=O(107,352,26,'#ffd98a',0,x2=' fill-opacity=".2"')+O(107,352,15,'#ffd98a',0,x2=' fill-opacity=".35"')+L('M112,384 Q98,384 104,366','#c9983f',3.4,4)+P('M95,366 h19 l-4,6 h-11Z',BR,2.4)+P('M98,366 C90,352 98,344 104,336 C112,344 120,352 111,366Z','#fff1c4',2.6)+P('M104,362 q-6,-6 0,-13 q6,7 0,13Z','#ffab3d',0)
  return svg(g)

def lobster():
  a='#c9593c'; h='#ee9068'; d='#94392a'
  # antennae, body, tail coat
  g=P('M-7,-34 C-16,-60 -34,-58 -40,-44 M7,-34 C16,-60 34,-58 40,-44',w=5)+P('M-7,-34 C-16,-60 -34,-58 -40,-44 M7,-34 C16,-60 34,-58 40,-44',w=2,s=h)
  g+=P('M-17,34 C-22,6 -20,-8 -13,-14 C-14,-30 14,-30 13,-14 C20,-8 22,6 17,34Z',a,3)
  g+=P('M-20,34 C-22,10 -18,-4 -12,-8 L0,10 L12,-8 C18,-4 22,10 20,34Z','#2a2740',3)+P('M-7,-3 L0,12 L7,-3Z','#f1ead6',2)+P('M0,-2 L-9,-8 V4Z M0,-2 L9,-8 V4Z',BL,2.2)
  g+=P('M-6,-26 V-36 M6,-26 V-36',w=6)+P('M-6,-26 V-36 M6,-26 V-36',w=2.6,s=a)+O(-7,-38,6,'#fff',2.4)+O(7,-38,6,'#fff',2.4)+P('M-13,-39 A6,6 0 0 1 -1,-39Z M1,-39 A6,6 0 0 1 13,-39Z',a,2)+O(-6,-36,2,I,0)+O(8,-36,2,I,0)
  g+=P('M-6,-17 Q0,-11 6,-17',w=2.4)+P('M-11,-22 q-2,-3 0,-6',w=2.4,s=h)
  # music sheet hat hair: white maestro tuft
  g+=''.join(P(f'M{k*10},-15 q{k*3},-11 {k*1},-14 q{k*7},-4 {k*8},2 q{k*7},1 {k*4},6 q{k*4},5 {k*-3},8Z','#e8e2d6',2.2) for k in(-1,1))
  claw=P('M-5,8 C-15,2 -16,-14 -7,-20 C-6,-14 -3,-10 1,-9 C2,-15 6,-19 10,-19 C15,-8 13,4 5,9Z',a,2.8)+P('M-9,-4 q0,-6 3,-9',w=2.6,s=h)
  g+=L('M-17,2 L-29,8 L-32,-2',a,6)+G(-32,-8,1,claw,-14)+L('M17,2 L28,12 L31,20',a,6)
  g=G(47,404,1,g)
  # console and keyboard
  k=P('M2,428 H92 L98,441 H-4Z','#efe7d2',3)+P(' '.join(f'M{x},428 L{47+(x-47)*1.13:.0f},441' for x in range(11,92,9)),w=1.6)+P(' '.join(f'M{x},428 v6' for x in(11,20,38,47,56,74,83)),w=4.4)
  k+=P('M-20,441 H102 V500 H-20Z','#6b4638',3.4)+P('M8,450 H86 V490 H8Z','#5b3a34',2.4)
  for x in(-2,): k+=O(x,430,3,BL,2)
  # sheet music full of fishbones
  k+=G(79,425,.9,claw,172)
  return g,k

def seal():
  b='#7f8fa3'; h='#aab8c8'; d='#5d6b80'
  g=P('M-32,70 V8 C-34,-30 34,-30 32,8 V70Z','#b98442',3.4)+P('M-24,64 V10 C-24,-18 24,-18 24,10 V64Z','#cf9a53',0)+''.join(O(x,y,1.7,BD,0) for x,y in((-20,-4),(20,-4),(0,-16),(-22,16),(22,16)))
  g+=P('M-22,70 C-27,30 -19,12 -15,0 C-19,-34 19,-34 15,0 C19,12 27,30 22,70Z',b,3.2)+P('M8,-22 C14,-14 14,-2 12,4 C18,20 22,40 20,68 H10 C16,40 10,10 8,-22Z',d,0,x=' fill-opacity=".6"')
  g+=P('M-9,-20 q4,-4 9,-4',w=3.4,s=h)
  g+=P('M-34,62 H34 V96 H-34Z','#b98442',3)+P('M-30,60 Q0,54 30,60 V72 Q0,78 -30,72Z','#cf9a53',2.6)+P('M-28,96 V124 M28,96 V124',w=8)+P('M-14,64 C-24,74 -26,84 -19,88 C-10,88 -4,80 0,74 C4,80 10,88 19,88 C26,84 24,74 14,64Z',b,2.8)
  # sleepy, serious reader with pince-nez
  g+=O(-7,-8,5.6,'#eef4f2',2.2)+O(7,-8,5.6,'#eef4f2',2.2)+P('M-1.5,-9 q1.5,-2 3,0 M12.5,-8 q8,4 6,16',w=1.8)+O(-7,-5.6,2.3,I,0)+O(7,-5.6,2.3,I,0)
  g+=P('M-12,-16 l7,1.500 M12,-16 l-7,1.500',w=2.4)
  g+=E(-4.5,3.5,6,4.6,h,2.2)+E(4.5,3.5,6,4.6,h,2.2)+E(0,-.6,3.8,2.6,I,0)+P('M-8,4 l-14,-2 M-8,5.500 l-13,4 M8,4 l14,-2 M8,5.500 l13,4',w=1.4)
  # book
  g+=P('M-25,24 L0,29 L25,24 V52 L0,57 L-25,52Z','#f1ead6',2.6)+P('M-24,21 L-1,26 V54 L-24,49Z M24,21 L1,26 V54 L24,49Z','#2f5f86',2.8)
  return g
def sealbook():
  # closed-cover art and flippers in front
  g=P('M-30,20 H30 V55 H-30Z','#2f5f86',3)+P('M-27,23 H27 V52 H-27Z',w=1.5,s=BL)+T(0,35,'20 MIL',10,'#ffe6a3')+T(0,46,'SARDINHAS',8.6,'#ffe6a3')
  for s in(-1,1): g+=f'<g transform="scale({s} 1)">'+P('M27,10 C38,20 41,40 37,54 C34,62 25,61 21,55 C23,51 27,52 29,50 C31,38 28,26 20,20Z','#7f8fa3',2.8)+'</g>'
  return g

def captain():
  n='#2f3f78'; nd='#212d59'; sk='#eeb48c'; be='#e9e4d8'
  # standing leg, lifted leg, body, all leaning forward (to the left)
  g=L('M34,36 L30,62 L32,96','#cfc6b2',13)+P('M22,92 H38 V106 H14 Q14,96 22,92Z',I,2.6)
  g+=L('M36,32 L62,27 L84,19','#cfc6b2',13)+P('M52,30 L82,20',w=2.6,s=BR)+P('M79,11 L90,7 Q95,-2 99,-1 L107,24 Q97,30 85,28Z','#5a3426',2.8)+P('M99,3 l5,18',w=2.6,s='#a06a48')
  g+=P('M-8,8 C2,-6 22,-2 36,12 C48,22 50,34 42,46 C34,50 14,44 4,36 C-6,28 -14,20 -8,8Z',n,3.2)+P('M42,46 C34,50 14,44 4,36 C18,38 38,36 47,26 C49,34 47,42 42,46Z',nd,0)
  g+=P('M38,40 L58,50 L44,56 L30,46Z',n,2.8)
  g+=''.join(O(x,y,2.2,BL,1.4) for x,y in((3,27),(11,33),(20,38)))
  # hand on the back, very innocent
  g+=L('M14,6 L30,2 L38,14',n,10)+O(39,16,5.4,'#f4f1e8',2.6)
  # stretched arm
  g+=L('M-2,18 L-26,18 L-46,15',n,11)+P('M-42,9 L-50,8 C-58,6 -66,9 -72,11 Q-74,15 -68,16 L-60,17 Q-52,22 -43,21Z','#f4f1e8',2.8)+P('M-42,9 L-43,21',w=5)+P('M-42,9 L-43,21',w=2.2,s=BL)
  g+=P('M-8,8 q8,-9 17,-3 l-3,8 q-7,-4 -13,2Z',BL,2.4)
  # head
  H=O(17,-17,4.6,sk,2.4)+P('M-17,-24 C-17,-44 17,-44 17,-24 C17,-6 8,2 0,2 C-8,2 -17,-6 -17,-24Z',sk,3)
  H+=P('M-19,-18 C-14,-14 -10,-13 -7,-13 H7 C12,-13 15,-15 19,-20 C22,0 14,20 -2,24 C-16,18 -23,2 -19,-18Z',be,3)+P('M-11,2 Q-9,12 -3,17 M9,0 Q9,10 3,16',w=2,s='#a9a294')
  H+=P('M0,-13 C-7,-18 -17,-15 -20,-8 C-12,-4 -5,-6 0,-10 C5,-6 12,-4 20,-8 C17,-15 7,-18 0,-13Z','#f7f3ea',2.4)+E(-1,-4,3,3.6,'#5c2430',2)
  H+=E(-1,-17,3.8,3,'#e29a78',2)
  H+=O(-8,-22,4.2,'#fff',1.8)+O(7,-22,4.2,'#fff',1.8)+O(-10.4,-21.6,2.1,I,0)+O(4.6,-21.6,2.1,I,0)+O(7,-22,6.6,w=2.2,s=BD)+P('M13,-19 q6,10 2,20',w=1.4)
  H+=P('M-14,-28 q5,-3 9,0 M2,-32 q6,-4 11,0',w=3.4,s='#cfc8ba')
  H+=P('M-19,-32 C-26,-50 24,-52 20,-31Z',n,3)+P('M-19,-32 Q0,-39 20,-31 L19,-26 Q0,-33 -18,-27Z',BL,2.4)+P('M-18,-28 Q-4,-34 12,-30 Q-8,-24 -23,-23Z',I,2)+P('M0,-46 v8 M-3,-44 h6 M-5,-41 q5,6 10,0',w=2,s=BL)
  g+=G(-6,-3,1,H,-6)
  # whistling innocently, one drop of sweat
  g+=P('M-42,-28 v-13 l9,-3 v12',w=2.6,s='#ffe6a3')+E(-44.5,-27,3.2,2.4,'#ffe6a3',1.4)+E(-35.5,-31,3.2,2.4,'#ffe6a3',1.4)
  g+=P('M-29,-19 q6,8 0,11 q-6,-3 0,-11Z','#a5e2f2',1.8)
  return g

def cook():
  sk='#c98a5e'; w='#efe9dc'
  g=P('M-26,92 V26 C-26,9 -14,5 0,5 C14,5 26,9 26,26 V92Z','#5d86a8',3.2)+P('M-22,24 H22 M-22,38 H22 M-22,52 H22',w=4.5,s='#b9c4c8')
  g+=P('M-15,92 V28 Q0,34 15,28 V92Z',w,2.8)+P('M-15,30 L-11,7 M15,30 L11,7',w=3)
  g+=P('M-10,8 Q0,18 10,8 L6,3 H-6Z','#d8783f',2.6)
  H=O(-17,-17,4.5,sk,2.4)+O(17,-17,4.5,sk,2.4)+P('M-17,-24 C-17,-46 17,-46 17,-24 C17,-6 9,2 0,2 C-9,2 -17,-6 -17,-24Z',sk,3)
  H+=P('M-17,-29 V-40 C-32,-46 -23,-64 -11,-58 C-6,-68 9,-68 12,-58 C25,-63 31,-46 17,-40 V-29 Q0,-34 -17,-29Z',w,3)+P('M-8,-38 V-46 M1,-39 V-49 M10,-38 V-46',w=2,s='#b9b0a0')
  H+=O(-6.5,-19,4,'#fff',1.8)+O(7,-19,4,'#fff',1.8)+O(-8.5,-18,2,I,0)+O(5,-18,2,I,0)+P('M-12,-27 l9,1 M3,-27 l9,-2',w=3)
  H+=P('M0,-11 C-5,-14 -13,-12 -18,-17 C-17,-8 -8,-4 0,-8 C8,-4 17,-8 18,-17 C13,-12 5,-14 0,-11Z','#3a2430',2)+P('M-5,-5 q5,4 10,0',w=2.4)
  g+=H
  # frying pan and the fish that treats it like a sun lounger
  g+=L('M-22,24 L-37,20 L-33,-4','#5d86a8',10)
  pan=P('M4,3 L-10,1',w=8)+P('M-46,-7 H-10 Q-12,7 -28,7 Q-44,7 -46,-7Z','#4a4754',3)+P('M-41,-1 Q-38,3 -32,4',w=2,s='#8b8796')
  f=P('M-47,-14 L-58,-24 Q-55,-14 -59,-5Z','#e0a94a',2.4)+P('M-49,-13 C-42,-29 -20,-30 -9,-15 C-18,-3 -42,-3 -49,-13Z','#f2c465',2.8)+P('M-41,-9 Q-30,-4 -17,-9',w=2.4,s='#fbe5a8')
  f+=P('M-36,-24 q3,-9 13,-8 l0,7Z','#e0a94a',2.2)+P('M-29,-20 h18 l-1,6 q-4,2 -5,-3 h-3 q-2,6 -7,2Z',I,1.4)+P('M-26,-18 l3,2 M-15,-18 l2,2',w=1.4,s='#8fa3c8')+P('M-21,-9 q5,3 8,-2',w=1.8)
  pan=G(0,-3,1,f)+pan
  g+=G(-31,-11,1,pan)+O(-33,-11,5.6,sk,2.6)
  return g

def diver():
  c='#c07a45'; cl='#e8ab6e'; cd='#8a5230'; su='#8d8468'
  g=P('M-30,116 V26 C-30,10 -16,6 0,6 C16,6 30,10 30,26 V116Z',su,3.2)+P('M14,8 C26,10 30,16 30,26 V116 H18Z','#6e6650',0)
  g+=P('M-28,16 C-20,2 20,2 28,16 C24,32 -24,32 -28,16Z',c,3)+P('M-20,12 Q0,4 20,12',w=3,s=cl)+''.join(O(x,y,2.2,cl,1.6) for x,y in((-20,20),(-8,25),(8,25),(20,20)))
  g+=P('M-9,38 h18 v18 q-9,7 -18,0Z','#6a6876',2.8)+P('M-5,43 h10',w=2.4,s='#9b99a8')
  g+=O(0,-17,25,c,3.4)+P('M12,-39 C30,-28 30,-4 12,5 C22,-8 22,-26 12,-39Z',cd,0)+P('M-18,-26 Q-13,-37 -2,-38',w=4,s=cl)
  g+=P('M-7,-41 h14 v-7 h-14Z',cl,2.6)+P('M4,-48 q2,-14 18,-12',w=6)+P('M4,-48 q2,-14 18,-12',w=2.4,s='#7a7486')
  g+=O(-2,-16,17,cl,2.8)+O(-2,-16,13.5,'#a9d6dc',2.4)
  g+=P('M-13,-9 C-12,-28 8,-28 9,-9 Q5,-3 -2,-2.500 Q-10,-3 -13,-9Z','#f3c6a0',2)+P('M-13,-14 C-12,-28 8,-28 9,-14 Q-2,-22 -13,-14Z','#a5522c',2)+O(-6.5,-13,1.9,I,0)+O(3,-13,1.9,I,0)+P('M-10,-18 l5,-1 M1,-20 l5,2',w=2)+E(-2,-7,2.4,2.8,'#5c2430',1.6)
  g+=''.join(O(x,y,2,cl,1.4) for x,y in((-17,-16),(13,-16),(-2,-31),(-2,-1)))
  # hand cupped behind the "ear"
  g+=L('M-25,28 L-37,14 L-29,-4',su,11)+P('M-33,2 C-38,-8 -36,-20 -28,-24 C-23,-24 -24,-18 -26,-14 C-24,-8 -23,-2 -25,3Z','#f3c6a0',2.8)
  return g

def scene():
  C.R.seed(1870)
  lob,key=lobster()
  h=sea()+fishes()+squid()+glass()+bubbles()+wall()
  h+=C.layer(G(576,404,.86,diver()),0,0)+C.layer(G(529,414,.88,cook()),1,1)
  h+=C.layer(lob,0,1)+C.layer(G(130,392,.86,seal()+sealbook())+G(433,411,.9,captain()),1,0)+svg(key)
  return h
