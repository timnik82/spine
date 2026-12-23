import math
import crowd as C
TITLE='Laboratório dos robôs'
I='#17121c'; V=C.V
FONT="font-family=\"'Lilita One','Arial Black',sans-serif\""
def floor():
  # checker tiles in perspective, baked into one path of a small data-URI SVG
  ys=[0,5,11.5,20,31,45,63,86,116]; d=''
  X=lambda c,y:50+(c-6)*(9+y*.26)
  for r in range(len(ys)-1):
    for c in range(-4,16):
      if (r+c)%2:
        a,b=ys[r],ys[r+1]; p=[X(c,a),X(c+1,a),X(c+1,b),X(c,b)]
        if max(p)<0 or min(p)>100: continue
        d+=f'M{p[0]:.1f},{a}L{p[1]:.1f},{a} {p[2]:.1f},{b} {p[3]:.1f},{b}Z'
  return "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' preserveAspectRatio='none'%3E%3Cpath fill='%23544a63' d='M0,0H100V100H0Z'/%3E%3Cpath fill='%235d526c' d='"+d+"'/%3E%3C/svg%3E\")"
PITCH=f'background:#544a63 {floor()} 0 0/100% 100% no-repeat;border-top-color:#b9a27a'
K='#v-laboratorio'
CSS=f'''{K}::after{{content:"";position:absolute;inset:0;background:linear-gradient(#0f2430aa,#0f243000 45%)}}
@media(orientation:landscape){{{K}::after{{background:radial-gradient(ellipse 32% 40% at 90% 26%,#0f2430d8 50%,#0f243000),linear-gradient(#0f2430a6,#0f243055 34%,#0f243000 55%)}}}}
{K} .lr{{transform-box:fill-box;transform-origin:50% 50%;animation:laboratorio-r 5s linear infinite}}@keyframes laboratorio-r{{to{{transform:rotate(360deg)}}}}
{K} .lh{{transform-box:fill-box;transform-origin:50% 100%;animation:laboratorio-h 1.1s ease-in-out infinite alternate}}@keyframes laboratorio-h{{from{{transform:rotate(-9deg)}}to{{transform:rotate(9deg)}}}}
{K} .lw{{transform-box:fill-box;transform-origin:80% 100%;animation:laboratorio-w .7s ease-in-out infinite alternate}}@keyframes laboratorio-w{{from{{transform:rotate(-9deg)}}to{{transform:rotate(10deg)}}}}
{K} .lt{{animation:laboratorio-t 5s infinite}}@keyframes laboratorio-t{{0%,55%{{transform:translateY(18px);animation-timing-function:cubic-bezier(.1,.7,.4,1)}}72%{{transform:translateY(-22px);animation-timing-function:cubic-bezier(.6,0,.9,.4)}}88%,100%{{transform:translateY(18px)}}}}
{K} .lv{{animation:laboratorio-v 17s ease-in-out infinite alternate}}@keyframes laboratorio-v{{0%,20%{{transform:none}}80%,100%{{transform:translateX(-8.5%)}}}}
@media(prefers-reduced-motion:reduce){{{K} .lr,{K} .lh,{K} .lw,{K} .lt,{K} .lv{{animation:none}}}}'''.replace('\n','')

def P(d,f='none',w=3,s=I,x=''): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}"{x}/>'
def F(d,f,o=1): return f'<path d="{d}" fill="{f}" stroke="none"'+(f' fill-opacity="{o}"' if o<1 else '')+'/>'
def B(x,y,w,h,r,f,sw=3,x2=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{I}" stroke-width="{sw}"{x2}/>'
def O(x,y,r,f,sw=3,s=I): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"'+(f' stroke="{s}" stroke-width="{sw}"' if sw else ' stroke="none"')+'/>'
def T(x,y,s,t,f='#f2ead2',a='middle',x2=''): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" stroke="none" {FONT}{x2}>{t}</text>'
def G(x,y,t,s=1,r=0,c=''): return f'<g{c} transform="translate({x} {y})'+(f' rotate({r})' if r else '')+(f' scale({s})' if s!=1 else '')+f'">{t}</g>'
def limb(d,c,w): return P(d,'none',w+5)+P(d,'none',w,c)
def hose(d,c,w=8):  # ribbed robot arm
  return limb(d,c,w)+f'<path d="{d}" fill="none" stroke="{I}" stroke-opacity=".45" stroke-width="{w}" stroke-dasharray="1.6 4.4" stroke-linecap="butt"/>'
def svg(t,c=''): return f'<svg{c} {V} fill="none" stroke-linecap="round" stroke-linejoin="round">{t}</svg>'

def wall():
  R=C.R; o='<rect x="-300" width="1200" height="500" fill="#37686b"/>'
  # seventies wallpaper
  w=''
  for r in range(7):
    for c in range(16):
      x=c*42+(21 if r%2 else 0)-10; y=112+r*36
      w+=f'M{x-15},{y}a15,15 0 1 0 30,0a15,15 0 1 0 -30,0M{x-7},{y}a7,7 0 1 0 14,0a7,7 0 1 0 -14,0'
  o+=P(w,'none',4,'#3f7375')
  # wainscot
  o+=F('M-300,352H900V500H-300Z','#2a4d55')+P('M-300,352H900','none',9)+P('M-300,352H900','none',4,'#b08a55')
  o+=P(''.join(f'M{x},360V500' for x in range(-12,620,24)),'none',2,'#213f48')
  # ceiling, pipes, cables
  o+=F('M-300,0H900V92H-300Z','#234850')+P('M-300,92H900','none',3)
  o+=P('M-20,106H352Q366,106 366,120V500','none',17)+P('M-20,106H352Q366,106 366,120V500','none',11,'#7d6b57')+P('M-20,103H352','none',2,'#a38e72')
  o+=B(357,300,18,12,2,'#a08a68',2.5)
  o+=P('M126,392C170,350 178,420 206,398S196,356 224,378S250,430 268,396S250,360 280,372','none',7)+P('M126,392C170,350 178,420 206,398S196,356 224,378S250,430 268,396S250,360 280,372','none',3,'#a5653f')
  for x in(100,262): o+=B(x,97,12,18,2,'#a08a68',2.5)
  o+=B(357,140,18,12,2,'#a08a68',2.5)
  o+=P('M-10,60Q70,96 150,62T330,94T470,74T620,66','none',6)+P('M-10,60Q70,96 150,62T330,94T470,74T620,66','none',3,'#a5653f')
  o+=P('M-10,40Q120,86 250,60T430,60T620,40','none',5)+P('M-10,40Q120,86 250,60T430,60T620,40','none',2.4,'#b99a3e')
  return o

def window():
  R=C.R; o=B(136,120,124,216,8,'#7a5638',3.5)
  o+=F('M144,128H252V328H144Z','#40315c')+F('M144,190H252V328H144Z','#6a4170')+F('M144,232H252V328H144Z','#a65a68')+F('M144,268H252V328H144Z','#d5845c')+F('M144,296H252V328H144Z','#e6ab69')
  for _ in range(9): o+=O(R.randint(150,246),R.randint(134,205),1,'#e8d9f0',0)
  o+=O(231,284,13,'#f3cf85',0)
  far='M144,328V292h10v-8h12v14h10v-24h6v-8h4v8h6v30h12v-18h16v14h10v-20h14v10h8V328Z'
  o+=F(far,'#84485f')
  o+=F('M144,328V306h14v-22h18v18h12v-34l8,-10l8,10v38h12v-16h20v22h16V328Z','#3a2b50')
  for x,y in((162,290),(169,290),(162,298),(169,305),(192,276),(199,276),(192,285),(199,294),(222,296),(229,296),(229,304),(248,316),(149,312)): o+=F(f'M{x},{y}h3.6v4.6h-3.6Z','#f5c667')
  # a very small visitor, looking in
  o+=G(222,240,P('M-7,-2C-7,-12 7,-12 7,-2Z','#bfe3d2',1.8)+O(0,-5,2.4,'#7fae4e',1.2)+P('M-15,0C-9,-5 9,-5 15,0C9,6 -9,6 -15,0Z','#b9a7cf',2)+O(-7,.6,1.2,'#ffd76a',0)+O(0,1.6,1.2,'#ffd76a',0)+O(7,.6,1.2,'#ffd76a',0),1,-8)
  o+=P('M144,128H252V328H144Z','none',3)+P('M198,128V328M144,216H252','none',8)+P('M198,128V328M144,216H252','none',4,'#7a5638')
  o+=B(129,330,138,11,3,'#94694a',3)
  return o

def reel(x,y): return G(x,y,O(0,0,23,'#cdbf9d')+''.join(G(0,0,P('M-5,-9L-8,-18Q0,-22 8,-18L5,-9Q0,-11 -5,-9Z','#2b3b45',2),1,a) for a in(0,120,240))+O(0,0,5,'#d99a3d',2.4))
def cabinet():
  o=B(-14,208,146,300,6,'#5a7f78',3.5)+F('M118,212H130V480H118Z','#17121c',.2)
  o+=B(2,216,116,20,4,'#1b2b2c',3)+T(60,231,13,'A PENSAR…','#f0b14a')
  o+=B(2,243,116,55,6,'#41605d',3)+P('M38,295Q60,284 86,295','none',3,'#2a2030')
  # hamster wheel: the real motor of the computer
  o+=O(31,270,24,'#20302f')
  o+=reel(90,270)
  o+=B(2,304,50,31,4,'#33504f',3)
  # oscilloscope
  o+=B(59,303,62,41,5,'#c49a52',3)+B(64,308,38,30,5,'#12342c',2.5)+P('M66,323H100M83,310V336','none',1,'#2f6a55')
  o+=P('M67,323Q71,306 75,323T83,323T91,323T99,323','none',2.6,'#8df0a8')
  o+=O(111,313,4,'#e9dcc0',2)+O(111,324,4,'#e9dcc0',2)+O(111,334,3,'#d9693f',1.8)
  # forbidden lever
  o+=B(0,341,54,13,2,'#e2bd4f',2.4)+T(27,351,9.4,'NÃO MEXER',I)
  o+=B(54,350,20,40,4,'#3b4a55',3)+P('M64,358V382','none',5)
  o+=P('M64,370L72,354','none',7)+P('M64,370L72,354','none',3,'#c9c3b2')+O(73,351,5.5,'#e07b3c',2.6)
  return o
def hamster():
  return G(31,281,P('M-13,4C-15,-10 -4,-13 3,-11C12,-13 16,-5 14,0C13,6 6,8 -2,8C-8,8 -12,7 -13,4Z','#d99a5a',2.4)+F('M-6,6C-4,-1 6,0 8,6Z','#f3dcb6')+O(1,-11,3.4,'#d99a5a',2)+O(8,-3.5,1.7,I,0)+O(14,-1,1.5,'#e8837a',0)+P('M-8,7l-4,4M4,8l5,3','none',2.6)+P('M-2,-10Q4,-6 12,-8','none',2.6,'#e2574a'))

def shelf():
  o=''
  for y in(222,274): o+=B(266,y,100,7,2,'#9a6d48',2.8)+P(f'M276,{y+8}v7l-6,-7M356,{y+8}v7l6,-7','#6f4c33',2.2)
  # upper: spare head, jar of eyes, football
  o+=B(272,199,26,22,5,'#7fa9a3',2.6)+O(280,208,3.6,'#f2ead2',1.8)+P('M288,208h6M279,216h12','none',2.2)+P('M285,199v-6','none',2.4)+O(285,192,2.6,'#e0a23e',1.8)
  o+=B(307,200,20,21,4,'#a9cfc6',2.4)+B(305,196,24,6,2,'#c9753f',2.2)+''.join(O(a,b,3.7,'#f7f2e2',1.5)+O(a+c,b+d,1.4,I,0) for a,b,c,d in((312,215,1,-1),(321,214,-1,0),(316,207,0,1)))
  o+=G(349,210,O(0,0,11,'#e4dfcf',2.6)+F('M0,-5L4.8,-1.500 3,4H-3L-4.800,-1.500Z',I)+P('M0,-5V-10M4.800,-1.500L10,-4M3,4L6,9M-3,4L-6,9M-4.800,-1.500L-10,-4','none',1.7))
  # lower: spare arm, box of screws, bulb with an idea
  o+=hose('M274,266Q284,250 296,262','#b9a8cc',5)+P('M294,258q8,-6 10,1M296,265q8,5 11,-1','none',4)
  o+=B(313,253,30,20,2,'#b98a4e',2.6)+T(328,267,8,'PEÇAS',I)+P('M317,253l3,-7M325,253l-2,-9M333,253l4,-8','none',3,'#cfc8b4')
  o+=O(355,259,7.5,'#f0cd6d',2.4)+B(351,266,8,7,1,'#8b8f94',2)
  return o

def clock():
  return G(-15,4,dial())
def dial():
  # runs backwards, with a thirteenth hour
  o=O(318,157,29,'#e5d9b8',3.5)+O(318,157,24,'none',1.6,'#b99a5a')
  for i in range(13):
    a=-math.pi/2-2*math.pi*(i+1)/13+2*math.pi/13
    o+=T(round(318+19.500*math.cos(a),1),round(160+19.500*math.sin(a),1),7.5,str(i if i else 13),I)
  return o+P('M318,157L309,146M318,157L329,152','none',3)+O(318,157,2.6,'#d9693f',1.6)

def board():
  ch='#e6e8da'; L=lambda d,w=2.4,c=ch: P(d,'none',w,c)
  o=B(376,206,150,136,4,'#8a6040',3.5)+B(383,213,136,122,2,'#27483f',2.6)+F('M384,300Q440,270 518,290V318Q440,300 384,330Z','#fff',.045)
  o+=T(391,231,11.5,'2 + 2 = 4 (quase)',ch,'start')+T(391,248,11.5,'chá + torrada = génio','#f0cf7a','start')
  o+=T(391,264,10.5,'½ robô = ro',ch,'start')+T(506,264,10.5,'x = ?','#e9a58f','end')
  o+='<g transform="translate(50 -17)">'
  # diagram of the exercise, facing the same way as the player
  o+=O(405,291,6.5,'none',2.4,ch)+L('M412,297L441,298M412,298L391,300M413,298V319H407M440,298L441,319H453M441,298L463,293',2.8)+L('M386,321H470',1.6)
  o+=L('M391,307q-4,-1 -5,-5M463,286q4,1 5,4',1.7,'#f0cf7a')+T(412,331,8,'mão',ch)+T(447,331,8,'joelho',ch)
  o+='</g>'+T(391,284,10.5,'herói',ch,'start')+L('M409,289l3,6 6,.6 -4.500,4.400 1.500,6.500 -6,-3.300 -6,3.300 1.500,-6.500 -4.500,-4.400 6,-.6Z',1.8,'#f0cf7a')
  o+=B(388,339,70,7,2,'#a5754d',2.6)+P('M396,337h9M420,337h6','none',4,'#f0e6d0')
  return o

def tesla():
  o=P('M557,440L563,262H583L589,440Z','#b8743e',3)
  o+=P(''.join(f'M{563-i*.34:.1f},{270+i*9}q10,5 {20+i*.68:.1f},0' for i in range(19)),'none',2.4,'#7c4528')
  o+=B(546,238,54,24,12,'#a9b4b4',3.2)+P('M556,245H585','none',4,'#d5dcd6')+O(573,232,7,'#a9b4b4',3)
  return o
def lights():
  R=C.R; o='<g class="tw">'
  o+=P('M573,224L564,214 572,208 560,196M548,248L537,240 536,250 524,246M598,250L604,240','none',6,'#7ad3e8')+P('M573,224L564,214 572,208 560,196M548,248L537,240 536,250 524,246M598,250L604,240','none',2.4,'#f0fbff')
  pal=['#f0b14a','#e2674a','#8fd88a','#7cc6dd']; s=''
  for r in range(3):
    for c in range(5):
      on=(r*5+c)%2; t=O(9+c*9,311+r*8.5,2.8,R.choice(pal) if on or R.random()<.6 else '#203432',1.4)
      if on: o+=t
      else: s+=t
  return s+o+'</g>'

def bigrobot():
  y0='#d9a441'; dk='#b17f2c'; m='#8fa3a3'; o=''
  # hand on hip
  o+=hose('M358,370Q384,384 366,414',m,9)
  # body
  o+=P('M284,500V368Q284,352 300,352H346Q362,352 362,368V500Z',y0,3.4)+F('M349,354Q360,355 360,368V500H349Z',I,.18)
  o+=''.join(O(a,b,1.8,dk,1.2) for a,b in((291,361),(355,361),(291,430),(355,430)))
  # his heart is an oscilloscope
  o+=B(297,366,52,34,7,'#cfc3a0',3)+B(302,371,42,24,5,'#143a31',2.4)+P('M304,384h8l4,-7 5,14 4,-10 3,3h14','none',2.6,'#8df0a8')
  o+=O(302,409,4,'#d9693f',2.2)+O(314,409,4,'#7fb7a4',2.2)+P('M326,406h20M326,412h14','none',2.6)
  # patch
  o+=G(338,428,B(-10,-7,20,14,3,'#dcb9a0',2)+P('M0,-4v8M-4,0h8','none',2))
  # neck and head
  o+=B(311,341,24,13,3,m,3)+P('M312,347H334','none',2)
  o+=P('M289,340V308Q289,296 301,296H345Q357,296 357,308V340Q357,344 352,344H294Q289,344 289,340Z',y0,3.4)+F('M346,298Q355,299 355,308V342H346Z',I,.18)
  o+=B(355,312,8,17,3,m,2.8)+B(283,312,8,17,3,m,2.8)
  o+=P('M323,296Q320,288 326,284','none',3)+O(327,281,4.500,'#e2674a',2.4)
  # odd eyes: one big, one small, one eyebrow
  o+=O(309,314,10.5,'#f5efdc',2.8)+O(306,315,4.200,I,0)+O(304.500,313,1.4,'#fff',0)
  o+=O(337,315,7.500,'#f5efdc',2.8)+O(335,316,3.200,I,0)+P('M329,303Q337,299 345,304','none',3.4)
  o+=P('M304,329H343Q342,340 323,340Q305,340 304,329Z','#5b2430',2.6)+P('M307,330.500H341','none',3.200,'#f5efdc')+P('M316,329v4M330,329v4','none',1.500)
  # bent chimney hat and dent
  o+=P('M296,302l5,-3 3,3','none',2,dk)
  return o
def wave():
  m='#8fa3a3'
  o=hose('M287,372Q268,364 272,340Q274,328 279,322',m,9)
  o+=P('M270,315L262,303M277,311L274,296M285,312L288,299','none',9.500)+P('M270,315L262,303M277,311L274,296M285,312L288,299','none',5,'#d9a441')+O(278,317,9,'#d9a441',2.8)
  return '<g transform="translate(-6 0)"><g class="lw">'+o+'</g></g>'

def professor():
  sk='#e7b791'; hw='#e9e5d8'; co='#d6d3c2'; o=''
  o+=P('M392,500V418C392,401 404,397 420,397C436,397 448,401 448,418V500Z',co,3.200)+F('M437,400Q446,404 446,418V500H437Z',I,.16)
  o+=P('M411,397L420,424L429,397Z','#6e93a0',2.6)+G(420,405,P('M0,0L-10,-5V6ZM0,0L10,-5V6Z','#d08a3a',2.2)+O(0,0,2.6,'#d08a3a',2))
  o+=P('M411,397L406,416 420,430 434,416 429,397','none',2.6)+P('M420,430V500','none',2.4)
  o+=P('M428,440h14v14h-14Z','none',2.200)+P('M432,440v-7M437,440v-9','none',3,'#c9753f')
  # empty saucer: the tea has driven away
  o+=limb('M398,414L389,434 404,444',co,12)+O(406,443,6,sk,2.6)+P('M394,436H430Q426,443 412,443Q398,443 394,436Z','#8fb7b5',2.6)
  # hair, a small explosion
  o+=P('M396,384L381,388 387,377 373,372 385,365 375,352 390,353 388,337 401,345 407,329 417,341 429,328 434,343 448,336 447,351 462,351 453,363 465,371 452,375 459,387 443,384Z',hw,3.200)
  o+=P('M382,366l9,1M392,352l6,7M409,337l2,8M430,336l-1,8M446,352l-6,5M456,366l-7,1','none',2,'#aaa698')
  o+=O(400,374,4.500,sk,2.4)+O(440,374,4.500,sk,2.4)
  o+=P('M402,364C402,342 438,342 438,364C438,384 431,394 420,394C409,394 402,384 402,364Z',sk,3)
  # glasses on the forehead (the ones he is looking for) and on the nose
  o+=O(412,355,5.500,'#cfe6e2',2.200)+O(428,355,5.500,'#cfe6e2',2.200)+P('M417.500,354h5M402,356l4,-1M438,356l-4,-1','none',2.200)
  o+=O(411,370,7,'#f3f4e8',2.400)+O(429,370,7,'#f3f4e8',2.400)+P('M418,369h4','none',2.400)
  o+=O(413,371,2.300,I,0)+O(431,369,2.300,I,0)
  o+=P('M420,374q5,5 -1,6','none',2.200)
  o+=P('M420,381C412,376 407,381 404,386C411,389 417,387 420,384C423,387 429,389 436,386C433,381 428,376 420,381Z',hw,2.400)+P('M416,389.500Q420,392 424,389.500','none',2.200)
  # chalk hand, pointing at the board
  o+=limb('M440,414L463,398 461,354',co,12)
  o+=P('M459,344L456,331','none',6.500)+P('M459,344L456,331','none',3.400,'#fff')+O(461,346,7,sk,2.600)+P('M455,346h5','none',1.800)
  return o

def springbody():
  c='#a192bd'; o=''
  o+=hose('M84,424Q66,412 70,386Q71,376 72,366','#8fa3a3',7)+P('M66,358q0,10 7,10q7,0 7,-10','none',8)+P('M66,358q0,10 7,10q7,0 7,-10','none',4,c)
  o+=hose('M118,424Q138,420 132,398','#8fa3a3',7)+P('M126,390q0,9 6,9q7,0 7,-9','none',8)+P('M126,390q0,9 6,9q7,0 7,-9','none',4,c)
  o+=P('M80,500V424Q80,414 90,414H112Q122,414 122,424V500Z',c,3.200)+F('M112,416Q120,416 120,424V500H112Z',I,.18)
  o+=P('M90,427h22M90,433h22','none',2.200)+O(101,443,4,'#e0b04a',2)
  o+=B(92,408,18,8,2,'#6f6488',2.8)
  return o
def springhead():
  c='#a192bd'; z='M101,408'+''.join(f'L{94 if i%2 else 108},{404-i*3.700:.1f}' for i in range(6))+'L101,383'
  o=P(z,'none',6)+P(z,'none',2.800,'#d8d6cc')
  o+=B(80,352,42,31,8,c,3.200)+F('M113,354Q120,354 120,361V376Q120,381 113,381Z',I,.18)
  o+=B(74,361,7,12,2,'#e0b04a',2.400)+B(121,361,7,12,2,'#e0b04a',2.400)
  o+=O(92,364,7,'#f5efdc',2.500)+O(110,364,7,'#f5efdc',2.500)+O(92,361,2.600,I,0)+O(110,361,2.600,I,0)
  o+=f'<ellipse cx="101" cy="376" rx="4.500" ry="4" fill="#5b2430" stroke="{I}" stroke-width="2.200"/>'
  return f'<g class="lh">{o}</g>'

def toast():
  t=P('M-9,9V-3C-14,-6 -11,-13 -4,-12H4C11,-13 14,-6 9,-3V9Z','#c98f4f',2.600)+P('M-5.500,5.500V-4C-8,-6 -6,-9 -3,-8.500H3C6,-9 8,-6 5.500,-4V5.500Z','#efcf94',0)+O(-2.800,-2.500,1.300,I,0)+O(2.800,-2.500,1.300,I,0)+P('M-3,1Q0,4.500 3,1','none',1.700)
  return '<g class="lt">'+G(23,382,t,1,-8)+G(45,390,t,.95,10)+'</g>'
def toaster():
  o=P('M10,440L4,500M56,440L62,500','none',9)+P('M10,440L4,500M56,440L62,500','none',4,'#8a6040')+B(0,432,66,9,3,'#a5754d',3)
  o+=P('M13,414L3,404M54,414L64,403','none',7)+P('M13,414L3,404M54,414L64,403','none',2.800,'#d8d6cc')+O(2,402,4.200,'#d8d6cc',2.200)+O(65,401,4.200,'#d8d6cc',2.200)
  o+=P('M10,432V411Q10,399 22,399H46Q58,399 58,411V432Z','#b9c4bf',3.200)+F('M49,401Q56,402 56,411V430H49Z',I,.18)+P('M17,399H51','none',5)
  o+=O(26,412,2.400,I,0)+O(41,412,2.400,I,0)+P('M27,419H40Q39,427 33.500,427Q28,427 27,419Z','#5b2430',2.200)+P('M15,408V416','none',2.600,'#eef2ea')
  o+=O(20,418,2.200,'#e39a86',0)+O(47,418,2.200,'#e39a86',0)
  return o

def bench():
  o=B(452,440,170,12,3,'#a5754d',3)+P('M466,452V500M600,452V500','none',11)+P('M466,452V500M600,452V500','none',5.500,'#7a5638')
  return o+P('M480,437H598','none',7)+P('M480,437H598','none',3,'#7d8fa8')
def vacuum():
  o=P('M462,434Q462,422 474,422H502Q514,422 514,434Z','#c9784c',2.800)+P('M464,430H512','none',2,'#7c4528')+B(466,432,44,5,2,'#4b4353',2.200)
  o+=O(470,427.500,2.200,'#f5efdc',1.400)+O(478,427.500,2.200,'#f5efdc',1.400)+O(506,427,1.800,'#8df0a8',1.200)
  o+=P('M479,420H507','none',4.500)+P('M480,420H506','none',1.800,'#8fb7b5')
  o+=P('M500,409q8,-1 6,4q-2,4 -8,3','none',2.400)+P('M484,406H502Q502,419 493,419Q484,419 484,406Z','#8fb7b5',2.600)+P('M486,407.500H500','none',2.400,'#8a4b25')
  return o+P('M490,402q-3,-4 0,-7M496,402q3,-4 0,-7','none',2,'#e8efe6',' stroke-opacity=".7"')
def swapped():
  c='#86b9a8'; m='#8fa3a3'; o=''
  def shoe(x,y,r): return G(x,y,P('M-7,-6H3Q5,0 11,1Q14,3 13,7H-7Z','#e3b34b',2.600)+P('M-7,7H13','none',3.200,'#f5efdc')+P('M2,-1l4,-2','none',1.700),1,r)
  def hand(x,y,r): return G(x,y,P('M4,-3L14,-9M6,0H17M4,3L13,8','none',7.500)+P('M4,-3L14,-9M6,0H17M4,3L13,8','none',3.400,c)+O(2,0,6,c,2.500),1,r)
  # where arms should be: legs. where legs should be: arms
  o+=hose('M512,402L510,428',m,6)+G(0,0,'')+G(1018,0,'')
  o+=f'<g transform="translate(509 429) scale(-1 1)">{shoe(0,0,0)}</g>'
  o+=hose('M566,402L570,428',m,6)+hand(571,432,0)
  o+=hose('M506,397Q486,406 474,402',m,6)+f'<g transform="translate(466 402) scale(-1 1) rotate(-84)">{shoe(0,0,0)}</g>'
  o+=hose('M566,394Q582,394 584,380',m,6)+hand(585,376,-62)
  o+=B(499,383,78,25,8,c,3.200)+F('M502,400H574Q574,406 568,406H508Q502,406 502,400Z',I,.18)
  o+=B(530,388,20,13,3,'#f0e6c8',2.200)+T(540,398.500,10,'1½',I)
  o+=P('M498,390L492,386','none',8)
  o+=B(465,362,36,29,8,c,3.200)+P('M465,370H501','none',7.500)+P('M466,370H500','none',3.600,'#e0843f')
  o+=P('M484,362Q486,355 481,351','none',2.800)+O(480,349,3.600,'#f0cf5a',2.200)
  o+=O(474,379,4.800,'#f5efdc',2.200)+O(487,379,4.800,'#f5efdc',2.200)+O(472.500,379,2,I,0)+O(485.500,379,2,I,0)
  o+=P('M473,387Q480,389 486,386','none',2.200)+P('M479,388q0,6 4,5q3,-1 1,-6Z','#e58a7a',1.800)
  return o

def scene():
  C.R.seed(1970)
  h=svg(wall()+window()+cabinet()+shelf()+clock()+board()+tesla())
  h+=svg('<g class="lr">'+reel(31,270)+'</g>'+hamster()+lights())
  h+=svg(bench())+svg(G(60,0,vacuum()),' class="lv"')
  h+=C.layer(G(8,0,swapped()),1,1)
  h+=C.layer(bigrobot()+wave(),0,0)
  h+=svg(toast())
  h+=C.layer(G(-9,0,professor())+toaster(),1,0)
  h+=C.layer(springbody()+springhead(),0,1)
  return h
