import crowd as C, math
TITLE='Fundo do mar'
I='#17121c'; SAND='#cfb27a'
_tile="<svg xmlns='http://www.w3.org/2000/svg' width='240' height='150' fill='none' stroke-linecap='round'><g stroke='%23b79a63' stroke-width='4'><path d='M8,26 q22,-12 44,0 t44,0'/><path d='M136,54 q20,-11 40,0 t40,0'/><path d='M34,98 q20,-11 40,0 t40,0'/><path d='M150,128 q18,-10 36,0'/></g><g stroke='%23e3ca94' stroke-width='3'><path d='M12,33 q20,-11 40,0 t40,0'/><path d='M140,61 q18,-10 36,0 t36,0'/><path d='M38,105 q18,-10 36,0 t36,0'/></g><g fill='%23a98c58'><circle cx='120' cy='20' r='2.500'/><circle cx='20' cy='70' r='2'/><circle cx='206' cy='98' r='2.500'/><circle cx='130' cy='92' r='2'/><circle cx='196' cy='18' r='2'/></g></svg>"
PITCH=f'background:{SAND} url("data:image/svg+xml,{_tile.replace("<","%3C").replace(">","%3E")}");border-top-color:{SAND}'
CSS='''
#v-mar .mar-rays{animation:mar-ray 5s ease-in-out infinite alternate}@keyframes mar-ray{to{opacity:.45}}
#v-mar .mar-sub{animation:mar-sub 7s ease-in-out infinite alternate}@keyframes mar-sub{from{transform:translate(-.8%,.6%)}to{transform:translate(1%,-.8%)}}
#v-mar .mar-bub{animation:mar-bub 9s linear infinite}@keyframes mar-bub{0%{transform:translateY(14%);opacity:0}15%,75%{opacity:1}100%{transform:translateY(-42%);opacity:0}}
#v-mar #mar-brush{animation:mar-brush .38s ease-in-out infinite alternate}@keyframes mar-brush{from{transform:translate(-3px,1px)}to{transform:translate(5px,-1px)}}
#v-mar #mar-lid{transform-origin:66px 402px;animation:mar-lid 3.4s ease-in-out infinite alternate}@keyframes mar-lid{0%,25%{transform:rotate(17deg)}80%,100%{transform:rotate(0)}}
#v-mar #mar-puff{transform-origin:553px 413px;animation:mar-puff 2.4s ease-in-out infinite alternate}@keyframes mar-puff{from{transform:scale(.92)}to{transform:scale(1.06)}}
@media(prefers-reduced-motion:reduce){#v-mar .mar-rays,#v-mar .mar-sub,#v-mar .mar-bub,#v-mar #mar-brush,#v-mar #mar-lid,#v-mar #mar-puff{animation:none}}
'''
n=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
def P(d,f='none',w=3,s=I,x=''): return f'<path d="{d}" fill="{f}"'+(f' stroke="{s}" stroke-width="{w}"' if w else '')+f' {x}/>'
def O(x,y,r,f='none',w=3,s=I,ry=None,x2=''):
  t=f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(r)}" ry="{n(ry)}"' if ry else f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}"'
  return t+f' fill="{f}"'+(f' stroke="{s}" stroke-width="{w}"' if w else '')+f' {x2}/>'
def G(x,y,s,b,r=0,sx=None): return f'<g transform="translate({x} {y})'+(f' rotate({r})' if r else '')+f' scale({s if sx is None else sx} {s})">{b}</g>'
def S(b,cls=''): return f'<svg {C.V}'+(f' class="{cls}"' if cls else '')+f' fill="none" stroke-linecap="round" stroke-linejoin="round">{b}</svg>'
def T(x,y,t,sz,f=I,x2=''): return f'<text x="{x}" y="{y}" text-anchor="middle" fill="{f}" stroke="none" style="font:{sz}px \'Lilita One\',\'Arial Black\',sans-serif" {x2}>{t}</text>'
def bez(p,t):
  u=1-t; return [u**3*p[0][i]+3*u*u*t*p[1][i]+3*u*t*t*p[2][i]+t**3*p[3][i] for i in(0,1)]
def nrm(p,t):
  a,b=bez(p,max(0,t-.01)),bez(p,min(1,t+.01)); dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy) or 1; return -dy/l,dx/l
def tent(p,w0,w1,col,shade,suck,side):
  L=[];Rr=[];N=10; SH=[]
  for i in range(N+1):
    t=i/N; x,y=bez(p,t); a,b=nrm(p,t); w=(w0*(1-t)+w1*t)/2
    L.append((x+a*w,y+b*w)); Rr.append((x-a*w,y-b*w)); SH.append((x+a*w*side*.55,y+b*w*side*.55))
  f=lambda q:' '.join(f'{n(x)},{n(y)}' for x,y in q)
  o=P('M'+f(L)+f' A{w1/2},{w1/2} 0 0 0 {n(Rr[-1][0])},{n(Rr[-1][1])} L'+f(Rr[:-1][::-1])+'Z',col,3)
  for t in(.3,.45,.6,.74,.87):
    x,y=bez(p,t); a,b=nrm(p,t); w=(w0*(1-t)+w1*t)/2; o+=O(x+a*w*side*.42,y+b*w*side*.42,w*.34,suck,0)
  return o

def octopus():
  col,dk,li='#9a66d8','#7a49b5','#e3c4ff'; o=''
  arms=[[(12,30),(26,60),(46,66),(62,50)],[(18,28),(48,46),(66,38),(78,12)],[(20,22),(56,26),(54,-6),(71,-28)],[(18,16),(46,14),(32,-26),(43,-58)]]
  back=''; bells=''
  pl=['#ffd23f','#ff8f4a','#4fd0a0','#f7f5ee']
  for k,a in enumerate(arms):
    for m in(-1,1):
      p=[(m*x,y) for x,y in a]
      back+=tent(p,17,8.5,col,dk,li,-m if k<3 else -m)
      x,y=p[3]; rot=m*[28,14,-8,-14][k]
      b=P('M-13,0 H13',w=8)+P('M-13,0 H13',w=3.5,s='#cfd6df')
      for q in(-1,1): b+=f'<rect x="{q*12.5-4}" y="-10" width="8" height="20" rx="2.500" fill="{pl[k]}" stroke="{I}" stroke-width="2.600"/><rect x="{q*18.5-2.5}" y="-6" width="5" height="12" rx="2" fill="{pl[k]}" stroke="{I}" stroke-width="2.600"/>'
      b+=P('M-1,-5.500 C5,-6 6,5 0,6 C-6,6 -6,-5 -1,-5.500Z',col,2.6)
      bells+=G(n(x),n(y),1,b,rot)
  o+=back+bells
  # head
  o+=P('M-26,30 C-22,14 -34,4 -34,-16 C-34,-42 -18,-54 0,-54 C18,-54 34,-42 34,-16 C34,4 22,14 26,30 C20,38 12,34 8,38 C3,42 -3,42 -8,38 C-12,34 -20,38 -26,30Z',col,3.4)
  o+=P('M20,-46 C30,-38 34,-28 34,-16 C34,4 22,14 26,30 C22,35 16,34 12,35 C10,16 24,2 22,-20 C22,-32 20,-40 20,-46Z',dk,0,x='fill-opacity=".55"')
  o+=P('M-24,-34 C-20,-42 -14,-46 -7,-47',w=5,s=li,x='stroke-opacity=".8"')
  # sweatband
  o+=P('M-34,-22 C-20,-31 20,-31 34,-22 L33.500,-32 C20,-41 -20,-41 -33.500,-32Z','#ffd23f',3)+P('M-31,-28 C-18,-36 18,-36 31,-28',w=2.6,s='#ff8f4a')
  # straining eyes
  o+=O(-12,-10,10,'#fff',2.8,ry=11)+O(12,-10,10,'#fff',2.8,ry=11)+O(-8.5,-9,4,I,0)+O(8.5,-9,4,I,0)+O(-9.7,-11,1.3,'#fff',0)+O(7.3,-11,1.3,'#fff',0)
  o+=P('M-25,-17 L-9,-24 M25,-17 L9,-24',w=4.4)
  o+=P('M-15,8 C-8,3 8,3 15,8 C16,16 8,20 0,20 C-8,20 -16,16 -15,8Z','#fff',2.8)+P('M-15,12.500 H15 M-8,6 V18 M0,5 V20 M8,6 V18',w=1.8)
  o+=O(-23,5,5,'#ff8fb8',0,ry=3.4,x2='fill-opacity=".8"')+O(23,5,5,'#ff8fb8',0,ry=3.4,x2='fill-opacity=".8"')
  for x,y,r in((-44,-26,-24),(40,-78+48,24)): o+=G(x,y,1,P('M0,-7 C5,0 4,6 0,6 C-4,6 -5,0 0,-7Z','#bdeeff',2),r)
  return o

def crab():
  c,d,l='#f58a3c','#cf6426','#ffc58a'; o=''
  for m in(-1,1):
    for a in((26,14,42,10,47,24),(24,18,37,18,40,30),(18,21,27,24,29,33)):
      q=f'M{m*a[0]},{a[1]} L{m*a[2]},{a[3]} L{m*a[4]},{a[5]}'; o+=P(q,w=10)+P(q,w=5,s=d)
    q=f'M{m*30},2 L{m*43},-6 L{m*40},-20'; o+=P(q,w=13)+P(q,w=7.5,s=c)
    # card
    o+=G(m*41,-53,1,f'<rect x="-18" y="-15" width="36" height="34" rx="4" fill="#fff8e4" stroke="{I}" stroke-width="3"/><path d="M-13,-10 H13" stroke="#ffd23f" stroke-width="3"/>'+T(0,10,'10',21,'#1d2a5b'),m*7)
    # claw grips the card from below
    o+=G(m*40,-22,.9,P('M-9,8 C-16,-2 -13,-14 -4,-15 C-5,-9 -3,-6 0,-4 C3,-6 5,-9 4,-15 C13,-14 16,-2 9,8 C4,12 -4,12 -9,8Z',c,3)+P('M-9,-1 C-9,-5 -8,-8 -7,-9',w=2.6,s=l))
  for m in(-1,1): o+=P(f'M{m*9},-10 L{m*11},-24',w=8)+P(f'M{m*9},-9 L{m*11},-24',w=3.6,s=c)
  o+=P('M-34,4 C-34,-14 -16,-18 0,-18 C16,-18 34,-14 34,4 C32,20 18,26 0,26 C-18,26 -32,20 -34,4Z',c,3.4)
  o+=P('M34,4 C32,20 18,26 0,26 C-12,26 -22,24 -28,17 C-6,22 20,18 26,-10 C31,-7 34,-2 34,4Z',d,0,x='fill-opacity=".6"')+P('M-25,-4 C-21,-10 -14,-12 -9,-12.500',w=4,s=l)
  o+=O(-11,-27,8.5,'#fff',2.8)+O(11,-27,8.5,'#fff',2.8)+O(-9,-26,3.4,I,0)+O(9,-26,3.4,I,0)+P('M-19,-35 L-6,-37 M19,-39 L7,-41',w=3.6)
  o+=P('M0,1 C-3,-5 -9,-4 -13,-1 C-17,2 -20,0 -20,-5 C-26,2 -22,9 -14,8 C-8,8 -4,8 0,4 C4,8 8,8 14,8 C22,9 26,2 20,-5 C20,0 17,2 13,-1 C9,-4 3,-5 0,1Z','#4a2c1e',2)+P('M-5,10.500 Q0,14 5,10.500',w=2.4)
  o+=P('M0,19 L-12,13 V25Z M0,19 L12,13 V25Z','#3f66c9',2.6)+O(0,19,3,'#3f66c9',2.4)
  return o

def puffer():
  Y='#ffd65a'; o=''; pts=[]
  for i in range(18):
    a=math.tau*i/18+.17; a0,a1=a-.13,a+.13
    pts.append(f'M{n(27*math.cos(a0))},{n(27*math.sin(a0))} L{n(38*math.cos(a))},{n(38*math.sin(a))} L{n(27*math.cos(a1))},{n(27*math.sin(a1))}Z')
  o+=P('M26,-6 C38,-20 46,-16 44,-6 C50,-2 48,8 42,9 C38,14 32,10 27,7Z','#f0973a',3)+P('M33,-4 L42,-8 M34,2 L44,2',w=2)
  o+=P(' '.join(pts),'#f0973a',2.4)+P('M-10,-27 C-8,-40 8,-41 12,-27Z','#f0973a',2.8)
  o+=O(0,0,29,Y,3.4)+P('M-27,10 C-14,18 14,18 27,10 C22,24 10,29 0,29 C-10,29 -22,24 -27,10Z','#fff3cf',0)+P('M24,-16 A29,29 0 0 1 12,26 C22,12 22,-4 16,-24Z','#d98a2e',0,x='fill-opacity=".35"')
  for x,y,r in((4,-22,3),(13,-17,2.4),(20,-8,2.6),(-5,-24,2)): o+=O(x,y,r,'#d98a2e',0)
  # bulging eyes and red cheeks, mouth sealed
  o+=O(-13,-8,9,'#fff',2.8)+O(7,-8,9,'#fff',2.8)+O(-8.5,-7,3,I,0)+O(2.5,-7,3,I,0)
  o+=P('M-23,-15 L-14,-21 M17,-15 L8,-21',w=3)
  o+=O(-18,8,7.5,'#ff7d6b',2.2)+O(11,8,7.5,'#ff7d6b',2.2)
  o+=P('M-8,8 C-6,4 -4,4 -3.500,6 C-3,4 -1,4 1,8 C-1,13 -6,13 -8,8Z','#e2577b',2.2)+P('M-7,8.500 H0',w=1.6)
  o+=P('M30,10 V16',w=5)+O(30,24,9.5,'#f7f5ee',3)+P('M30,18.500 V24 L34,26',w=2.2,s='#d7263d')+P('M20,4 C32,-1 40,8 31,17 C25,17 20,12 20,4Z','#f0973a',2.8)
  return o

def shark():
  c,d,b='#8fa9c9','#6683a8','#e6eef2'; o=''
  o+=P('M-50,0 C-58,-6 -66,-22 -82,-30 C-80,-14 -76,-4 -72,3 C-78,10 -80,22 -78,34 C-66,28 -56,16 -48,10Z',c,3.4)+P('M-72,3 C-78,10 -80,22 -78,34 C-66,28 -56,16 -48,10Z',d,0,x='fill-opacity=".6"')
  o+=P('M-14,-27 C-14,-42 -20,-52 -28,-58 C-8,-58 10,-46 18,-30Z',c,3.4)+P('M-34,16 C-38,26 -44,32 -50,34 C-36,38 -24,30 -20,20Z',d,3)
  o+=P('M-56,3 C-34,-24 6,-38 42,-30 C62,-25 74,-13 72,-6 C70,0 62,1 57,2 C60,14 48,32 18,34 C-14,34 -40,20 -56,8Z',c,3.6)
  o+=P('M-52,7 C-30,12 -8,10 8,4 C14,20 36,18 57,4 C58,16 47,30 18,32 C-14,32 -38,20 -52,7Z',b,0)
  o+=P('M-34,-14 C-14,-27 12,-32 34,-29',w=4,s='#c5d6e8')
  o+=P('M-12,-8 C-16,-2 -16,5 -13,10 M-4,-9 C-8,-3 -8,4 -5,9 M-20,-6 C-24,0 -23,5 -21,9',w=2.6)
  # grin, two rows of teeth
  o+=P('M6,0 C22,5 42,5 57,2 C57,14 44,24 28,24 C14,23 7,12 6,0Z','#6e1f3c',3)
  o+=P('M8,2 L13,10 L18,4 L23,12 L28,5 L33,13 L38,5.500 L43,12 L48,5 L52,9 L56,3 C42,6 22,6 8,2Z M14,16 L18,13 L22,18 L27,15 L31,20 L36,15 L40,19 L44,13 L48,15 C42,22 34,24 28,23 C22,23 17,20 14,16Z','#fff',1.8)
  o+=P('M4,-3 L8,3',w=3.4)
  o+=O(34,-14,8,'#fff',2.8)+O(36.5,-13,3.6,I,0)+O(35,-15,1.3,'#fff',0)+O(54,-14,6.5,'#fff',2.6)+O(55.5,-13,3,I,0)
  o+=P('M24,-25 Q32,-30 40,-25 M50,-24 Q56,-26 60,-22',w=3.4)+O(66,-11,1.6,I,0)
  # fin arm with toothbrush
  a=P('M42,21 L78,53',w=10)+P('M42,21 L78,53',w=5.4,s='#4fd0a0')
  a+=G(35,15.5,1,'<rect x="-13" y="-4" width="25" height="7" rx="3" fill="#4fd0a0" stroke="#17121c" stroke-width="2.600"/><path d="M-11,-4 V-12 H9 V-4Z" fill="#fff" stroke="#17121c" stroke-width="2.400"/><path d="M-6,-5 V-11 M-1,-5 V-11 M4,-5 V-11" stroke="#6fb7e8" stroke-width="2"/>',41)
  a+=P('M-4,27 C6,45 28,56 54,53 C66,50 69,42 63,37 C57,34 53,40 46,41 C34,42 24,38 16,31Z',c,3.4)+P('M56,46 L64,44 M55,42 L60,39',w=2.4)
  o+=f'<g id="mar-brush">{a}</g>'
  for x,y,r in((9,8,4.5),(15,18,5),(24,25,4),(56,5,4.5),(51,14,4)): o+=O(x,y,r,'#fff',2)
  return o

def sub():
  Y='#ffce3a'; o=''
  o+=P('M-44,0 L-58,-16 L-50,-18 L-38,-9Z M-44,2 L-58,18 L-50,20 L-38,11Z','#ff8f4a',3)
  o+=O(-60,-9,4,'#cfd6df',2.8,ry=11)+O(-60,10,4,'#cfd6df',2.8,ry=11)+P('M-60,1 H-46',w=7)+P('M-60,1 H-46',w=2.5,s='#cfd6df')
  # periscope with a curious eye
  o+=P('M12,-26 V-49 H26',w=11)+P('M12,-26 V-49 H26',w=5.5,s='#ff8f4a')+O(27,-49,7.5,'#fff',2.8)+O(29.5,-48,3,I,0)
  o+=P('M-22,-24 L-17,-38 H12 L17,-24Z','#ff8f4a',3)+P('M-15,-33 H10',w=2.6,s='#ffc58a')
  o+=P('M-50,0 C-48,-20 -24,-28 2,-28 C34,-28 52,-14 52,0 C52,16 34,28 2,28 C-24,28 -48,20 -50,0Z',Y,3.6)
  o+=P('M-47,8 C-20,18 24,18 51,6 C48,20 28,28 2,28 C-22,28 -42,21 -47,8Z','#d99a22',0,x='fill-opacity=".7"')+P('M-34,-14 C-26,-20 -14,-22 -6,-22.500',w=4.500,s='#fff0a8')
  for x,y in((-41,5),(-30,14),(45,5),(-8,21),(24,20)): o+=O(x,y,1.8,I,0)
  o+=O(-28,-1,8,'#8fe0f0',3.4)+P('M-32,-3 L-28,-6',w=2.4,s='#fff')
  # big porthole, captain's face
  o+=O(17,-1,20.5,'#ff8f4a',3.2)+O(17,-1,15.5,'#bdeeff',2.8)
  o+=P('M4,6 C4,-6 8,-9 17,-9 C26,-9 30,-6 30,6 C28,12 23,14 17,14 C11,14 6,12 4,6Z','#f3c6a0',2.4)
  o+=P('M5,-5 C3,-14 31,-14 29,-5 C22,-9 12,-9 5,-5Z','#3f66c9',2.2)+O(17,-10,2.2,'#ffd23f',1.6)
  o+=O(12,-1.5,3.6,'#fff',1.8)+O(22,-1.5,3.6,'#fff',1.8)+O(12.8,-1,1.6,I,0)+O(21.2,-1,1.6,I,0)
  o+=O(17,3,3.2,'#f09a80',1.8)+P('M17,6 C13,4 8,6 7,10 C11,10 14,10 17,8 C20,10 23,10 27,10 C26,6 21,4 17,6Z','#f7f5ee',1.8)
  return o

def turtle():
  g,d,s='#7fce74','#4b9d5b','#b98549'; o=''
  o+=P('M58,-18 H74 M60,-6 H82 M56,7 H70',w=4,s='#c9f2fb',x='stroke-opacity=".8"')
  o+=P('M38,4 L52,8 L40,13Z',g,2.8)+P('M22,8 C30,16 36,26 33,30 C22,28 14,20 10,12Z',d,3)
  o+=P('M-30,-2 C-38,-2 -40,-8 -44,-8 L-42,8 C-36,12 -28,10 -22,8Z',g,3)
  # head with racing goggles
  o+=P('M-40,-18 C-32,-18 -28,-10 -31,-1 C-34,8 -46,10 -56,7 C-64,5 -66,-2 -63,-8 C-60,-16 -50,-19 -40,-18Z',g,3.2)
  o+=P('M-34,-15 L-30,-5',w=6)+P('M-44,-14 L-32,-11',w=6.5)+P('M-44,-14 L-32,-11',w=2.6,s='#ff8f4a')
  o+=O(-59,-13,6,'#fff',2.8)+O(-47,-13,7.5,'#fff',3)+O(-49.5,-12.5,3,I,0)+O(-61,-12.5,2.4,I,0)+P('M-61,0 C-56,5 -48,4 -44,-1',w=2.6)+P('M-55,-5 l-1,1',w=2)
  o+=P('M-34,6 C-32,-20 -14,-32 6,-32 C28,-32 42,-14 44,6 C30,13 -20,13 -34,6Z',s,3.4)
  o+=P('M44,6 C30,13 -20,13 -34,6 C-10,8 24,6 30,-22 C39,-15 43,-4 44,6Z','#8a5a30',0,x='fill-opacity=".6"')
  o+=P('M-18,-20 L-11,-28 M24,-27 L32,-17 M-30,-8 L-22,-10 M36,-9 L41,-6',w=2.4,s='#6b4424')+P('M-22,-17 C-16,-24 -8,-27 0,-28',w=3.6,s='#e2b578')
  o+=O(6,-10,15,'#fff3cf',2.8)+T(6,-2.5,'1',21)
  o+=P('M-14,8 C-20,18 -30,28 -40,32 C-28,38 -4,30 2,12 C-4,10 -10,9 -14,8Z',g,3.2)+P('M-20,20 l6,3 M-14,14 l6,3',w=2.2,s=d)
  return o

def ship():
  w1,w2,w3,ink='#46607c','#38506d','#2a3d5a','#16263f'; sl='#7fa6b8'; o=''
  q=lambda d,f='none',w=3,x='':P(d,f,w,ink,x)
  # masts, rigging, sails
  A=o; o=''
  o+=q('M20,-90 L20,-262',w=11)+P('M20,-90 L20,-262',w=5.5,s=w1)
  o+=P('M20,-250 L-72,-119 M20,-250 L130,-142',w=1.8,s=ink)
  o+=q('M-34,-206 H76',w=8)+P('M-34,-206 H76',w=3.5,s=w1)
  o+=q('M-30,-204 C-22,-176 -24,-150 -36,-126 L-22,-120 L-12,-130 L0,-112 L14,-122 L28,-110 L42,-124 L56,-114 L80,-124 C68,-150 68,-178 72,-204Z',sl)
  o+=q('M52,-190 l10,7 l-6,8 l-9,-6Z',w2,2.2)
  # skull wearing a snorkel
  sk='#b4ccd4'
  o+=G(18,-158,1,q('M-14,24 L20,10 M-20,10 L14,24',w=8)+P('M-14,24 L20,10 M-20,10 L14,24',w=3.8,s=sk)+q('M-19,-2 C-21,-26 21,-26 19,-2 C19,6 13,8 11,10 V18 H-11 V10 C-13,8 -19,6 -19,-2Z',sk,3)+P('M-17,-9 H17 V3 C10,6 4,5 0,0 C-4,5 -10,6 -17,3Z','#4fb0c4',2.6,ink)+O(-8,-3,3.6,ink,0)+O(8,-3,3.6,ink,0)+q('M-4,18 V12 M4,18 V12',w=2.2)+q('M10,15 C28,18 28,4 27,-24',w=7)+P('M10,15 C28,18 28,4 27,-24',w=3,s='#f0b04a'))
  # flag
  o+=q('M20,-262 C2,-270 -12,-254 -30,-264 L-24,-252 L-32,-242 C-14,-234 0,-248 20,-242Z','#2f4767',2.6)
  o=A+G(0,45,1,o)
  # hull
  o+=q('M-110,-66 L-92,-58 C-60,-46 40,-44 92,-60 L96,-98 H190 V40 H-60 C-88,14 -98,-28 -110,-66Z',w1,3.6)
  o+=P('M-60,40 C-76,24 -86,4 -93,-16 C-50,-4 60,0 190,-14 V40Z',w3,0,x='fill-opacity=".75"')
  o+=q('M-100,-42 C-50,-28 40,-26 94,-40 H190 M-92,-20 C-50,-6 40,-4 94,-18 H190 M-80,4 C-50,14 60,16 190,4',w=2.2)
  o+=q('M-110,-66 L-92,-58 C-60,-46 40,-44 92,-60',w=9)+P('M-110,-66 L-92,-58 C-60,-46 40,-44 92,-60',w=4,s='#6d8aa3')
  o+=q('M-106,-66 L-150,-98',w=10)+P('M-106,-66 L-150,-98',w=4.500,s=w1)
  o+=q('M90,-104 H190 M90,-98 H190',w=6)+P('M92,-104 H190',w=3,s='#6d8aa3')
  for x in(102,140): o+=q(f'M{x},-90 H{x+24} V-68 H{x}Z M{x+12},-90 V-68 M{x},-79 H{x+24}','#e8c25a',2.6)
  o+=G(89,-42,1,f'<rect x="-38.5" y="-10" width="77" height="20" rx="4" fill="#d9b46a" stroke="{ink}" stroke-width="3"/>'+T(0,5,'INAFUNDÁVEL',10.8,'#3b2a2a'),4)
  # gun ports, one with a sleepy eye pair, hole with ribs
  for x,y in((-58,-28),(-14,-24)): o+=q(f'M{x-10},{y-9} H{x+10} V{y+9} H{x-10}Z','#101c33',2.8)
  o+=q('M104,-69 C103,-84 125,-84 124,-69Z','#8fb0a0',2.4)+O(109.500,-76,3.3,'#eef6f0',1.8,ink)+O(118.500,-76,3.3,'#eef6f0',1.8,ink)+O(108.500,-75.500,1.3,ink,0)+O(117.500,-75.500,1.3,ink,0)
  o+=q('M-14,-24 H8',w=13)+P('M-12,-24 H7',w=7.5,s='#5b6f86')+O(9,-24,5.5,'#101c33',3,ink)
  return o

def coral(kind,c,l):
  if kind=='branch':
    d='M0,0 V-30 M0,-14 C-14,-18 -18,-28 -18,-42 M0,-22 C12,-26 16,-34 16,-50 M0,-28 C-4,-40 -4,-50 -2,-62 M-17,-32 C-26,-34 -30,-40 -30,-48 M15,-38 C24,-40 28,-46 28,-54'
    return P(d,w=15)+P(d,w=9.500,s=c)+P('M-3,-12 V-28 M-20,-36 V-42 M-4,-48 V-60 M14,-42 V-48',w=2.6,s=l)
  if kind=='brain':
    return P('M-30,4 C-36,-26 -14,-34 0,-34 C16,-34 36,-26 30,4Z',c,3.2)+P('M-22,-4 C-26,-16 -14,-16 -14,-8 S-4,-2 -5,-14 S-16,-26 -6,-28 M4,-28 C12,-28 6,-18 4,-12 S10,-2 13,-10 S20,-18 23,-6',w=3,s=l)
  if kind=='tube':
    o=''
    for x,h,r in((-15,34,8),(13,42,9),(-1,58,10)): o+=P(f'M{x-r+2},2 L{x-r},{-h} H{x+r} L{x+r-2},2Z',c,3)+O(x,-h,r,l,3,ry=4)+O(x,-h,r-4,I,0,ry=1.8)
    return o
  if kind=='fan':
    d='M0,0 V-46 M0,-8 C-16,-16 -24,-26 -26,-40 M0,-8 C16,-16 24,-26 26,-40 M0,-18 C-10,-26 -13,-38 -13,-50 M0,-18 C10,-26 13,-38 13,-50'
    return P('M-3,0 C-30,-14 -40,-34 -30,-50 C-20,-66 20,-66 30,-50 C40,-34 30,-14 3,0Z',c,3)+P(d,w=2.8,s=l)
def kelp(x,y,h,c,w=9,ink=None):
  a='';L='';k=int(h/26); 
  for i in range(k):
    yy=y-i*26; m=1 if i%2 else -1
    a+=f' q{m*9},-13 0,-26'; L+=f'M{x},{yy-14} q{m*20},-4 {m*24},-20 q{-m*18},-1 {-m*24},20Z '
  return (P(f'M{x},{y}'+a+L,c,w*.35+(3 if ink else 0),ink or c) if ink else '')+P(f'M{x},{y}'+a,w=w*.5,s=c)+P(L,c,0)
def fish(c,l,m=1):
  return G(0,0,1,P('M12,0 L24,-9 L21,0 L24,9Z',c,2.6)+P('M-16,0 C-10,-13 8,-13 14,0 C8,13 -10,13 -16,0Z',c,2.8)+P('M0,-9 C4,-4 4,4 0,9 M6,-7 C9,-3 9,3 6,7',w=2.6,s=l)+O(-7,-2,3.4,'#fff',1.8)+O(-7.8,-2,1.5,I,0)+P('M-13,4 q3,2 5,0',w=1.8),sx=m)
def jelly(c,l):
  o=''.join(P(f'M{x},4 q-6,10 0,18 t0,{h}',w=3.4,s=c) for x,h in((-14,14),(-5,22),(5,16),(14,20)))
  return o+P('M-22,6 C-24,-28 24,-28 22,6 Q16,12 11,6 Q5,12 0,6 Q-5,12 -11,6 Q-16,12 -22,6Z',c,2.6,'#1c3d6b')+P('M-13,-10 C-10,-15 -6,-17 -2,-17.500',w=3,s=l)+O(-6,-4,2,'#1c3d6b',0)+O(6,-4,2,'#1c3d6b',0)+P('M-3,0 q3,3 6,0',w=2,s='#1c3d6b')
def bub(x,y,r): return O(x,y,r,'#d8f6ff',1.8,'#e6fbff',x2='fill-opacity=".22"')+(P(f'M{n(x-r*.5)},{n(y-r*.1)} A{n(r*.55)},{n(r*.55)} 0 0 1 {n(x)},{n(y-r*.55)}',w=1.8,s='#fff') if r>4 else '')

def chest():
  w,d,go='#a5683a','#7d4a28','#ffd23f'; o=''
  # inside, gold and the hidden football
  o+=P('M66,404 L74,372 H128 L136,404Z','#2a1a24',3)
  o+=P('M68,406 C72,392 82,384 94,386 C102,376 116,380 122,388 C130,390 134,398 134,406Z','#f2b92e',3)
  for x,y in((78,397),(88,390),(121,394),(128,400),(100,398),(84,402),(112,402)): o+=O(x,y,5,go,2,'#a8741a',ry=4)
  o+=G(119,386,1.08,O(0,0,10,'#fff',2.8)+P('M0,-4.500 L4.300,-1.400 L2.600,3.600 H-2.600 L-4.300,-1.400Z',I,0)+P('M0,-4 V-9 M4,-1 L9,-3 M2.500,3.500 L5.500,8 M-2.500,3.500 L-5.500,8 M-4,-1 L-9,-3',w=1.8))
  o+=P('M95,390 l4,-9 l8,3 l-2,9Z','#5fd6c2',2.4)
  body=P('M64,402 H138 L134,444 H68Z',w,3.4)+P('M66,424 H136',w=2.2)+P('M68,444 L66,428 H136 L134,444Z',d,0,x='fill-opacity=".6"')
  for x in(76,122): body+=P(f'M{x},402 V444 H{x+7} V402Z','#e0a83a',2.4)
  body+=P('M62,400 H140',w=8)+P('M63,400 H139',w=3.2,s='#e0a83a')+P('M94,398 H108 V412 C106,418 96,418 94,412Z',go,2.6)+O(101,406,2.2,I,0)+P('M101,406 V411',w=2)
  lid=P('M64,400 C62,376 78,368 101,368 C124,368 140,376 138,400Z',w,3.4)+P('M70,384 C78,374 90,373 101,373',w=3.4,s='#cf935c')
  lid+=''.join(P(x,'#e0a83a',2.4) for x in('M76,400 C74,384 77,374 82,371 L89,369.500 C84,376 82,386 83,400Z','M122,400 C123,386 120,376 115,369.500 L121,371.500 C127,376 130,386 129,400Z'))+P('M64,400 H138',w=6)+P('M65,400 H137',w=2.4,s='#e0a83a')
  return o,f'<g id="mar-lid"><g transform="rotate(-40 66 402)">{lid}</g></g>',body

def scene():
  C.R.seed(31); R=C.R; h=''
  # 1 water, far reef
  far='M-300,330 C-220,300 -120,290 -40,300 C-20,240 40,236 58,276 C76,300 100,300 118,340 C170,372 240,366 300,372 C360,376 400,330 440,322 C480,250 540,260 560,290 C600,300 700,280 900,320 V500 H-300Z'
  b='<defs><linearGradient id="mar-w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1583a8"/><stop offset=".45" stop-color="#1b9cbc"/><stop offset=".8" stop-color="#3bb6c8"/><stop offset="1" stop-color="#58c4c9"/></linearGradient></defs><rect x="-300" width="1200" height="500" fill="url(#mar-w)"/>'
  b+=P(far,'#1f8fb2',0)+P('M-300,380 C-200,350 -60,346 0,350 C60,352 90,392 150,396 C260,404 330,396 420,392 C480,380 560,372 900,380 V500 H-300Z','#1b7fa5',0)
  for x,y,hh in((8,420,190),(32,425,140),(142,420,95),(286,420,120),(424,410,150),(596,380,120)): b+=kelp(x,y,hh,'#1a7a9e',9)
  b+=G(286,146,.92,P('M-50,4 C-48,-26 -10,-32 16,-24 C36,-18 44,-8 54,-10 C52,-20 56,-28 66,-32 C68,-26 70,-22 76,-22 C82,-24 86,-28 92,-26 C90,-14 80,-6 68,-2 C52,24 20,30 -10,28 C-36,28 -50,20 -50,4Z','#1a7ea2',0)+P('M-48,8 C-34,14 -24,12 -14,6 M-14,28 C-12,38 -4,42 4,42 C4,34 2,30 0,26 M-40,18 C-28,24 -14,22 -2,16',w=2.4,s='#3b9dbb')+O(-20,-2,2.6,'#0f5c80',0)+P('M-26,-30 C-26,-40 -34,-40 -36,-36 M-26,-30 C-26,-40 -18,-42 -15,-37',w=3,s='#3b9dbb'))
  h+=S(b)
  # 2 rays
  h+=S('<path d="M150,-20 L70,470 H190 L215,-20Z M270,-20 L250,470 H400 L330,-20Z M400,-20 L470,470 H560 L440,-20Z M60,-20 L-80,400 H0 L100,-20Z" fill="#d6fbff" fill-opacity=".13"/>','mar-rays')
  # 3 ship + small life
  s=G(470,414,1,ship(),-4)
  s+=G(66,234,.78,fish('#f0a24a','#ffd9a0'))+G(28,238,.78,fish('#f0a24a','#ffd9a0'))+G(68,254,.78,fish('#7fd6b0','#d2ffe8',-1))+G(29,258,.78,fish('#f0a24a','#ffd9a0'))
  s+=G(36,310,.9,jelly('#c79be0','#f0dcff'),-8)+G(92,328,.62,jelly('#e39ac0','#ffdcee'),8)
  h+=S(s)
  # 4 bubbles
  h+=S(''.join(bub(R.choice([R.randint(5,130),R.randint(270,440),R.randint(270,590)]),R.randint(210,440),R.choice([2.5,3.5,5,7])) for _ in range(26)),'mar-bub')
  # 5 sub, 6 shark, 7 turtle
  h+=S(G(414,263,.72,sub(),-4),'mar-sub')
  h+=C.layer(G(174,270,.84,shark(),-4),0,1)
  h+=C.layer(G(541,249,.76,turtle(),4),1,1)
  # 8 sea floor
  g=P('M-300,432 C-180,414 -60,424 30,426 C120,428 170,436 260,428 C340,420 420,430 500,424 C560,420 700,414 900,430 V500 H-300Z','#8fae93',3,'#2c5a6b')
  g+=G(276,440,.86,coral('tube','#f0a24a','#ffd59a'))+G(430,436,.72,coral('branch','#e77aa8','#ffb9d3'))
  g+=G(598,440,.8,coral('fan','#d874b8','#ffb4e0'))
  g+=P('M296,452 C292,428 304,408 326,404 C346,398 372,398 388,406 C408,412 414,432 412,452Z','#6f7fa0',3.4)+P('M306,434 C308,420 318,411 332,409 M394,424 l6,8 M376,418 l8,3',w=3,s='#a3b2cc')
  g+=P('M428,452 C426,440 440,434 462,434 C492,432 514,438 516,452Z','#6f7fa0',3.4)+P('M440,443 C448,439 456,438 464,438',w=3,s='#a3b2cc')
  # sign
  g+=P('M27,448 V392',w=9)+P('M27,448 V392',w=4,s='#a5683a')+G(29,388,.94,P('M-27,-17 L26,-20 L28,14 L-25,17Z','#e9c98e',3.2)+T(0,-3,'NÃO',14)+T(0,10,'MOLHAR',11.5),-4)+O(5,374,1.4,I,0)
  back,lid,body=chest(); g+=back+lid+body
  g+=P(f'M-300,446 C-200,434 -80,440 20,441 C120,443 200,448 300,444 C400,440 500,444 600,440 C700,436 800,440 900,446 V500 H-300Z',SAND,3)
  g+=P('M150,456 q14,-7 28,0 t28,0 M400,455 q12,-6 24,0 t24,0 M530,452 q12,-6 24,0 M20,455 q12,-6 24,0',w=3,s='#b79a63')
  st=' L'.join(f'{n(q*math.cos(a))},{n(q*math.sin(a))}' for i in range(10) for q,a in [((13,6.5)[i%2],math.pi*i/5-1.4)])
  g+=G(587,454,.88,P(f'M{st}Z','#ff8f6b',3)+P('M-7,-3 H7',w=2.2)+O(-3.6,-2,3,I,0)+O(3.6,-2,3,I,0)+P('M-2.500,3.500 q3,2.500 5,-.5',w=1.6)+P('M-5,-3 l1.500,-.5',w=1,s='#fff'))
  h+=S(g)
  # 9.. characters
  h+=C.layer(G(345,370,.94,octopus()),0,0)
  h+=C.layer(G(465,420,.82,crab()),1,0)
  h+=C.layer(f'<g id="mar-puff">{G(553,413,.84,puffer())}</g>',0,1)
  return h
