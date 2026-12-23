import math
import crowd as C
TITLE='Selva'
_G=("<svg xmlns='http://www.w3.org/2000/svg' width='240' height='150' fill='none' stroke-linecap='round' stroke-width='4'>"
 "<path stroke='#2b7238' d='M20,40l-5,-13M24,40v-17M28,40l5,-13M130,104l-5,-13M134,104v-17M138,104l5,-13M200,36l-5,-12M204,36v-15M208,36l5,-12M66,138l-5,-12M70,138v-15M74,138l5,-12'/>"
 "<path stroke='#62b552' d='M86,58l-4,-10M90,58v-13M94,58l4,-10M180,86l-4,-10M184,86v-13M188,86l4,-10M8,108l-4,-10M12,108v-13M16,108l4,-10'/></svg>")
_U=_G.replace('#','%23').replace('<','%3C').replace('>','%3E')
PITCH=f'''background:url("data:image/svg+xml,{_U}"),repeating-linear-gradient(90deg,#46984a 0 12.5%,#3d8b44 12.5% 25%);border-top-color:#a8d65c'''
CSS='''#v-selva .selva-fall{animation:selva-fall 2.2s linear infinite}
@keyframes selva-fall{from{transform:translateY(-4%);opacity:0}30%{opacity:1}70%{opacity:1}to{transform:translateY(4%);opacity:0}}
#v-selva .selva-spray{animation:selva-spray 1.5s ease-in-out infinite alternate}
@keyframes selva-spray{from{opacity:1}to{opacity:.35;transform:translateY(1.2%)}}
#v-selva .selva-sway{animation:selva-sway 5s ease-in-out infinite alternate;transform-origin:50% 0;overflow:visible}
@keyframes selva-sway{from{transform:rotate(-.5deg)}to{transform:rotate(.6deg)}}
#v-selva .selva-dim{display:none}
@media(orientation:landscape){#v-selva .selva-dim{display:block}}
@media(prefers-reduced-motion:reduce){#v-selva .selva-fall,#v-selva .selva-spray,#v-selva .selva-sway,#v-selva .tw{animation:none}}'''
I='#17201f'
def P(d,f='none',w=3,s=I,x=''): return f'<path d="{d}" fill="{f}"'+(f' stroke="{s}" stroke-width="{w}"' if w else '')+f'{x}/>'
def E(x,y,rx,ry=None,f='none',w=3,s=I,x2=''):
  return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx if ry is None else ry}" fill="{f}"'+(f' stroke="{s}" stroke-width="{w}"' if w else '')+f'{x2}/>'
def L(d,c,w,o=2.8): return P(d,'none',w+2*o,I)+P(d,'none',w,c)
def T(g,x=0,y=0,s=1,r=0,f=1): return f'<g transform="translate({x} {y}) rotate({r}) scale({s*f:g} {s:g})">{g}</g>'
def S(g,c='',x=''): return f'<svg{f" class={chr(34)}{c}{chr(34)}" if c else ""} {C.V} fill="none" stroke-linecap="round" stroke-linejoin="round"{x}>{g}</svg>'
def blob(r,n,b,ry=1):
  p=[(r*math.cos(2*math.pi*i/n-1.57),r*ry*math.sin(2*math.pi*i/n-1.57)) for i in range(n)]
  d=f'M{p[0][0]:.0f},{p[0][1]:.0f}'
  for i in range(n):
    x,y=p[(i+1)%n]; m=2*math.pi*(i+.5)/n-1.57; d+=f'Q{b*r*math.cos(m):.0f},{b*r*ry*math.sin(m):.0f} {x:.0f},{y:.0f}'
  return d+'Z'

# ---------- plants ----------
def leaf(x,y,l,w,r,f,v,o=I,sw=3):
  "broad jungle leaf with midrib; grows from x,y in direction r (0 = up)"
  veins=''.join(f'M0,{-l*t:.0f}L{sg*w*.3:.0f},{-l*(t+.16):.0f}' for t in(.25,.45,.62) for sg in(-1,1))
  return T(P(f'M0,0C{-w*.75:.0f},{-l*.25:.0f} {-w*.55:.0f},{-l*.75:.0f} 0,{-l}C{w*.55:.0f},{-l*.75:.0f} {w*.75:.0f},{-l*.25:.0f} 0,0Z',f,sw,o)+P(f'M0,-2V{-l*.86:.0f}'+veins,'none',2,v),x,y,1,r)
def monstera(x,y,s,r,f,v,o=I):
  d='M0,0C-20,14 -44,2 -46,-18L-26,-22L-48,-28C-50,-42 -44,-54 -38,-60L-20,-46L-32,-68C-22,-80 -8,-86 0,-92C8,-86 22,-80 32,-68L20,-46L38,-60C44,-54 50,-42 48,-28L26,-22L46,-18C44,2 20,14 0,0Z'
  return T(P(d,f,3/s,o)+P('M0,0V-78M0,-16L-22,-12M0,-16L22,-12M0,-34L-26,-36M0,-34L26,-36M0,-54L-14,-62M0,-54L14,-62','none',2.4,v),x,y,s,r)
def fern(x,y,l,r,f,o=I):
  d=f'M0,0Q3,{-l*.6:.0f} 0,{-l}'+''.join(f'M0,{-l*t/7:.0f}q{sg*(12-t):.0f},{-7} {sg*(21-t*2.3):.0f},{-4}' for t in range(1,7) for sg in(-1,1))
  return T(P(d,'none',8,o)+P(d,'none',4,f),x,y,1,r)
def flower(x,y,s,c): return T(''.join(P('M0,0C-9,-6 -8,-18 0,-19C8,-18 9,-6 0,0Z',c,2.6,I,f' transform="rotate({a})"') for a in range(0,360,72))+E(0,0,5,None,'#ffe08a',2.4),x,y,s)

# ---------- animals ----------
def lion():
  a=P('M-40,90C-46,40 -28,26 0,26C28,26 46,40 40,90Z','#e0a448')+P('M-14,34Q0,60 14,34L10,92H-10Z','#f4d08a',0)
  a+=P(blob(47,15,1.32),'#a5602c')+P(blob(37,13,1.25),'#bf7636',0)
  a+=''.join(P(f'M{37*math.cos(t):.0f},{37*math.sin(t):.0f}L{46*math.cos(t):.0f},{46*math.sin(t):.0f}','none',2.4,'#7c4320') for t in[.1,.55,1.05,2.1,2.6,3.05])
  # curlers, wound with a lock of mane
  for i,(t,c) in enumerate([(-172,'#f59ac0'),(-132,'#7fd3d9'),(-90,'#f59ac0'),(-48,'#7fd3d9'),(-8,'#f59ac0')]):
    q=math.radians(t); a+=T(f'<rect x="-16" y="-9" width="32" height="18" rx="7" fill="{c}" stroke="{I}" stroke-width="2.8"/>'+P('M-9,-5V5M9,-5V5','none',2,'#fff',' stroke-opacity=".75"')+P('M-5,-11C-7,-3 -7,3 -5,11H5C7,3 7,-3 5,-11Z','#c98240',2.4)+P('M0,-7V7','none',1.8,'#7c4320'),round(45*math.cos(q)),round(45*math.sin(q)),1,t+90)
  a+=''.join(T(E(0,0,9,None,'#e8b050')+E(0,1,4.5,None,'#b8743a',0),x,-24) for x in(-25,25))
  a+=P('M-30,-6C-30,-34 30,-34 30,-6C30,14 20,31 0,31C-20,31 -30,14 -30,-6Z','#efb652')+P('M-28,-6C-28,-18 -20,-24 -10,-25C-22,-18 -24,6 -12,25C-22,20 -28,8 -28,-6Z','#fff',0,x=' fill-opacity=".18"')
  # smug, half closed eyes
  for sx in(-1,1): a+=T(E(0,0,7.5,7,'#fff',2.6)+E(0,1.5,3.2,3.6,I,0)+P('M-8,0C-8,-10 8,-10 8,0C3,-3 -3,-3 -8,0Z','#d99a3c',2.6)+P('M8,-1l5,-3M7,-4l4,-5','none',2.2),sx*13,-6,1,0,sx)
  a+=P('M-19,-19Q-13,-24 -7,-20M7,-20Q13,-24 19,-19','none',3,'#8a4e22')
  a+=E(-8,14,10.5,9,'#fbe3b4',2.4)+E(8,14,10.5,9,'#fbe3b4',2.4)+P('M-6,19Q0,28 6,19Z','#a33b4a',2.2)+P('M-7,5H7C7,11 2,13 0,13C-2,13 -7,11 -7,5Z','#5b2f2a',2.4)
  a+=P('M-12,14h.1M-8,17h.1M12,14h.1M8,17h.1','none',2.4,'#8a5a30')
  return a
def mirror():  # paw holding a hand mirror
  return L('M30,70C52,66 56,52 50,42','#e0a448',13)+P('M50,40V22','none',9)+P('M50,40V22','none',4,'#f59ac0')+E(50,8,15,17,'#f59ac0')+E(50,8,10,12,'#c9eef2',2.2)+P('M45,11L53,0M49,14L56,5','none',2.4,'#fff')+E(50,40,8.5,7.5,'#e0a448')+P('M46,38v4M50,38v5','none',2)
def giraffe():
  import random; n=P('M-13,18C-12,80 -16,130 -24,200H34C22,130 14,80 13,18Z','#edc465')
  for d in['M-10,34l9,-3 4,9 -7,8 -7,-3Z','M4,48l7,-3 2,13 -7,4 -5,-6Z','M-12,62l10,-2 3,11 -8,6 -6,-4Z','M3,76l11,-3 2,14 -9,5 -6,-7Z','M-14,92l11,-3 5,12 -9,8 -8,-4Z','M5,108l12,-4 3,16 -11,4 -6,-8Z','M-17,124l13,-4 5,14 -11,9 -9,-5Z','M4,142l15,-3 4,17 -13,4 -7,-9Z','M-20,160l14,-4 6,15 -12,10 -10,-6Z']: n+=P(d,'#b26c35',0)
  n+=P('M12,18C14,80 22,130 34,200','none',7,'#8a5230')+P('M13,18C14,80 22,130 34,200','none',2.6)
  h=''.join(P(f'M{x*.8:.0f},-22L{x},-40','none',9)+P(f'M{x*.8:.0f},-22L{x},-40','none',4.4,'#edc465')+E(x,-43,5.5,None,'#7d4a2a') for x in(-10,10))
  h+=''.join(T(P('M0,0C8,-14 26,-14 34,-7C28,5 12,9 0,8Z','#edc465')+P('M8,0C14,-7 22,-8 27,-6C22,1 14,3 8,3Z','#d98f7a',0),sx*17,-14,1,0,sx) for sx in(-1,1))
  h+=P('M-20,-14C-20,-32 20,-32 20,-14C20,-2 17,8 19,18C21,34 -21,34 -19,18C-17,8 -20,-2 -20,-14Z','#edc465')+P('M-19,17C-20,7 20,7 19,17C21,34 -21,34 -19,17Z','#f8e3b0',2.6)
  h+=P('M-6,-26l7,-2 4,6 -6,5 -6,-3Z','#b26c35',0)+E(-8,15,2.2,3,I,0)+E(8,15,2.2,3,I,0)+P('M-9,23Q2,29 11,21','none',2.6)
  # leaf sticking out of the mouth
  h+=P('M10,22Q18,22 22,16','none',2.6,'#3b7a35')+P('M21,17C22,6 32,4 38,6C36,14 30,20 21,17Z','#79bf4d',2.4)
  # sunglasses
  h+=P('M-27,-13Q0,-18 27,-13','none',5)+''.join(T(P('M1,-7H22C25,-7 25,2 20,6C14,10 5,8 2,2Z','#22304a',3.6,'#ff8d3a')+P('M7,-3L13,-3L8,3Z','#9fd8ff',0),0,-8,1,0,sx) for sx in(-1,1))+P('M-3,-13H3','none',4,'#ff8d3a')
  return T(n,0,0)+T(h,0,0,1.08,-4)
def sloth():
  f='#a08a72'; o=P('M-13,-10C-26,10 -24,46 -6,54C12,58 26,40 22,14C20,-2 8,-14 -13,-10Z',f)
  o+=P('M-12,12q3,7 0,13M-4,26q3,7 0,12M8,30q2,6 -2,11M12,12q3,6 1,11','none',2.2,'#7f6a56')
  o+=L('M15,10C34,4 34,-36 12,-47',f,10)+L('M-12,40C-22,46 -20,58 -4,56',f,11)
  o+=P('M9,-52l-10,-2M8,-47l-11,0M9,-42l-10,3','none',5.4)+P('M9,-52l-10,-2M8,-47l-11,0M9,-42l-10,3','none',2.4,'#f3ead6')
  o+=P('M-6,51l-9,-3M-5,56l-10,0M-3,61l-9,3','none',5.4)+P('M-6,51l-9,-3M-5,56l-10,0M-3,61l-9,3','none',2.4,'#f3ead6')
  h=P('M-20,0C-22,-22 20,-24 21,-1C22,18 10,22 0,22C-10,22 -19,16 -20,0Z',f)+P('M-15,3C-17,-13 -4,-13 0,-8C4,-13 17,-13 15,3C14,14 8,17 0,17C-8,17 -14,14 -15,3Z','#ecdcc0',2.2)
  h+=''.join(T(P('M1,1C4,-7 14,-3 17,7C10,9 3,8 1,1Z','#6d5443',0)+P('M4,1Q8,5 12,3','none',2.4),1,-1,1,0,sx) for sx in(-1,1))
  h+=E(0,6,4,3,I,0)+P('M-6,10Q0,15 6,10','none',2.4)+P('M6,12C10,17 10,21 7,21C4,21 4,17 6,12Z','#a9def0',1.8)
  # night cap
  h+=P('M-20,-7C-20,-26 2,-34 18,-26C30,-20 34,-8 32,4C26,-4 22,-6 19,-7Z','#5a6fc0')+P('M-10,-11L-3,-26M6,-10L14,-26','none',4,'#c9d4ff')+P('M-21,-8Q0,-15 20,-7','none',10)+P('M-21,-8Q0,-15 20,-7','none',5,'#f1ecdc')+E(32,7,6,None,'#f1ecdc',2.6)
  return o+T(h,-1,-6,1,-14)
def elephant():
  g='#8fa3b5'; d='#6f8397'
  o=P('M-56,100C-58,40 -34,20 0,20C34,20 58,40 56,100Z',g)
  o+=''.join(T(P('M18,-30C40,-54 78,-44 80,-8C82,22 60,44 36,34C24,28 16,10 18,-30Z',g)+P('M31,-24C46,-38 68,-30 69,-6C70,14 56,28 42,22C34,16 28,0 31,-24Z','#d6a5ac',0),0,0,1,0,sx) for sx in(-1,1))
  o+=P('M-31,-8C-34,-46 34,-46 31,-8C32,18 20,34 0,36C-20,34 -32,18 -31,-8Z',g)+P('M31,-8C32,18 20,34 0,36C16,24 24,6 20,-30C28,-26 31,-18 31,-8Z',d,0,x=' fill-opacity=".45"')
  o+=P('M-5,-38q-3,-7 -8,-8M0,-38v-10M5,-38q3,-7 8,-8','none',2.6)
  o+=P('M15,18C18,30 28,33 35,28C29,26 27,20 26,13Z','#fff3d6',2.6)
  o+=P('M4,24Q16,30 20,17Q12,22 4,20Z','#7c3346',2.4)
  # trunk lifted: tapered tube
  t='M-13,-6C-16,18 -26,26 -40,26C-53,26 -60,14 -58,-4C-57,-20 -61,-38 -66,-50L-84,-44C-79,-28 -80,-10 -80,2C-80,34 -62,50 -36,48C-6,46 10,26 13,-4C10,-14 -10,-14 -13,-6Z'
  o+=P(t,g)+P('M13,-4C10,26 -6,46 -36,48C-52,49 -66,42 -74,30C-60,40 -46,40 -34,38C-14,36 0,20 2,-8C8,-10 12,-8 13,-4Z',d,0,x=' fill-opacity=".45"')+P(t)
  o+=P('M-11,8q9,6 20,4M-18,20q6,8 17,11M-32,26q-1,10 2,18M-46,25q-7,6 -9,15M-56,14q-10,1 -18,7M-58,-2q-9,-2 -19,1M-60,-18q-9,-1 -18,3M-62,-32q-9,0 -17,4','none',2.2,'#5c6f83')+T(E(0,0,10,5,'#c98f98',2.8),-75,-47,1,-20)
  # happy squeezed eyes
  o+=P('M-24,-12Q-18,-21 -12,-13M12,-13Q18,-21 24,-12','none',3.4)+P('M-26,-13l-4,-3M-25,-9l-5,1M26,-13l4,-3M25,-9l5,1','none',2.2)
  o+=E(-23,1,5,3.500,'#e89aa6',0,x2=' fill-opacity=".8"')+E(23,1,5,3.500,'#e89aa6',0,x2=' fill-opacity=".8"')
  # rubber duck
  u=P('M-15,2C-18,-8 -8,-10 -2,-8C-6,-22 14,-24 14,-11C14,-6 12,-4 14,0C16,12 -12,14 -15,2Z','#ffd23f',2.6)+P('M13,-15L22,-12L13,-8Z','#ff8d3a',2.4)+E(7,-14,1.8,None,I,0)+P('M-9,0Q-2,7 5,0','none',2.2)
  return o+T(u,6,-49,1,6)
def frog():
  g='#8ccc4a'
  o=P('M21,30L21,-20','none',7)+P('M21,30L21,-20','none',3,'#3b7a35')
  o+=T(P('M-34,8C-40,-14 -14,-30 4,-26C28,-24 40,-6 36,10C26,2 20,4 14,10C6,2 -4,2 -10,10C-18,2 -26,2 -34,8Z','#4f9f45')+P('M3,-25C-10,-18 -12,-4 -10,8M3,-25C10,-14 14,-2 14,8M3,-25C22,-18 28,-8 30,2M3,-25C-14,-24 -26,-10 -28,2','none',2,'#2f6f35'),19,-24,.84,4)
  o+=P('M-20,24C-34,24 -36,8 -24,6M20,24C34,24 36,8 24,6',g)+E(0,16,23,17,g)+E(0,21,14,11,'#e4efab',0)
  o+=E(-13,-9,9,None,g)+E(13,-9,9,None,g)+P('M-25,2C-24,-10 24,-10 25,2C25,14 -25,14 -25,2Z',g)+P('M-18,-5C-10,-9 10,-9 18,-5L14,2H-14Z',g,0)
  o+=''.join(E(x,-10,6,None,'#fff',2.2)+E(x+1,-12,2.8,None,I,0) for x in(-13,13))+P('M-17,4Q0,14 17,4','none',2.6)+E(-19,2,3,2.200,'#f2a0a0',0)+E(19,2,3,2.200,'#f2a0a0',0)
  o+=L('M14,17L20,14',g,6,2.4)+P('M19,11l5,6M22,9l3,6','none',2.2)+L('M-12,20L-14,31',g,6,2.4)+P('M-20,33H-8','none',6)+P('M-20,33H-8','none',2.6,g)
  return o
def monkey():
  b='#8a5a3a'; t='#efc79a'   # drawn upright, the caller turns it upside down
  o=L('M2,22C10,48 -8,70 0,104C4,118 20,116 18,104C16,96 6,98 8,106',b,6)
  o+=L('M-9,20C-26,26 -26,42 -12,44',b,9)+L('M9,20C26,26 26,42 12,44',b,9)+E(-9,45,7,5,t,2.6)+E(9,45,7,5,t,2.6)
  o+=P('M-16,-26C-22,0 -20,28 0,30C20,28 22,0 16,-26Z',b)+P('M-9,-20C-13,0 -11,20 0,21C11,20 13,0 9,-20Z',t,0)
  o+=L('M-14,-22C-36,-32 -40,-60 -32,-86',b,8)+L('M14,-22C36,-32 40,-60 32,-86',b,8)
  o+=''.join(E(x,-48,8.500,None,b)+E(x,-48,4,None,t,0) for x in(-23,23))
  o+=P('M-22,-50C-22,-76 22,-76 22,-50C22,-32 12,-26 0,-26C-12,-26 -22,-32 -22,-50Z',b)+P('M0,-60C-6,-68 -18,-62 -17,-51C-16,-46 -20,-42 -17,-36C-12,-26 12,-26 17,-36C20,-42 16,-46 17,-51C18,-62 6,-68 0,-60Z',t,2.2)
  o+=P('M-4,-68q0,-9 7,-12M1,-68q3,-7 9,-7','none',3)
  o+=''.join(E(x,-52,4.6,5.6,'#fff',2)+E(x,-51,2.4,3,I,0) for x in(-7,7))+P('M-2,-44h.1M2,-44h.1','none',2.6)+P('M-11,-40H11C10,-28 -10,-28 -11,-40Z','#8c2f3c',2.4)+P('M-8,-38.500H8','none',3,'#fff')
  o+=f'<rect x="-39" y="-103" width="78" height="22" rx="4" fill="#d9a765" stroke="{I}" stroke-width="3"/>'+P('M-34,-86H-20M12,-98H30','none',1.8,'#a87840')+f'<text y="-86.200" text-anchor="middle" fill="{I}" style="font:15.5px \'Lilita One\',\'Arial Black\',sans-serif">FORÇA!</text>'
  o+=E(-39,-91,5,6.5,t,2.6)+E(39,-91,5,6.5,t,2.6)
  return o
def toucan():  # faces left
  o=P('M12,20L24,46L10,44L2,24Z','#262b3d')+P('M-13,-14C-18,8 -12,30 4,32C22,30 22,2 12,-16Z','#262b3d')+P('M4,-4C18,2 20,18 12,30C2,24 0,8 4,-4Z','#3d4560',2.4)
  o+=P('M-15,-24C-15,-44 15,-44 15,-22C15,-8 6,2 -4,4C-14,2 -15,-12 -15,-24Z','#262b3d')+P('M-14,-22C-12,-32 4,-32 6,-20C8,-8 -2,2 -6,3C-13,0 -15,-12 -14,-22Z','#fff1cf',0)+P('M-14,-6Q-4,2 4,-6L-4,4Q-10,4 -14,-6Z','#ffc23a',0)
  o+=P('M-10,-34C-26,-44 -50,-38 -54,-16C-54,-10 -50,-8 -47,-12C-38,-18 -24,-15 -12,-15C-8,-20 -7,-28 -10,-34Z','#ff9a3a')+P('M-41,-33C-50,-28 -54,-20 -54,-14C-53,-9 -49,-9 -47,-12C-45,-14 -43,-15 -41,-15.500C-44,-21 -44,-27 -41,-33Z',I,0)+P('M-46,-14C-38,-22 -24,-23 -11,-22','none',2.4)+P('M-34,-35C-26,-38 -18,-36 -14,-33','none',3.4,'#ffd58a')
  o+=E(-1,-25,5.500,None,'#58c4dc',2)+E(-1.500,-25,2.500,None,I,0)+P('M-8,-34L4,-33','none',3)
  # whistle: today's referee
  o+=P('M-12,0Q-6,16 6,2','none',2.4,'#f3e9d0')+T(P('M-6,-4H7V1H4C4,8 -6,8 -6,1Z','#ffd23f',2.2)+E(-1,2,1.8,None,I,0),-5,12)
  return o+P('M-4,31v6M4,31v6M-8,38h8M1,38h8','none',4,'#e08a3a')
def snake():  # knotted by accident
  g='#c8c653'; o=L('M-6,-190C10,-130 -22,-80 2,-40C16,-18 34,-8 34,8C34,26 6,28 0,10',g,11)+L('M0,10C-6,-10 22,-24 26,-34C32,-52 0,-54 -8,-34C-16,-12 14,6 8,34C6,42 2,46 0,48',g,11)
  o+=P('M-4,-170l6,-3M-3,-144l6,-1M-8,-118l7,2M-12,-90l6,3M-6,-60l7,-2M30,2l7,4M22,20l3,7M4,-40l0,-6','none',5,'#7d8a34')
  o+=P('M-14,56C-14,42 14,42 14,56C15,68 8,74 0,74C-8,74 -15,68 -14,56Z',g)+''.join(E(x,55,5,None,'#fff',2.2)+E(x*.5,57,2.2,None,I,0) for x in(-6,6))+P('M-12,47l7,3M12,47l-7,3','none',2.6)+P('M-5,68q2.500,-4 5,0t5,0','none',2.4)
  return o+P('M20,50q5,8 0,9q-5,-1 0,-9Z','#a9def0',1.8)

def scene():
  R=C.R; R.seed(77); old=C.NAVY; C.NAVY=(0x6f,0xb8,0x9a); m=C.mix; h=''
  # 1 misty distance: warm glow, far trees, cliff
  def crowns(y,n,r,f,o,seed):
    R.seed(seed); return ''.join(f'<g transform="translate({-30+i*660/n+R.uniform(-9,9):.0f} {y+R.uniform(-14,14):.0f})">'+P(blob(r*R.uniform(.85,1.15),9,1.3,.8),f,2.6,o)+'</g>' for i in range(n+1))
  sky=f'<defs><linearGradient id="selva-s" x2="0" y2="1"><stop offset="0" stop-color="#2d7d72"/><stop offset=".45" stop-color="#86c79a"/><stop offset=".8" stop-color="#d9e89a"/></linearGradient><radialGradient id="selva-g"><stop offset="0" stop-color="#f6f3b0" stop-opacity=".9"/><stop offset="1" stop-color="#f6f3b0" stop-opacity="0"/></radialGradient><radialGradient id="selva-e"><stop offset=".45" stop-color="#0d3a38" stop-opacity=".68"/><stop offset="1" stop-color="#0d3a38" stop-opacity="0"/></radialGradient><linearGradient id="selva-d" x2="0" y2="1"><stop offset="0" stop-color="#0d3a38" stop-opacity=".8"/><stop offset=".55" stop-color="#0d3a38" stop-opacity=".6"/><stop offset="1" stop-color="#0d3a38" stop-opacity="0"/></linearGradient></defs><rect x="-300" width="1200" height="500" fill="url(#selva-s)"/><ellipse cx="300" cy="150" rx="260" ry="190" fill="url(#selva-g)"/>'
  sky+=P('M150,330C150,190 170,150 200,138C214,120 236,128 250,126L262,340ZM345,340L348,128C372,118 392,130 402,146C430,160 440,220 446,330Z','#7fb59a',3,'#4d8f80')+P('M200,170l14,8M186,214l18,6M214,250l14,-6M372,164l16,-6M396,210l16,8M368,256l16,4','none',3,'#5f9c88')
  h+=S(sky+P('M250,120H348C344,190 352,260 350,378H246C250,280 254,190 250,120Z','#c4ecec',3,'#4d8f80')+P('M262,130V330M284,126V240M306,130V330M331,126V250M340,270V330M274,262V330','none',6,'#9fd8df')+P('M273,130V300M295,150V330M320,130V290','none',4,'#fff')+P('M230,250l22,-8 8,14 -6,40H214ZM340,230l22,6 12,60H338Z','#6fa68e',3,'#4d8f80')+P('M60,-20L-60,400H60L170,-20ZM440,-20L380,400H470L500,-20Z','#fbf7c0',0,x=' fill-opacity=".16"'))
  # 2 falling water
  R.seed(3); w=''.join(P(f'M{258+i*7.5:.0f},{R.randint(150,165)}V{R.randint(180,210)}M{258+i*7.5:.0f},{R.randint(225,245)}V{R.randint(265,300)}','none',R.choice([2.5,4,5]),R.choice(['#fff','#8fd0dc','#a8dde4'])) for i in range(12))
  h+=S(w,'selva-fall')
  # 3 river lip, mist, middle forest, palms with coconuts
  mid=''.join(f'<g transform="translate({x} {y})">'+P(blob(r,10,1.28,.7),f,2.6,'#357a68')+'</g>' for x,y,r,f in[(196,108,44,'#5fa884'),(404,104,46,'#5fa884'),(245,98,30,'#6db58b'),(350,96,32,'#6db58b'),(300,90,32,'#78bd8f')])
  mid+=''.join(E(x,y,r,r*.6,'#e6f7ee',0,x2=' fill-opacity=".8"') for x,y,r in[(250,330,34),(290,322,38),(335,328,36),(365,338,28),(225,342,28)])
  mid+=crowns(302,9,44,'#4b9a78','#2f7462',5)
  def palm(x,y,s,f=1,nuts=0):
    g=P('M-7,190C-14,110 -10,60 -4,0H6C2,60 0,110 11,190Z','#8a6a48',3/s)+P('M-8,40h11M-10,70h11M-11,100h11M-10,130h12M-9,160h14','none',2.6,'#5e4632')
    fr=''.join(T(P('M0,0C20,-30 58,-34 84,-4L70,-8L68,6L54,-6L50,8L38,-7L32,7L22,-6L14,6Z',c,2.8/s)+P('M4,-3C24,-22 50,-22 72,-10','none',2.2,'#2c6b50'),0,0,z,r,q) for r,q,z,c in[(-62,1,.9,'#418f62'),(62,-1,.9,'#418f62'),(-28,1,1.05,'#4f9f68'),(28,-1,1.05,'#4f9f68'),(14,1,1,'#5fae6e'),(-14,-1,1,'#5fae6e')])
    if nuts: fr+=E(-13,12,10.5,None,'#8a5a3a')+P('M-17,8h.1M-11,8h.1M-14,13h.1','none',3)+E(15,13,10.5,None,'#8a5a3a')+P('M11,9h.1M17,9h.1M14,14h.1','none',3)+T(E(0,0,11,None,'#f4f1e6')+P('M0,-5L5,-1.500L3,4.500H-3L-5,-1.500Z',I,0)+P('M0,-5V-10M5,-1.500L10,-3M3,4.500L6,9M-3,4.500L-6,9M-5,-1.500L-10,-3','none',2),1,18,1,12)
    return T(g+fr,x,y,s,0,f)
  mid+=palm(120,232,.8)+palm(478,248,1,1,1)+palm(585,222,.9,-1)
  R.seed(9)
  mid+=crowns(352,8,50,'#39876a','#24604f',8)
  mid+=P('M-300,392Q-280,376 -260,392'+'t40,0'*30+'V500H-300Z','#5cab68',2.6,'#347a52')+P('M-300,416Q-280,404 -260,416'+'t40,0'*30+'V500H-300Z','#4a9a5c',0)
  mid+=P('M240,334C238,316 252,306 266,306C280,306 292,318 287,334C278,340 250,341 240,334Z','#17463f',0)
  h+=S(mid)
  # 4 giraffe with the sloth asleep on its neck
  h+=C.layer(T(giraffe(),401,281)+T(sloth(),403,367,.95),0,0)
  # 5 elephant, hanging monkey
  h+=C.layer(T(elephant(),549,408,.96),1,0)
  # 6 spray
  R.seed(12); dr=''
  for i in range(13):
    t=i/12; x=472-34*t+R.uniform(-5,5); y=352-62*t*(1-t)*1.6+34*t*t+R.uniform(-6,6)
    dr+=T(P('M0,-6C5,1 4,5 0,5C-4,5 -5,1 0,-6Z','#b9e9f5',2,'#2c6f86'),round(x),round(y),round(R.uniform(.8,1.4),2),R.randint(-20,50))
  h+=S(P('M473,354C466,322 444,330 442,376M473,354C462,336 452,344 453,374','none',6,'#b9e9f5',' stroke-opacity=".7"')+dr+P('M432,384l-6,-6M446,380v-8M462,384l6,-6','none',3,'#e6fbff'),'selva-spray')
  # 7 lion, monkey
  h+=C.layer(T(lion()+mirror(),318,366)+T(monkey(),44,340,.97,180),0,1)
  # 8 frog, toucan on stump
  st=P('M-20,40C-14,20 -18,8 -18,0H18C18,8 14,20 22,40Z','#7d5a3e')+E(0,0,18,6,'#d9b07a')+E(0,0,9,2.800,'none',2,'#8a6238')
  h+=C.layer(T(frog(),433,424,.9)+T(st+T(toucan(),1,-35,.94),119,440),1,1)
  # 9 front plants
  R.seed(21); fr=P('M-300,452C-200,444 -100,456 0,450C60,444 120,456 180,450C260,444 330,456 400,449C470,444 540,456 600,449C700,444 800,454 900,450V500H-300Z','#2f7d47')
  cs=[('#2f7f52','#1d5a3a'),('#3f9455','#24653c'),('#2a7058','#1a4f3e'),('#58a852','#347a3a')]
  for x in list(range(-300,-10,44))+list(range(610,900,44)):
    f,v=R.choice(cs); fr+=leaf(x,470,R.randint(60,130),34,R.randint(-30,30),f,v)
  for x,y,l,w,r in[(-14,470,80,32,4),(22,478,30,24,-26),(66,478,32,24,24),(90,476,38,22,-16),(148,472,56,28,-8),(172,474,50,26,24),(270,472,62,30,-16),(296,474,46,26,20),(366,474,48,26,-22),(390,474,50,24,16),(470,474,44,24,-14),(492,474,48,26,20),(576,474,52,28,-24),(616,472,84,34,-8)]:
    f,v=cs[(x+l)%4]; fr+=leaf(x,y,l,w,r,f,v)
  fr+=fern(146,478,52,10,'#7cc25c')+fern(462,478,36,-8,'#7cc25c')+fern(552,480,40,10,'#7cc25c')+fern(262,478,54,-12,'#7cc25c')+flower(12,452,.8,'#f2a6c8')+flower(512,456,.75,'#f2a6c8')+flower(286,452,.75,'#ffb45c')+flower(588,440,.8,'#ffb45c')
  h+=S(fr)
  # 10 near canopy: frames the top corners, vines, branch for the monkey, knotted snake
  top=P('M-300,0H900V60C820,80 700,50 610,66C560,40 520,58 480,34C430,48 390,22 340,30C290,20 250,40 210,28C160,54 110,40 70,66C20,60 -100,90 -300,60Z','#174f48')
  top+=P('M170,20C180,110 230,120 240,30M392,20C400,90 470,110 480,30','none',7,'#123f3a')+P('M170,20C180,110 230,120 240,30M392,20C400,90 470,110 480,30','none',3,'#3f8a5a')
  top+=L('M-300,214C-120,220 -20,236 40,236C80,236 110,226 142,204','#6d5140',12)+P('M-60,226C-10,238 60,238 112,220','none',2.4,'#94735a')+leaf(142,206,26,16,50,'#4a9a58','#2c6b3c')+leaf(104,226,24,15,150,'#4a9a58','#2c6b3c')
  for x,y,l,w,r in[(-6,-6,150,62,150),(50,-14,130,56,170),(110,-16,96,46,176),(160,-10,70,38,196),(606,-6,150,62,212),(552,-14,132,56,192),(494,-16,100,46,184),(444,-10,74,38,166),(-10,90,110,50,120),(612,90,112,50,240)]: top+=leaf(x,y,l,w,r,['#1f6353','#26705a','#1b594f'][l%3],'#164a43','#0e302e')
  for x in list(range(-300,-20,60))+list(range(630,900,60)): top+=leaf(x,-6,150,60,180+R.randint(-14,14),'#1f6353','#164a43','#0e302e')
  h+=S(top+T(snake(),292,146,.92),'selva-sway')
  # 11 blinking eyes, fireflies, snoring
  ey=lambda x,y,s,d:f'<g class="tw" style="animation-delay:-{d}s">'+T(''.join(T(P('M2,3C5,-5 11,-8 17,-7C16,2 11,7 2,3Z','#ffe680',0)+E(9.500,-1,1.9,3.8,I,0),0,0,1,0,q) for q in(-1,1)),x,y,s)+'</g>'
  z=f'<g class="tw" fill="#fff" stroke="{I}" stroke-width="4" paint-order="stroke" style="font:20px \'Lilita One\',\'Arial Black\',sans-serif"><text x="374" y="350" font-size="15">z</text><text x="362" y="336">z</text><text x="350" y="318" font-size="25">Z</text></g>'
  h+=S(ey(200,44,.8,.3)+ey(263,322,.95,1.1)+z)
  # 12 landscape only: calm the area behind counter and labels
  h+=S('<rect x="-300" y="190" width="1200" height="180" fill="url(#selva-d)" fill-opacity=".45"/><ellipse cx="62" cy="292" rx="150" ry="88" fill="url(#selva-e)"/><ellipse cx="535" cy="306" rx="150" ry="84" fill="url(#selva-e)"/>','selva-dim')
  C.NAVY=old
  return h
