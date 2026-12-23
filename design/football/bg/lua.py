import crowd as C
TITLE='Lua'
I='#17121c'
MIST=(0x3a,0x2f,0x70)
def _pitch():
  # lunar ground: soft bands, craters with a lit far rim, one trail of boot prints
  def cr(x,y,r): return f"<ellipse cx='{x}' cy='{y}' rx='{r}' ry='{r*.3:.0f}' fill='#8d84b4'/><ellipse cx='{x}' cy='{y+r*.05:.0f}' rx='{r*.88:.0f}' ry='{r*.23:.0f}' fill='#453b68'/><ellipse cx='{x}' cy='{y+r*.1:.0f}' rx='{r*.72:.0f}' ry='{r*.15:.0f}' fill='#584d7f'/>"
  s="<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1000 560' preserveAspectRatio='xMidYMin slice'><path fill='#6f659a' d='M0 0h1000v560H0z'/><path fill='#665b90' d='M0 70Q250 40 520 84T1000 66V560H0z'/><path fill='#5c5284' d='M0 250Q300 210 560 262T1000 236V560H0z'/><path fill='#534978' d='M0 420Q260 380 600 430T1000 404V560H0z'/>"
  s+=cr(90,52,58)+cr(905,58,66)+cr(560,34,34)+cr(300,24,22)+cr(955,190,74)+cr(40,222,64)+cr(575,292,80)+cr(250,300,40)+cr(660,500,110)
  s+="<g fill='#453b68'>"+''.join(f"<ellipse cx='{690+i*24}' cy='{52-i*5+(i%2)*9}' rx='7' ry='3.500'/>" for i in range(6))+"</g></svg>"
  return s.replace('<','%3C').replace('>','%3E').replace('#','%23')
PITCH='background:#5c5284 url("data:image/svg+xml,'+_pitch()+'") 50% 0/cover no-repeat;border-top-color:#b9b0dc'
CSS='''#v-lua .lua-dim{position:absolute;inset:0}
@media(orientation:landscape){#v-lua .lua-dim{background:linear-gradient(270deg,#100c2ecc 12%,#100c2e00 34%),linear-gradient(90deg,#100c2e99 8%,#100c2e00 26%)}}
#v-lua .lua-a{animation:lua-a 7s ease-in-out infinite alternate}
#v-lua .lua-b{animation:lua-b 5.5s ease-in-out infinite alternate}
#v-lua .lua-c{animation:lua-c 11s ease-in-out infinite alternate;transform-origin:89% 45%}
@keyframes lua-a{from{transform:translate(-3px,5px)}to{transform:translate(5px,-7px)}}
@keyframes lua-b{from{transform:translate(3px,-5px)}to{transform:translate(-3px,6px)}}
@keyframes lua-c{from{transform:translate(8px,3px) rotate(-3deg)}to{transform:translate(-14px,-4px) rotate(5deg)}}
@media(orientation:landscape){#v-lua .lua-park{display:none}}
@media(prefers-reduced-motion:reduce){#v-lua .lua-a,#v-lua .lua-b,#v-lua .lua-c{animation:none}}'''
G,G2,T,P,P2=('#79c558','#a3d256','#3fae94','#9a68d6','#c583dc')
class K:
  """small ink-line kit; k = how far the figure sinks into the mist"""
  def __init__(s,k): s.k=k; s.o=[]; s.ink=C.mix(I,k*.35)
  def c(s,h): return C.mix(h,s.k)
  def p(s,d,f,w=3): s.o.append(f'<path d="{d}" fill="{s.c(f)}" stroke="{s.ink}" stroke-width="{w}"/>')
  def l(s,d,col=None,w=2.6): s.o.append(f'<path d="{d}" stroke="{s.c(col) if col else s.ink}" stroke-width="{w}"/>')
  def sh(s,d,a=.2): s.o.append(f'<path d="{d}" fill="{s.ink}" fill-opacity="{a}"/>')
  def e(s,x,y,rx,ry,f,w=3): s.o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{s.c(f)}"'+(f' stroke="{s.ink}" stroke-width="{w}"' if w else '')+'/>')
  def dot(s,x,y,r): s.o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{s.ink}"/>')
  def limb(s,d,col,w): s.l(d,None,w+5); s.l(d,col,w)
  def eye(s,x,y,r,dx=0,dy=0,lid=None):
    s.e(x,y,r,r,'#fbf8ec',2.6); s.dot(round(x+dx*r*.4,1),round(y+dy*r*.4,1),round(r*.46,1)); s.e(round(x+dx*r*.4+r*.15,1),round(y+dy*r*.4-r*.18,1),round(r*.15,1),round(r*.15,1),'#ffffff',0)
    if lid: s.p(f'M{x-r},{y-r*.15:.1f} A{r},{r} 0 0 1 {x+r},{y-r*.15:.1f}Z',lid,2.4)
  def hand(s,x,y,col,a=0):  # three stubby fingers
    s.o.append(f'<path transform="translate({x} {y}) rotate({a})" d="M-6,4 C-9,-1 -13,-4 -11,-7 C-9,-10 -6,-6 -5,-5 C-6,-11 -4,-15 0,-15 C4,-15 6,-11 5,-5 C6,-6 9,-10 11,-7 C13,-4 9,-1 6,4 Q0,9 -6,4Z" fill="{s.c(col)}" stroke="{s.ink}" stroke-width="2.6"/>')
  def mouth(s,m,x=0,y=-8):
    if m=='grin': s.p(f'M{x-9},{y-3} Q{x},{y} {x+9},{y-3} C{x+8},{y+8} {x-8},{y+8} {x-9},{y-3}Z','#5a1b3c',2.4); s.p(f'M{x-5},{y-1.8} l1.500,4 2.500,-3.400Z M{x+2},{y-1.300} l2,3.400 2,-4Z','#fbf8ec',.8)
    if m=='tongue': s.l(f'M{x-9},{y-2} Q{x},{y+5} {x+9},{y-2}'); s.p(f'M{x+1},{y+1.500} C{x},{y+11} {x+8},{y+11} {x+7},{y}Z','#f08bb0',2.2)
    if m=='o': s.e(x,y+1,3.6,4.6,'#5a1b3c',2.4)
    if m=='wob': s.l(f'M{x-9},{y+1} q3,-5 6,0 t6,0 t6,-1')
    if m=='smile': s.l(f'M{x-8},{y-2} Q{x},{y+6} {x+8},{y-2}')
  def out(s,x,y,sc,flip=1,rot=0,vf=1): return f'<g transform="translate({x} {y})'+(f' rotate({rot})' if rot else '')+f' scale({sc*flip:.3f} {sc*vf:.3f})">'+''.join(s.o)+'</g>'

def head(q,col,kind,m,look,spots):
  dx,dy=look
  if kind=='stalk':
    q.limb('M-9,-34 Q-15,-44 -14,-52',col,5); q.limb('M9,-34 Q15,-44 14,-52',col,5)
    q.p('M-21,-20 C-22,-44 22,-44 21,-20 C21,-6 11,1 0,1 C-11,1 -21,-6 -21,-20Z',col); q.sh('M8,-37 C24,-34 23,-6 5,0 C14,-10 15,-26 8,-37Z')
    q.eye(-14,-56,8.5,dx,dy); q.eye(14,-56,8.5,dx,dy,col); q.dot(-3,-22,1.3); q.dot(3,-22,1.3); q.mouth(m,0,-12)
  elif kind=='egg':
    q.l('M-9,-46 Q-17,-54 -20,-62 M9,-46 Q17,-54 20,-62'); q.e(-20,-64,4.5,4.5,'#f2c14b',2.6); q.e(20,-64,4.5,4.5,'#f2c14b',2.6)
    q.p('M-25,-30 C-26,-56 26,-56 25,-30 C24,-12 10,1 0,1 C-10,1 -24,-12 -25,-30Z',col); q.sh('M11,-49 C32,-40 25,-8 3,0 C15,-14 19,-34 11,-49Z')
    q.eye(-10,-29,8.5,dx,dy); q.eye(10,-29,8.5,dx,dy); q.dot(-2,-18,1.2); q.dot(2,-18,1.2); q.mouth(m,0,-10)
  elif kind=='cyc':
    q.p('M-10,-42 C-14,-56 -20,-56 -22,-60 C-10,-62 -3,-54 -2,-44Z',col,2.8); q.p('M10,-42 C14,-56 20,-56 22,-60 C10,-62 3,-54 2,-44Z',col,2.8)
    q.p('M-23,-18 C-26,-52 26,-52 23,-18 C22,-3 12,1 0,1 C-12,1 -22,-3 -23,-18Z',col); q.sh('M10,-42 C28,-36 26,-3 4,0 C16,-10 18,-30 10,-42Z')
    q.eye(0,-28,12.5,dx,dy); q.mouth(m,0,-9)
  elif kind=='tri':
    q.p('M-6,-43 C-8,-58 4,-62 9,-55 C4,-56 3,-50 6,-43Z',col,2.8)
    q.p('M-28,-26 C-28,-50 28,-50 28,-26 C28,-8 15,1 0,1 C-15,1 -28,-8 -28,-26Z',col); q.sh('M14,-42 C34,-34 28,-4 4,0 C18,-10 21,-30 14,-42Z')
    q.eye(-16,-26,7,dx,dy); q.eye(0,-31,8,dx,dy); q.eye(16,-26,7,dx,dy); q.mouth(m,0,-10)
  if spots: q.o.append(f'<path d="M-15,-9 h.1 M-19,-15 h.1 M-12,-4 h.1" stroke="{q.ink}" stroke-opacity=".3" stroke-width="4"/>')

def band(q,kind,col):
  y={'egg':-41,'cyc':-41,'tri':-39,'stalk':-31}[kind]; w={'egg':20,'cyc':16,'tri':20,'stalk':17}[kind]
  q.l(f'M{-w},{y+1} Q0,{y-5} {w},{y+1}',None,9); q.l(f'M{-w},{y+1} Q0,{y-5} {w},{y+1}',col,4.5)

def alien(x,y,s,k,col,kind,m,pose,look=(0,0),shirt=None,flip=1,hb=None,spots=False):
  q=K(k); sh=shirt or col
  q.p('M-22,150 V26 C-22,9 -12,2 0,2 C12,2 22,9 22,26 V150Z',sh,3.2); q.sh('M10,4 C20,8 22,14 22,26 V150 H12Z')
  if shirt: q.p('M-10,2 Q0,14 10,2 Q0,-3 -10,2Z',col,2.6); q.l('M-21,38 H21','#efe6c8',5)
  else: q.e(0,40,12,20,'#e6e7a8' if col in(G,G2,T) else '#e8c9ef',0)
  if pose=='up1': q.limb('M-19,18 C-34,14 -36,-6 -32,-24',col,7); q.hand(-32,-30,col,-6); q.limb('M19,20 C31,28 30,40 24,46',col,7); q.hand(23,49,col,180)
  if pose=='up2': q.limb('M-19,18 C-36,14 -38,-8 -34,-26',col,7); q.hand(-34,-32,col,-8); q.limb('M19,18 C36,14 38,-8 34,-26',col,7); q.hand(34,-32,col,8)
  if pose=='out': q.limb('M-19,18 C-30,18 -34,6 -44,0',col,7); q.hand(-49,-3,col,-62); q.limb('M19,20 C31,28 30,40 24,46',col,7); q.hand(23,49,col,180)
  head(q,col,kind,m,look,spots)
  if hb: band(q,kind,hb)
  if pose=='down': q.limb('M-19,18 C-32,24 -32,38 -27,48',col,7); q.hand(-26,52,col,180); q.limb('M19,18 C32,24 32,38 27,48',col,7); q.hand(26,52,col,180)
  if pose=='sign':
    q.limb('M-19,20 C-32,14 -32,-26 -30,-50',col,7); q.limb('M19,20 C32,14 32,-26 32,-52',col,7)
    q.p('M-47,-110 L46,-114 L49,-54 L-45,-50Z','#ecdcae',3.2); q.l('M-22,-55 L25,-57','#c9b27c',2)
    q.o.append(f'<g fill="{q.ink}" text-anchor="middle" style="font:18px \'Lilita One\',\'Arial Black\',sans-serif" transform="rotate(-2.500)"><text x="3" y="-93" textLength="66">FORÇA,</text><text x="4" y="-73" textLength="80" lengthAdjust="spacingAndGlyphs">HUMANO!</text></g>')
    q.hand(-32,-49,col,0); q.hand(34,-51,col,0)
  return q.out(x,y,s,flip)

SUIT='#cfcbe0'
def face(q,skin,hair,m='grin',cx=0,cy=-22,girl=False):
  q.p(f'M{cx-12},{cy-2} C{cx-13},{cy-17} {cx+13},{cy-17} {cx+12},{cy-2} C{cx+12},{cy+8} {cx+6},{cy+13} {cx},{cy+13} C{cx-6},{cy+13} {cx-12},{cy+8} {cx-12},{cy-2}Z',skin,2.4)
  q.p(f'M{cx-13},{cy} C{cx-15},{cy-19} {cx+15},{cy-19} {cx+13},{cy} C{cx+10},{cy-8} {cx+2},{cy-6} {cx-3},{cy-9} C{cx-7},{cy-6} {cx-11},{cy-6} {cx-13},{cy}Z',hair,2.4)
  q.dot(cx-5,cy+1,1.9); q.dot(cx+5,cy+1,1.9)
  if m=='grin': q.p(f'M{cx-5},{cy+5} H{cx+5} C{cx+5},{cy+11} {cx-5},{cy+11} {cx-5},{cy+5}Z','#6e1f38',1.8)
  elif m=='o': q.e(cx,cy+7.5,2.4,3,'#6e1f38',1.8)
  else: q.l(f'M{cx-4},{cy+6} Q{cx},{cy+9.500} {cx+4},{cy+6}',None,2.2)
def helmet(q,skin,hair,m,cx=0,cy=-22):
  q.e(cx,cy,25,24,SUIT,3.2); q.e(cx,cy+.5,19.5,18.5,'#34598f',2.8); face(q,skin,hair,m,cx,cy+1)
  q.l(f'M{cx-14},{cy-6} Q{cx-11},{cy-14} {cx-4},{cy-15.500}','#e8f3ff',3)
def astro(x,y,s,k,skin,hair,m,pose,trim='#e0913f',flip=1):
  q=K(k)
  q.p('M-27,14 h54 v50 h-54Z','#918bb0',3)  # pack
  q.p('M-23,90 V24 C-23,8 -12,2 0,2 C12,2 23,8 23,24 V90Z',SUIT,3.2); q.sh('M11,4 C21,8 23,14 23,24 V90 H13Z',.18)
  def arm(d,hx,hy,cuff): q.limb(d,SUIT,11); q.l(cuff,trim,4); q.e(hx,hy,7,7.5,trim,2.8)
  if pose=='up1': arm('M-19,18 C-34,16 -35,0 -33,-16',-33,-24,'M-38,-6 L-28,-5'); arm('M19,20 C31,28 31,38 27,44',26,51,'M24,38 L35,42')
  if pose=='up2': arm('M-19,18 C-34,16 -36,0 -34,-16',-34,-24,'M-39,-6 L-29,-5'); arm('M19,18 C34,16 36,0 34,-16',34,-24,'M39,-6 L29,-5')
  q.p('M-12,24 h24 v16 h-24Z','#5a5488',2.6); q.e(-6,32,2.6,2.6,'#79c558',0); q.e(1,32,2.6,2.6,'#f2c14b',0); q.l('M7,28 v8','#e8f3ff',2.4)
  q.limb('M-12,2 Q0,8 12,2',trim,3); helmet(q,skin,hair,m)
  return q.out(x,y,s,flip)

def superpose(x,y,s,k,col,kind,flip=1,rot=0,vf=-1,**a):
  """side view of the exercise itself (faces left), usually upside down"""
  q=K(k); ast=kind=='astro'; w=13 if ast else 8; tr=a.get('trim','#e0913f'); foot=tr if ast else col
  # far limbs: supporting arm, extended leg
  q.limb('M24,2 C44,0 56,-4 78,-6',col,w+1); q.p('M76,-14 C84,-20 92,-20 92,-14 C92,-4 88,4 82,4 C76,4 74,-4 76,-14Z',foot,2.8)
  q.limb('M-24,6 L-23,38',col,w); 
  if ast: q.e(-24,46,8,6.5,tr,2.8)
  else: q.hand(-24,42,col,215)
  if ast: q.p('M-16,-30 h34 q5,0 5,5 v15 h-44 v-15 q0,-5 5,-5Z','#918bb0',3)
  q.p('M-34,-6 C-30,-18 28,-18 34,-8 C40,4 34,16 24,16 C4,20 -22,20 -32,12 C-37,8 -37,0 -34,-6Z',a.get('shirt') or col,3.2); q.sh('M-32,11 C-12,14 20,12 37,2 C36,12 32,16 24,16 C4,20 -22,20 -32,11Z')
  if ast: q.l('M8,-14 Q12,2 8,17',tr,4)
  elif a.get('shirt'): q.l('M2,-14 Q6,2 2,17','#efe6c8',5)
  q.limb('M24,8 C22,22 20,30 22,36 L50,38',col,w+1); q.p('M48,30 C54,27 62,24 63,29 C64,37 60,45 54,45 C48,45 46,37 48,30Z',foot,2.8)
  q.limb('M-24,0 C-44,0 -58,-6 -76,-10',col,w)
  if ast: q.e(-83,-11,8,7,tr,2.8)
  else: q.hand(-80,-11,col,-82)
  h=K(k)
  if ast: helmet(h,a['skin'],a['hair'],a['m'])
  else: head(h,col,kind,a['m'],a.get('look',(-.8,0)),True)
  if a.get('hb'): band(h,kind,a['hb'])
  q.o.append('<g transform="translate(-42 -8) rotate(-8) scale(.92)">'+''.join(h.o)+'</g>')
  return q.out(x,y,s,flip,rot,vf)

def confused(x,y,s,k):
  q=K(k); col=P2
  q.p('M-24,90 V26 C-24,9 -12,2 0,2 C12,2 24,9 24,26 V90Z','#3fae94',3.2); q.sh('M11,4 C22,8 24,14 24,26 V90 H13Z'); q.p('M-10,2 Q0,14 10,2 Q0,-3 -10,2Z',col,2.6); q.l('M-23,40 H23','#efe6c8',5)
  def mitt(X,Y,t,a):
    q.hand(X,Y,col,a); q.e(X,Y-1,7,7,'#fbf0c4',2); q.o.append(f'<text x="{X}" y="{Y+3.6}" fill="{q.ink}" text-anchor="middle" style="font:13px \'Lilita One\',\'Arial Black\',sans-serif">{t}</text>')
  q.limb('M-20,18 C-40,18 -44,-6 -40,-28',col,7.5); mitt(-40,-36,'D',-8)
  q.limb('M20,18 C40,18 46,-2 42,-22',col,7.5); mitt(42,-30,'E',8)
  q.limb('M20,32 C44,38 58,26 60,12',col,7.5); mitt(61,4,'?',14)
  q.l('M-12,-40 Q-19,-48 -18,-58 M12,-40 Q19,-48 18,-58'); q.e(-18,-61,4.5,4.5,'#f2c14b',2.6); q.e(18,-61,4.5,4.5,'#f2c14b',2.6)
  q.p('M-26,-24 C-27,-50 27,-50 26,-24 C25,-7 12,1 0,1 C-12,1 -25,-7 -26,-24Z',col); q.sh('M12,-43 C32,-36 27,-6 4,0 C17,-10 20,-30 12,-43Z')
  q.eye(-10,-25,8.5,-.9,-.5); q.eye(10,-25,8.5,.9,-.3); q.l('M-19,-35 L-7,-39 M19,-36 L7,-40',None,3); q.mouth('wob',0,-9)
  q.p('M-27,-38 c-5,7 -4,11 0,11 c4,0 5,-4 0,-11Z','#a9dcf5',2)
  return q.out(x,y,s)

def cow(x,y,s,k):
  q=K(k); W='#ddd7e4'
  q.l('M44,-10 C62,-14 58,-34 70,-36',None,7); q.l('M44,-10 C62,-14 58,-34 70,-36',W,2.6); q.p('M68,-42 C78,-48 82,-38 76,-32 C70,-30 66,-34 68,-42Z','#4a3f5c',2.6)
  for d,hx,hy,a in(('M-22,14 C-26,26 -34,32 -40,40',-43,44,40),('M34,14 C40,26 48,28 56,34',59,37,-50)):
    q.limb(d,'#b9b2c8',9); q.o.append(f'<path transform="translate({hx} {hy}) rotate({a})" d="M-7,-5 h14 l1,10 h-16Z" fill="{q.c("#4a3f5c")}" stroke="{q.ink}" stroke-width="2.6"/>')
  q.p('M6,16 C4,30 24,32 24,16Z','#eba3b4',2.6); q.l('M11,27 v4 M18,27 v4','#eba3b4',4)
  q.p('M-34,-14 C-28,-28 38,-28 46,-12 C52,4 46,20 30,20 C10,24 -16,24 -28,18 C-38,12 -38,-4 -34,-14Z',W,3.2)
  q.o.append(f'<path d="M-6,-24 C10,-26 18,-22 16,-12 C12,-2 -2,-2 -8,-10 C-12,-16 -12,-22 -6,-24Z M30,20 C24,12 30,4 40,6 L48,2 C48,14 42,20 30,20Z M-22,8 C-14,4 -8,10 -12,16 C-18,20 -26,14 -22,8Z" fill="{q.c("#4a3f5c")}"/>')
  q.sh('M-32,13 C-10,18 30,16 48,0 C48,14 42,20 30,20 C10,24 -16,24 -32,13Z',.18)
  for d,hx,hy,a in(('M-12,18 C-12,32 -18,38 -20,48',-21,53,12),('M22,18 C26,32 34,36 38,46',40,51,-22)):
    q.limb(d,W,10); q.o.append(f'<path transform="translate({hx} {hy}) rotate({a})" d="M-7,-5 h14 l1,10 h-16Z" fill="{q.c("#4a3f5c")}" stroke="{q.ink}" stroke-width="2.6"/>')
  # head
  q.p('M-58,-44 C-66,-50 -66,-58 -62,-60 C-60,-54 -56,-52 -52,-50Z M-38,-46 C-32,-52 -32,-60 -36,-62 C-38,-56 -42,-54 -46,-52Z','#f0dfae',2.4)
  q.p('M-62,-38 C-74,-44 -78,-36 -74,-32 C-70,-28 -64,-30 -60,-32Z M-36,-38 C-24,-46 -20,-36 -24,-32 C-28,-28 -34,-30 -38,-32Z','#4a3f5c',2.6)
  q.p('M-64,-34 C-66,-56 -32,-56 -34,-34 C-34,-22 -36,-12 -49,-12 C-62,-12 -64,-22 -64,-34Z',W,3)
  q.o.append(f'<path d="M-47,-50 C-34,-50 -34,-40 -36,-30 C-42,-26 -48,-34 -47,-50Z" fill="{q.c("#4a3f5c")}"/>')
  q.eye(-56,-35,5,-.5,.2); q.eye(-42,-35,5,-.5,.2)
  q.p('M-66,-18 C-66,-28 -32,-28 -32,-18 C-32,-8 -40,-5 -49,-5 C-58,-5 -66,-8 -66,-18Z','#eba3b4',2.8); q.dot(-55,-18,2); q.dot(-43,-18,2); q.l('M-55,-12 Q-49,-8 -43,-12',None,2.4)
  q.o.append(f'<ellipse cx="-49" cy="-32" rx="34" ry="33" fill="#9fc8ee" fill-opacity=".2" stroke="{q.ink}" stroke-width="3.4"/><path d="M-76,-40 Q-70,-56 -56,-60" stroke="#eef6ff" stroke-width="4"/>')
  q.limb('M-66,-2 Q-48,8 -31,-2','#e0913f',5); q.p('M-56,6 h13 l3,13 h-19Z','#f2c14b',2.6); q.dot(-49.500,20,2.4)
  return q.out(x,y,s,1,-10)

def rocket(x,y,s,k):
  q=K(k)
  q.l('M-20,86 L-42,128 M20,86 L42,128',None,9); q.l('M-20,86 L-42,128 M20,86 L42,128','#9d98b8',4); q.p('M-52,126 h20 v6 h-20Z M32,126 h20 v6 h-20Z','#9d98b8',2.8)
  q.p('M-26,40 C-48,52 -52,76 -48,100 L-22,86Z M26,40 C48,52 52,76 48,100 L22,86Z','#d98a3e',3.2); q.p('M-13,90 h26 l6,16 h-38Z','#5a5488',3)
  q.p('M0,-72 C30,-40 38,30 22,92 H-22 C-38,30 -30,-40 0,-72Z','#d9d3e2',3.4); q.sh('M4,-66 C30,-38 38,30 22,92 H8 C18,40 18,-30 4,-66Z')
  q.p('M0,-72 C13,-58 20,-42 25,-24 Q0,-15 -25,-24 C-20,-42 -13,-58 0,-72Z','#d98a3e',3.2); q.l('M0,-72 V-86'); q.e(0,-88,4,4,'#f2c14b',2.6)
  q.l('M-29,56 Q0,66 29,56','#3fae94',9); q.l('M-29.500,51 Q0,61 29.500,51 M-28,62 Q0,72 28,62',None,2.2)
  q.e(0,8,17,17,'#f2c14b',3); q.e(0,8,12,12,'#2f4f86',2.6)  # a cat minds the ship
  q.p('M-8,18 V6 L-7,-2 L-2,2 H3 L8,-2 L9,6 V18 Q0,21 -8,18Z','#e8a55a',2); q.dot(-3,9,1.5); q.dot(4,9,1.500); q.l('M-1,13 l1.500,1.500 1.500,-1.500',None,1.600)
  q.p('M9,72 l17,-2 1,17 -17,2Z','#f6e58a',2.2); q.l('M13,77 l9,-1 M13,82 l7,-1',None,1.800)
  return q.out(x,y,s,1,3)
def ufo(x,y,s,k):
  q=K(k)
  q.l('M-26,20 L-36,46 M26,20 L36,46',None,8); q.l('M-26,20 L-36,46 M26,20 L36,46','#9d98b8',3.4)
  q.p('M-26,-6 C-26,-42 26,-42 26,-6Z','#7fb6d8',3); q.l('M-17,-14 Q-15,-25 -6,-28','#e8f3ff',3.4)
  q.p('M-62,8 C-50,-14 50,-14 62,8 C50,28 -50,28 -62,8Z','#5c9c93',3.4); q.sh('M-62,8 C-30,18 30,18 62,8 C50,28 -50,28 -62,8Z',.25)
  for X in(-40,-20,0,20,40): q.e(X,7 if abs(X)>30 else 10,4.5,4,'#f2c14b',2.2)
  return q.out(x,y,s)
def sign(x,y,s,k):
  q=K(k); q.l('M0,0 V74',None,8); q.l('M0,0 V74','#9d98b8',3.4); q.p('M-20,-42 h40 v40 h-40Z','#3d6fb0',3); q.p('M-27,2 h54 v17 h-54Z','#e4ddcb',3)
  q.o.append(f'<g text-anchor="middle" style="font:34px \'Lilita One\',\'Arial Black\',sans-serif"><text y="-10" fill="{q.c("#ffffff")}">P</text><text y="15.500" style="font-size:12px" textLength="46" lengthAdjust="spacingAndGlyphs" fill="{q.ink}">SÓ OVNIS</text></g>')
  return q.out(x,y,s,1,-4)

def scene():
  C.R.seed(69); old=C.NAVY; C.NAVY=MIST; R=C.R
  try: return _scene(R)
  finally: C.NAVY=old
def _scene(R):
  def star(n): return ''.join(f'<circle cx="{R.randint(-10,610)}" cy="{R.randint(0,330)}" r="{R.choice([.8,1.1,1.6])}" fill="{R.choice(["#fff","#ffe9b8","#c9d4ff"])}" fill-opacity="{R.choice([.45,.65,.85])}"/>' for _ in range(n))
  spark=lambda x,y,r:f'<path d="M{x},{y-r} Q{x},{y} {x+r},{y} Q{x},{y} {x},{y+r} Q{x},{y} {x-r},{y} Q{x},{y} {x},{y-r}Z" fill="#fff3c8"/>'
  V=C.V; L=lambda cls,g:f'<svg class="{cls}" {V} fill="none" stroke-linecap="round" stroke-linejoin="round">{g}</svg>'
  # --- sky, ringed planet (its smallest moon is a football), Earth
  planet=f'<g transform="translate(66 236) rotate(-18)"><path d="M-58,0 A58,15 0 0 1 58,0" stroke="{I}" stroke-width="12"/><path d="M-58,0 A58,15 0 0 1 58,0" stroke="#b58a6a" stroke-width="6.500"/><circle r="31" fill="#b0608c" stroke="{I}" stroke-width="3"/><path d="M-26,-11 Q0,-1 26,-11 M-27,3 Q0,14 27,3 M-21,17 Q0,25 21,17" stroke="#cf86a4" stroke-width="5"/><path d="M8,-30 A31,31 0 0 1 -14,28 A36,36 0 0 0 8,-30Z" fill="{I}" fill-opacity=".28"/><circle r="31" stroke="{I}" stroke-width="3"/><path d="M-58,0 A58,15 0 0 0 58,0" stroke="{I}" stroke-width="12"/><path d="M-58,0 A58,15 0 0 0 58,0" stroke="#d3aa80" stroke-width="6.500"/></g>'
  ball=f'<g transform="translate(118 212) rotate(14) scale(.2)"><circle r="31" fill="#d8d4e6" stroke="{I}" stroke-width="7"/><path d="M0,-13L12,-4 8,11 -8,11 -12,-4Z" fill="{I}"/><path d="M0,-13V-29M12,-4L28,-9M8,11L17,25M-8,11L-17,25M-12,-4L-28,-9" stroke="{I}" stroke-width="5"/></g>'
  earth=f'<g transform="translate(292 312)"><circle r="136" fill="#6fa8e8" fill-opacity=".10"/><circle r="122" fill="#6fa8e8" fill-opacity=".16"/><circle r="108" fill="#3d7dbb" stroke="{I}" stroke-width="3.500"/><path d="M-88,-62 C-66,-92 -30,-104 -8,-100 C-12,-88 -28,-84 -24,-72 C-36,-66 -34,-52 -48,-50 C-50,-36 -66,-32 -72,-18 C-84,-18 -96,-30 -100,-40Z M16,-66 C30,-82 56,-78 72,-66 C90,-50 100,-26 104,-10 C96,0 84,-6 80,8 C70,24 62,40 50,38 C40,34 46,14 34,6 C20,8 6,0 8,-16 C10,-28 22,-30 20,-42 C14,-48 10,-58 16,-66Z M-60,4 C-44,-2 -28,10 -26,24 C-34,40 -40,56 -50,54 C-60,40 -70,18 -60,4Z" fill="#5a9e6c" stroke="{I}" stroke-width="2.200" stroke-opacity=".6"/><path d="M-70,-50 h42 M-48,-42 h34 M2,-90 h36 M14,-82 h40 M30,-22 h44 M46,-14 h40 M-14,-20 h16 M-96,6 h30" stroke="#dbe8f6" stroke-opacity=".85" stroke-width="7"/><path d="M42,-99 A108,108 0 1 1 -72,80 A128,128 0 0 0 42,-99Z" fill="#141040" fill-opacity=".34"/><path d="M-95,-34 A101,101 0 0 1 -34,-95" stroke="#b9dcff" stroke-width="5" stroke-opacity=".8"/></g>'
  h=f'<svg {V} fill="none" stroke-linecap="round" stroke-linejoin="round"><defs><linearGradient id="lua-s" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#0c0a26"/><stop offset=".5" stop-color="#1d1549"/><stop offset=".8" stop-color="#4a2f7d"/></linearGradient></defs><rect x="-300" width="1200" height="500" fill="url(#lua-s)"/><path d="M-300,150 C-60,70 120,150 260,90 C420,20 520,90 900,-20 V70 C600,130 520,170 400,150 C240,130 120,240 -300,230Z" fill="#6a3f9c" fill-opacity=".22"/><path d="M-300,180 C-40,110 130,176 280,116 C430,56 560,104 900,20 V46 C600,120 440,96 330,130 C180,176 60,180 -300,212Z" fill="#a05ab0" fill-opacity=".16"/>{star(95)}<path d="M548,18 L488,50 L546,23Z" fill="#fff3c8" fill-opacity=".45"/>{spark(549,19,8)}{earth}{planet}{ball}</svg>'
  h+=L('tw',''.join(spark(*a) for a in((152,196,7),(410,196,6),(588,205,7),(20,290,6),(470,280,6),(212,40,7),(560,30,6),(24,30,5))))
  h+='<div class="lua-dim"></div>'
  h+=L('lua-a',superpose(172,266,.5,.1,SUIT,'astro',1,8,skin='#c98a5e',hair='#2e2430',m='grin',trim='#3fae94')+superpose(400,256,.46,.1,G2,'stalk',-1,14,m='tongue',shirt='#d98a3e'))
  h+=L('lua-c',cow(540,252,.55,.1))
  # --- ridges, landing site
  def crat(x,y,r,a,b,c): return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.26:.1f}" fill="{a}" stroke="{I}" stroke-opacity=".5" stroke-width="2"/><ellipse cx="{x}" cy="{y+r*.05:.1f}" rx="{r*.82:.1f}" ry="{r*.17:.1f}" fill="{b}"/>'
  far=f'<path d="M-300,350 L-20,322 L18,300 L44,312 L78,306 L112,330 L170,344 L250,350 L330,346 L372,330 L404,336 L446,312 L482,300 L508,310 L540,302 L580,318 L640,310 L900,340 V500 H-300Z" fill="#5b4c92" stroke="{I}" stroke-width="3.200"/><path d="M18,300 L30,330 L16,356 M78,306 L70,334 M482,300 L474,326 L488,350 M540,302 L552,330" stroke="#46397a" stroke-width="5"/><path d="M-10,322 L16,306 M50,314 L74,309 M450,315 L478,304 M514,311 L536,305" stroke="#8a79c4" stroke-width="3.500"/>'
  mid=f'<path d="M-300,372 C-60,352 60,364 150,372 C250,380 330,362 420,366 C500,370 560,354 900,366 V500 H-300Z" fill="#6f62a4" stroke="{I}" stroke-width="3.200"/><path d="M-20,366 C50,362 100,370 146,376 M440,371 C500,374 550,364 610,363" stroke="#a094d2" stroke-width="3"/>'+crat(250,392,40,'#9186c0','#4f4380',0)+crat(545,386,40,'#9186c0','#4f4380',0)+crat(30,384,30,'#9186c0','#4f4380',0)
  h+=L('',far+'<g class="lua-park">'+ufo(560,322,.52,.36)+sign(494,330,.56,.22)+'</g>'+mid+rocket(436,346,.5,.12))
  h+=L('lua-b',superpose(306,322,.56,.04,P,'cyc',1,-6,m='grin',hb='#f2c14b'))
  # --- far row (small, misty)
  g=['','']; H=['egg','cyc','stalk','tri']; cols=[G,P,T,G2,P2]
  for n,x in enumerate((-14,46,112,172,204,240,278,334,408,474,530,580,618)):
    g[n%2]+=alien(x+R.randint(-3,3),394+R.randint(-4,4),.44*R.uniform(.92,1.08),.34,cols[(n*2)%5],H[(n*3+1)%4],R.choice(['grin','smile','tongue','o']),R.choice(['up1','up1','up2','out']),(.5 if x<250 else -.6,.3),R.choice([None,'#8f5fc4','#4f7fc0']),R.choice([1,-1]),spots=True)
  h+=C.layer(g[0],0,0)+C.layer(g[1],1,0)
  # --- front row
  a=astro(8,418,.82,.06,'#8c5a3c','#17121c','grin','up1')+confused(376,406,.9,.04)+alien(238,424,.8,.08,T,'tri','grin','up1',(-.5,.4))+astro(508,416,.8,.06,'#f3c6a0','#c98a3a','o','up1','#9a68d6')+alien(610,420,.82,.06,T,'cyc','tongue','up1',(-.8,.4),'#d98a3e')
  b=alien(76,443,.66,.06,G,'egg','grin','sign',(.8,.2))+alien(140,430,.7,.08,P,'cyc','grin','up1',(.8,.3),'#4f7fc0')+alien(306,430,.72,.08,G2,'egg','o','up1',(-.7,.3))+alien(454,428,.7,.06,G,'tri','o','down',(-.7,-.6),hb='#e0913f')+alien(560,424,.8,.06,G2,'egg','grin','up1',(-.8,.4),'#7a55b8',hb='#e8f3ff')
  h+=C.layer(b,0,1)+C.layer(a,1,1)
  rim=f'<path d="M-300,452 C-40,440 60,452 170,450 C300,446 400,458 480,450 C560,442 640,450 900,446 V500 H-300Z" fill="#8278b2" stroke="{I}" stroke-width="3.500"/><path d="M-10,452 C60,456 110,456 166,455 M380,457 C440,459 500,452 590,451" stroke="#b9b0dc" stroke-width="3.500"/>'+crat(60,472,46,'#a69ccc','#5a4e88',0)+crat(330,470,34,'#a69ccc','#5a4e88',0)+crat(470,474,40,'#a69ccc','#5a4e88',0)
  return h+L('',rim)
