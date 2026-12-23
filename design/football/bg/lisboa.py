import crowd as C
TITLE='Rua de Lisboa'
I='#17121c'
# calm wave paving: two close stone tones under small irregular cobbles
def _uri(w,h,b): return "url(\"data:image/svg+xml,"+f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}'>{b}</svg>".replace('<','%3C').replace('>','%3E').replace('#','%23')+'\")'
def _paving():
  _w=_uri(240,88,"<path d='M0,30C40,2 80,2 120,30S200,58 240,30V62C200,90 160,90 120,62S40,34 0,62Z' fill='#bba6ad'/>")
  rr=C.random.Random(3); q=''; n=5; z=12
  P=[[(x*z+rr.uniform(-2,2) if 0<x<n else x*z, y*z+rr.uniform(-2,2) if 0<y<n else y*z) for x in range(n+1)] for y in range(n+1)]
  for y in range(n):
    for x in range(n):
      a,b,c_,d=P[y][x],P[y][x+1],P[y+1][x+1],P[y+1][x]; q+=f"M{a[0]:.0f},{a[1]:.0f}L{b[0]:.0f},{b[1]:.0f}M{a[0]:.0f},{a[1]:.0f}L{d[0]:.0f},{d[1]:.0f}"
  return _uri(60,60,f"<path d='{q}' stroke='#7a6480' stroke-opacity='.2' stroke-width='1.6'/>")+','+_w
PITCH=f'background:{_paving()},#cdb9b8;border-top-color:#f0dcc0'
CSS='''#v-lisboa::after{content:"";position:absolute;inset:0;background:linear-gradient(#2a2358aa,#2a235800 42%)}
@media(orientation:landscape){#v-lisboa::after{background:radial-gradient(ellipse 36% 56% at 4% 8%,#2a2358cc 42%,#2a235800),radial-gradient(ellipse 38% 58% at 96% 6%,#2a2358cc 46%,#2a235800),linear-gradient(#2a2358b0,#2a235800 38%)}}
#v-lisboa .lisboa-wash{animation:lisboa-wash 3.4s ease-in-out infinite alternate;transform-origin:34% 44%}
#v-lisboa .lisboa-arm{animation:lisboa-arm 2.8s ease-in-out infinite alternate;transform-origin:497px 391px}
#v-lisboa .lisboa-leg{animation:lisboa-leg 2.8s ease-in-out infinite alternate;transform-origin:545px 392px}
#v-lisboa .lisboa-smoke{animation:lisboa-smoke 4s linear infinite}
#v-lisboa .lisboa-boat{animation:lisboa-boat 14s ease-in-out infinite alternate}
@keyframes lisboa-wash{from{transform:rotate(-.5deg)}to{transform:rotate(.6deg)}}
@keyframes lisboa-arm{from{transform:rotate(-13deg)}to{transform:rotate(5deg)}}
@keyframes lisboa-leg{from{transform:rotate(15deg)}to{transform:rotate(-5deg)}}
@keyframes lisboa-smoke{0%{transform:translateY(2%);opacity:0}25%{opacity:.8}100%{transform:translateY(-5%);opacity:0}}
@keyframes lisboa-boat{from{transform:translateX(-1.5%)}to{transform:translateX(5%)}}
@media(prefers-reduced-motion:reduce){#v-lisboa .lisboa-wash,#v-lisboa .lisboa-arm,#v-lisboa .lisboa-leg,#v-lisboa .lisboa-smoke,#v-lisboa .lisboa-boat{animation:none}}'''
S='fill="none" stroke-linecap="round" stroke-linejoin="round"'
def svg(b,cls=''): return f'<svg {C.V} {S}'+(f' class="{cls}"' if cls else '')+f'>{b}</svg>'
def p(d,f='none',w=2.6,s=I,x=''): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}"{x}/>'
def f(d,c,o=None): return f'<path d="{d}" fill="{c}"'+(f' fill-opacity="{o}"' if o else '')+'/>'
def c(x,y,r,col,w=2.4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"'+(f' stroke="{I}" stroke-width="{w}"' if w else '')+'/>'
def r(x,y,w,h,col,sw=2.6,rx=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}"'+(f' rx="{rx}"' if rx else '')+f' fill="{col}"'+(f' stroke="{I}" stroke-width="{sw}"' if sw else '')+'/>'
def limb(d,col,w): return p(d,w=w+4.4)+p(d,w=w,s=col)
def g(x,y,s,b,flip=1,rot=0): return f'<g transform="translate({x} {y})'+(f' rotate({rot})' if rot else '')+f' scale({s*flip} {s})">{b}</g>'
def text(x,y,t,size,col,extra=''): return f'<text x="{x}" y="{y}" text-anchor="middle" fill="{col}" style="font:{size}px \'Lilita One\',\'Arial Black\',sans-serif"{extra}>{t}</text>'

def tile(id,a,b,d,n=16):
  h=n/2
  return f'<pattern id="lisboa-{id}" width="{n}" height="{n}" patternUnits="userSpaceOnUse"><rect width="{n}" height="{n}" fill="{a}"/><path d="M{h},2 L{n-2},{h} L{h},{n-2} L2,{h}Z" fill="{b}"/><circle cx="{h}" cy="{h}" r="2" fill="{d}"/><path d="M0,0H{n}V{n}" stroke="{d}" stroke-opacity=".45" stroke-width=".9" fill="none"/></pattern>'

def neighbour(x,y,s,k=.12):
  while 1: # no scarves, flags, wool hats or face paint: it is a warm summer evening
    t=C.person(x,y,s,k)
    if not any(m in t for m in('M27,10 L36,-74','M-40,-60','M-13,6 Q0,15','M-18,-26 C-19,-50','M-14,-13 h5')): break
  return t.replace('70','50')

def window(x,y,w=48,h=58,sh='#4f8a86',lit='#5a3a5e'):
  o=r(x-4,y-4,w+8,h+8,'#ead9cb',2.4)+r(x,y,w,h,lit,2.2)+f(f'M{x+1},{y+1}H{x+w-1}V{y+16}Q{x+w/2},{y+26} {x+1},{y+16}Z','#ffcf7a',.35)
  for sx in(x-19,x+w+5):
    o+=r(sx,y-2,14,h+5,sh,2.2)+''.join(p(f'M{sx+3},{y+6+j*8}h8',w=1.5,x=' stroke-opacity=".55"') for j in range(7))
  return o
def flowers(x,y,w,box='#b9653f'):
  o=r(x-6,y,w+12,17,box,2.4,3)+p(f'M{x-2},{y+6}h{w+4}',w=1.6,x=' stroke-opacity=".35"')
  o+=p(f'M{x-6},{y+2}'+''.join(f'q{w/12+1:.1f},-11 {w/6+2:.1f},0' for _ in range(6)),'#4d9165',2)
  for j in range(6): o+=c(round(x+j*(w/5),1),y-3+(j%2)*5,3.4,['#ffd9e2','#f0719a','#ffd06a'][j%3],1.5)
  return o

def far():
  o='<defs><linearGradient id="lisboa-sky" x2="0" y2="1"><stop stop-color="#473a86"/><stop offset=".42" stop-color="#9b5f9f"/><stop offset=".78" stop-color="#ee8e83"/><stop offset="1" stop-color="#ffc583"/></linearGradient>'
  o+=tile('ta','#5fa49f','#559892','#4a8a87')+tile('tb','#a3c3da','#94b7d2','#7ba3c4')+tile('tc','#c67b93','#bb6e88','#a75f7c')+tile('tr','#e7e5e6','#5c86bd','#e7e5e6',9)+'</defs>'
  o+='<rect x="-300" width="1200" height="320" fill="url(#lisboa-sky)"/>'
  for x,y,s in((196,120,1),(345,150,1.3),(255,58,.8)): o+=g(x,y,s,f('M-50,0H52C50,-10 34,-8 30,-12C24,-24 4,-22 0,-12C-14,-20 -26,-10 -28,-7C-40,-10 -48,-6 -50,0Z','#ffb3a0',.33))
  o+=c(395,292,62,'#ffe3a0',0).replace('/>',' fill-opacity=".28"/>')+c(395,292,41,'#ffe08a',0)
  # far bank, river, light path
  o+=f('M230,312C270,296 300,300 330,304C370,298 420,304 500,298V330H230Z','#a5679a')+f('M230,312H500V356H230Z','#7f8fc4')
  o+=f('M372,314h46l-6,4h-34ZM378,322h36l-4,4h-26ZM366,331h58l-5,4h-46ZM382,340h30l-3,4h-24Z','#ffe08a')
  o+=p('M285,322h26M300,332h34M432,320h16M430,342h20',w=2,s='#b4bfe4')
  # red suspension bridge
  R='#cf4a3c'; 
  for x in(352,428):
    o+=p(f'M{x-6},334L{x-4},247M{x+6},334L{x+4},247',w=5.5)+p(f'M{x-6},334L{x-4},247M{x+6},334L{x+4},247',w=3,s=R)
    o+=p(f'M{x-5},252h10M{x-5},266L{x+5},282M{x+5},266L{x-5},282M{x-6},290h12M{x-6},312L{x+6},326M{x+6},312L{x-6},326',w=2,s=R)
    o+=r(x-10,332,20,7,'#8b7f9d',2)
  o+=p('M230,300C300,300 335,274 352,247C372,306 408,306 428,247C440,270 455,284 500,298',w=4)+p('M230,300C300,300 335,274 352,247C372,306 408,306 428,247C440,270 455,284 500,298',w=1.9,s=R)
  o+=p('M362,272V304M371,284V304M380,290V304M390,291V304M400,290V304M409,284V304M418,272V304M341,264V304M330,277V304M318,286V304M306,292V304M438,266V304M447,277V304',w=1.4,s='#a13a3c')
  o+=r(230,303,270,7,R,2.2)
  return o

def lower():
  # rooftops below the viewpoint, wall and balustrade
  o=''
  for x,y,w,col,rf in((268,344,34,'#efc9a9','#c4654c'),(352,350,30,'#d9b9cf','#b95a4b'),(384,344,30,'#f0d3ac','#c96d50'),(414,351,38,'#b9cbe0','#b95a4b')):
    o+=r(x,y,w,40,col,2)+p(f'M{x-3},{y+2}L{x+w*.25:.0f},{y-9}H{x+w*.75:.0f}L{x+w+3},{y+2}Z',rf,2)+r(x+w/2-4,y+7,7,9,'#ffd98a',1.6)
  o+=r(268,382,190,80,'#c9aebb',2.8)
  o+=''.join(p(f'M{x},382c-5,-6 -4,-9 0,-14c4,5 5,8 0,14Z','#ead7d0',1.8) for x in range(276,456,11))
  o+=r(266,362,190,6.5,'#f0dfd3',2.4,2)
  # stairs with tiled risers
  n=7
  for i in range(n):
    y=388+i*10; a=374-i*3.4; b=446+i*1.2
    o+=r(round(a,1),y,round(b-a,1),10,'url(#lisboa-tr)',2)+r(round(a-2,1),y-2,round(b-a+4,1),4.2,'#f0dfd3',1.7,1)
  for x,y in((360,370),(450,370)): o+=r(x-7,y-10,14,60,'#e2cbc6',2.4)+r(x-9,y-13,18,6,'#f0dfd3',2.2,1)
  o+=c(450,349,7.5,'#ead7d0',2.2)
  # hidden football: one of the stone balls is not a stone ball
  o+='<g transform="translate(-90 0)">'+c(450,349,7.5,'#fbf7ef',2.2)+f('M450,345.500l3.500,2.600-1.300,4h-4.400l-1.300,-4Z',I)+p('M450,345.500v-3.500M453.500,348.100l3.200,-1M452.200,352.100l2,3M447.800,352.100l-2,3M446.500,348.100l-3.200,-1',w=1.4)+'</g>'
  return o

def houses():
  o=r(132,196,140,300,'url(#lisboa-tb)',3)+f('M133,197h16v270h-16Z','#53527f',.28)
  # house B: tiled roof, street name, calm closed shutters behind the player
  o+=p('M126,200L138,172H264L280,200Z','#a85352',3)+p('M146,176l-6,20M164,176l-5,20M182,176l-3,20M201,176v20M220,176l3,20M238,176l5,20M256,176l8,20',w=1.8,x=' stroke-opacity=".5"')+r(126,198,154,8,'#e6d5d2',2.6,2)
  o+=r(226,150,16,26,'#c98a78',2.6)+r(222,146,24,7,'#e6d5d2',2.4)
  o+=r(222,316,38,62,'#e9dcd6',2.4)+r(226,320,30,54,'#6d93b5',2.2)+p('M241,320v54M230,330h7M230,339h7M230,348h7M230,357h7M245,330h7M245,339h7M245,348h7M245,357h7',w=1.6,x=' stroke-opacity=".6"')
  o+=r(150,330,54,126,'#e9dcd6',2.4)+p('M156,456V350Q177,322 198,350V456Z','#5d7fa6',2.4)+p('M177,337V456M161,362h11v36h-11ZM182,362h11v36h-11Z',w=1.8,x=' stroke-opacity=".6"')
  o+=r(142,274,78,20,'#f3ece4',2.4,3)+f'<rect x="145" y="277" width="72" height="14" rx="1.500" stroke="#4c74ae" stroke-width="1.500"/>'+text(181,288.4,'Rua da Sardinha',9.4,'#34598f')
  sw='M0,0C-5,-9 -13,-10 -17,-8C-11,-5 -9,0 -5,3L-10,10L0,6L8,12L5,4C9,2 14,-2 20,-2C13,-7 6,-5 0,0Z'
  o+=g(241,296,.62,p(sw,'#3c4778',2.6))+g(257,281,.5,p(sw,'#3c4778',2.8))
  o+=g(259,173,.8,p('M8,0C20,2 20,-10 16,-16',w=4.5)+f('M-9,0C-10,-12 -5,-17 -3,-20C-9,-24 -8,-32 -7,-36L-2,-32H4L9,-36C10,-30 10,-24 5,-20C10,-14 11,-6 10,0Z',I)+c(-3,-27,1.6,'#ffd06a',0)+c(4,-27,1.6,'#ffd06a',0))
  # house A
  o+=r(-300,62,430,430,'url(#lisboa-ta)',3)+f('M112,63h17v400h-17Z','#2c3f66',.22)
  o+=p('M-300,66V40H120L138,66Z','#a85352',3)+r(-300,62,440,9,'#d9cdd0',2.6,2)
  for x in(10,74): o+=r(x,104,44,62,'#77aba7',2)+r(x+5,109,34,52,'#4f8a89',1.8)+p(f'M{x+22},109v52',w=1.8,x=' stroke-opacity=".6"')
  o+=window(16,214,40)+window(86,214,34)
  # house C
  o+=r(456,82,460,420,'url(#lisboa-tc)',3)+f('M457,83h14v400h-14Z','#53305f',.25)
  o+=p('M446,86L462,56H900V86Z','#98495a',3)+r(446,82,460,9,'#dccbd2',2.6,2)
  for x in(478,546): o+=r(x,112,44,62,'#cf96a8',2)+r(x+5,117,34,52,'#96607f',1.8)+p(f'M{x+22},117v52',w=1.8,x=' stroke-opacity=".6"')
  o+=window(480,212,36,58,'#8a5b86')+window(556,212,36,58,'#8a5b86')
  # balcony door, dark and calm behind the grandmother and the label
  o+=r(478,308,106,122,'#dcc3c5',2.6)+r(484,314,94,116,'#4b2f5c',2.4)+f('M485,315h92v112h-92Z','#7b4a66',.55)
  o+=p('M486,316C500,340 498,390 488,428H485V315ZM576,316C562,340 564,390 574,428H577V315Z','#a87796',2)
  o+=r(456,440,460,60,'#80577f',2.6)
  # house A tavern
  o+=r(4,362,122,100,'#3f2f55',2.8)+f('M5,363h120v16Q64,396 5,379Z','#ffcf7a',.22)
  o+=r(84,372,34,3,'#c98a5e',1.6)+''.join(r(x,360,6,12,q,1.6,1) for x,q in((88,'#6fae8d'),(98,'#d99a52'),(108,'#8f86c2')))
  o+=r(8,298,114,23,'#2c4a63',2.6,4)+text(65,315,'Tasca do Gato',15.5,'#f0c987')
  for i in range(8): o+=p(f'M{-1+i*16.5:.1f},330h16.500v19a8.250,8.250 0 0 1 -16.500,0Z',['#d9c3c4','#8a6398'][i%2],2.2)
  o+=r(-3,326,136,6,'#d9c3c4',2.2,2)
  # pavement
  o+=f('M-300,452H900V500H-300Z','#a28d9f')+p('M-300,452H900',w=2.4)+p('M-300,461H900M-300,472H900M-300,484H900',w=1.3,x=' stroke-opacity=".18"')
  o+=p('M298,456L286,500M327,456L339,500',w=3,s='#6b5a75')
  return o

def tram():
  Y='#f2b933'; W='#f5e8cf'
  o=f'<ellipse cx="0" cy="58" rx="46" ry="5" fill="{I}" fill-opacity=".28"/>'
  o+=p('M10,-64L46,-116',w=3.2)+p('M41,-116h10',w=4)
  o+=r(-30,46,60,12,'#4a3f57',2.6,3)
  o+=p('M-38,-52Q0,-72 38,-52V-46H-38Z',W,2.8)
  o+=p('M-36,-46H36L39,4V46Q39,51 34,51H-34Q-39,51 -39,46V4Z',Y,3)
  o+=p('M-35,-38H35L37,2H-37Z',W,2.4)
  o+=f('M27,3h10v45h-10Z','#a86a1c',.35)
  o+=r(-20,-61,40,15,'#2b2450',2.4,3)+text(0,-49.6,'FESTA',11,'#ffe08a')
  o+=r(-33,-34,17,31,'#8fb6cf',2.2,2)+r(16,-34,17,31,'#8fb6cf',2.2,2)+r(-13,-34,26,31,'#6a93b3',2.2,2)
  # driver with a big moustache
  o+=f('M-12,-4V-7Q0,-16 12,-7V-4Z','#3e4f8a')+c(0,-17,8.6,'#eeb48c',2)+p('M-9.500,-20C-9,-30 9,-30 9.500,-20Z','#3e4f8a',2)+p('M-10,-20.500H11',w=2.8)+c(-3.2,-17,1.4,I,0)+c(3.2,-17,1.4,I,0)+p('M0,-13C-2,-15.500 -7,-14 -8,-10.500C-5,-11 -2,-10 0,-11.500C2,-10 5,-11 8,-10.500C7,-14 2,-15.500 0,-13Z','#5a3822',1.3)
  # passengers: a pigeon and a very tall sock hat
  o+=p('M-32,-4C-32,-14 -28,-15 -28,-20C-28,-27 -19,-27 -19,-20C-19,-14 -17,-10 -17,-4Z','#8d8fb0',1.8)+c(-24,-20.5,1.5,I,0)+p('M-19.500,-20l4,2-4,1.500',Y,1.4)
  o+=c(24.5,-13,6.6,'#c98a5e',1.9)+p('M18,-15C18,-24 31,-24 31,-15Z','#e3c072',1.9)+c(22.3,-12.5,1.2,I,0)+c(27,-12.500,1.2,I,0)+p('M22,-9.500q2.500,2.500 5,0',w=1.4)
  o+=p('M-37,10H37',w=3,s=W)+c(0,25,10.5,'#5b4a66',2.6)+c(0,25,7.6,'#fff0b8',1.8)+text(-25,31,'7½',14,I)
  o+=c(26,25,3.6,'#ffd9a0',1.8)+r(-42,40,84,7,'#7b4a3a',2.5,3)
  return g(312,398,1,o)

def gull():
  o=p('M-5,0V-7M4,0V-7M-9,0h7M0,0h7',w=2.4,s='#e58a35')
  o+=p('M-20,-12C-10,-6 10,-5 14,-14C16,-20 14,-26 13,-30C12,-40 -2,-41 -3,-31C-4,-24 -10,-22 -26,-14Z','#f4eee9',2.4)
  o+=p('M-26,-14C-16,-24 -2,-24 6,-17C0,-9 -12,-9 -26,-14Z','#8f93b4',2.2)+p('M12,-33L25,-30L12,-27Z','#f2a23a',2)
  o+=p('M-2,-35H14L13,-29.500H7L6,-33L4,-29.500H-1Z','#2b2450',1.8)+p('M9,-34l2,0',w=1.2,s='#fff')+p('M-2,-35L-5,-33',w=2)
  return g(299,335.5,1.05,o)

def sardine(x,y,s,kind,flip=1,rot=0):
  back,bel=[('#5f8fb3','#dfe9ee'),('#4f7f9d','#e9e4d6'),('#6b87bd','#e4e6f0')][kind]
  o=limb('M-5,-14L-9,-6L-14,-1' if kind!=1 else 'M-5,-14L-14,-12L-18,-19',back,3.2)+limb('M5,-14L7,-6L5,0',back,3.2)
  o+=(p('M-15,1h-6',w=5) if kind!=1 else p('M-18,-20l-4,-4',w=5))+p('M5,1h7',w=5)
  # tail kicks out behind, body stands upright
  o+=p('M4,-17C9,-15 12,-19 20,-23C17,-17 17,-13 21,-7C13,-9 9,-8 2,-11Z',back,2.2)
  o+=p('M0,-74C11,-66 14,-46 11,-30C10,-20 6,-12 0,-10C-7,-12 -11,-22 -12,-32C-14,-48 -10,-66 0,-74Z',bel,2.6)
  o+=f('M0,-73C10,-65 13,-46 10,-30C9,-20 6,-13 1,-11C5,-26 6,-52 0,-73Z',back)
  o+=p('M-11,-47Q-3,-43 -1,-50',w=2)+c(1.5,-37,1.4,I,0)+c(2,-31,1.4,I,0)+c(1.5,-25,1.4,I,0)
  o+=p('M-7,-33q3,3 6,0M-7,-26q3,3 6,0M-5,-19q2,2 5,0',w=1.4,s=back)
  o+=c(-4,-60,5,'#fff',2)+c(-5,-60,2.2,I,0)+c(5,-60,3.8,'#fff',1.9)+c(4.4,-60,1.8,I,0)
  o+=p('M-7,-53Q0,-46 6,-53Q0,-50 -7,-53Z','#7a2740',1.7)
  if kind==0: # accordion
    o+=limb('M10,-38L17,-30L13,-26',back,3.2)+limb('M-10,-38L-18,-30L-13,-26',back,3.2)
    o+=p('M-12,-34L12,-34L14,-20L-14,-20Z','#f3e3cf',2.2)+p('M-8,-34v14M-4,-34v14M0,-34v14M4,-34v14M8,-34v14',w=1.5)+r(-19,-36,8,18,'#c25a86',2.2,2)+r(11,-36,8,18,'#c25a86',2.2,2)
    o+=p('M-10,-69Q0,-66 9,-69L5,-79H-6Z','#3f3560',2.1)+p('M-14,-68Q0,-63 13,-68',w=3)
  if kind==1: # folk skirt and a fan
    o+=p('M-12,-30H11L19,-13Q12,-9 8,-13Q2,-8 -2,-13Q-8,-8 -12,-13Q-17,-10 -20,-14Z','#e39a3c',2.3)+p('M-16,-19Q0,-15 16,-19',w=2,s='#fff1cf')
    o+=limb('M10,-40L19,-49L20,-58',back,3.2)+limb('M-10,-40L-19,-35L-14,-27',back,3.2)
    o+=c(21,-60,3.4,back,2)
    o+=c(6,-72,3.6,'#f0719a',1.7)+c(1,-75,3.6,'#ffd06a',1.7)+c(-5,-73,3.6,'#f0719a',1.7)
  if kind==2: # both arms up, party hat
    o+=limb('M10,-40L19,-52L17,-64',back,3.2)+limb('M-10,-40L-20,-50L-19,-63',back,3.2)+c(17.5,-66,3.4,back,2)+c(-19,-65,3.4,back,2)
    o+=p('M-7,-69L1,-90L8,-69Q0,-65 -7,-69Z','#59b08f',2.1)+p('M-4.500,-76l9,4M-1.500,-83l6,3',w=2,s='#fff1cf')+c(1,-91,3,'#ffd06a',1.7)
  return g(x,y,s,o,flip,rot)

def granny():
  sk='#f3c6a0'; d='#6f74bb'; dl='#8d92d2'
  o='<g class="lisboa-leg">'+limb('M545,391L562,387L577,383',sk,8.5)+p('M572,377L584,374Q592,377 590,385L575,389Z','#ef8fb0',2.4)+c(587,374,3.6,'#fff',1.7)+'</g>'
  o+=limb('M543,398L541,421L566,422',sk,8.5)+p('M561,416H573Q578,419 577,427H562Z','#ef8fb0',2.4)+c(577,417,3.4,'#fff',1.7)
  o+=limb('M499,394L500,408L499,422',sk,7.500)+p('M499,424h-8',w=8.6)+p('M499,424h-8',w=4.6,s=sk)
  # dress
  o+=p('M490,384C502,377 530,376 548,380C560,384 561,396 556,407C546,412 536,412 530,405C516,410 500,408 492,401C486,396 486,388 490,384Z',d,2.8)
  o+=f('M492,401C500,408 516,410 530,405C536,412 546,412 556,407C558,403 559,399 558.500,396C540,402 510,402 490,396Z','#4f529a')
  for x,y in((508,385),(521,390),(534,384),(546,390),(511,397),(529,398),(545,401)): o+=c(x,y,2.2,'#ffe3ea',0)+c(x,y,.9,'#f0a04a',0)
  o+=p('M524,378C521,388 523,398 526,406',w=4.5,s='#f3ebe2')+p('M524,377C516,370 512,373 515,378C519,381 522,380 525,378C530,372 536,374 532,379C529,381 527,380 524,377Z','#f3ebe2',1.8)
  # head
  h=p('M489,379L494,391L484,394L480,384Z',sk,2.2)
  h+=c(494,362,8,'#d6d2e2',2.4)+p('M490,360q4,-4 8,0',w=1.5)
  h+=p('M464,374C463,361 474,356 482,358C492,360 495,370 492,379C489,388 477,391 470,386C465,383 464,379 464,374Z',sk,2.6)
  h+=p('M465,366C466,355 478,351 487,355C496,359 498,371 493,381C489,380 488,374 487,370C480,369 471,368 465,366Z','#d6d2e2',2.5)+p('M473,361Q482,359 489,366',w=1.5,x=' stroke-opacity=".6"')
  h+=c(489,376,3.2,sk,1.9)+c(489,382,1.7,'#ffd06a',1.2)
  h+=c(468,374,4.6,'#fff',1.9)+c(478,374,4.8,'#fff',1.9)+p('M482.800,373.500L488,373',w=1.7)+c(467.3,374.4,1.8,I,0)+c(477,374.4,1.8,I,0)
  h+=p('M465,381Q470,388 478,382Q471,384 465,381Z','#7a2740',1.7)+f('M479,380h5v2.500h-5Z','#ef8f8f')
  o+=h
  o+='<g class="lisboa-arm">'+limb('M497,391L476,393L454,391',sk,7)+p('M457,391l-9,-2M457,392l-9,1.500',w=5.6)+p('M457,391l-9,-2M457,392l-9,1.500',w=2.4,s=sk)+limb('M499,391L487,393',dl,8.500)+'</g>'
  return o

def balcony():
  o=''.join(p(f'M{x},411V431',w=1.9,s='#3a2c4f') for x in range(464,900,12))
  o+=p('M460,410H900',w=5)+p('M460,410H900',w=2.2,s='#8f7ea6')+r(454,430,460,9,'#ead7d0',2.6,2)
  for x in(470,530,590): o+=p(f'M{x},439h13v4q-1,9 -13,11Z','#d3b9bd',2.2)
  return o

def grill():
  o=r(-29,-30,62,31,'#7a5470',2.6)+p('M-29,-24H33M-9,-24V1M12,-24V1',w=1.6,x=' stroke-opacity=".5"')+p('M-20,0L-14,-26M20,0L14,-26',w=3.4)+p('M-27,-36H27L20,-20H-20Z','#5b5068',2.6)+f('M-21,-34H21L19,-29H-19Z','#ff9a4d')+p('M-29,-37H29',w=4)
  for x in(-16,1): o+=g(x,-42,1,p('M-9,0C-5,-5 4,-5 8,0L13,-4V4L8,0C4,5 -5,5 -9,0Z','#8fb0c4',1.8)+c(-5,-.8,1.1,I,0)+p('M0,-3v6',w=1.2))
  return g(33,451,1,o)

def cook():
  sk='#eeb48c'
  o=p('M-22,60V26C-22,10 -12,6 0,6C12,6 22,10 22,26V60Z','#f0e4dc',2.8)+p('M-12,60V30H12V60',w=2.2,x=' fill="#8fb7a6"').replace('fill="none" ','')
  o+=limb('M20,24L33,10L30,-14',sk,7)+limb('M19,22L28,15','#f0e4dc',9)+c(30,-18,6,sk,2.4)+p('M27,-20h6M27,-17h6',w=1.3)
  o+=limb('M-20,26L-23,38L-8,40',sk,7)
  o+=c(-16,-17,4,sk,2.2)+c(16,-17,4,sk,2.2)+p('M-16,-22C-16,-40 16,-40 16,-22C17,-6 9,2 0,2C-9,2 -17,-6 -16,-22Z',sk,2.8)
  o+=p('M-16,-29C-28,-34 -22,-50 -11,-46C-7,-56 8,-56 11,-46C22,-50 28,-34 16,-29Z','#f7efe8',2.6)+p('M-16,-28Q0,-33 16,-28',w=2.4)
  o+=p('M-11,-24L-3,-20M11,-24L3,-20',w=3)+c(-6,-17,2.2,I,0)+c(6,-17,2.2,I,0)+c(0,-12.5,3.4,'#e59a78',1.8)
  o+=p('M-6,-4Q0,-9 6,-4Q0,0 -6,-4Z','#7a2740',1.8)+p('M0,-9C-4,-12 -11,-10 -14,-6C-9,-5 -4,-5 0,-8C4,-5 9,-5 14,-6C11,-10 4,-12 0,-9Z','#4a3240',1.8)
  return g(31,392,.86,o)

def cat():
  F='#e39a4d'; D='#b96a2e'
  o=limb('M-24,-20C-38,-24 -40,-40 -30,-46',F,5.5)
  o+=limb('M-16,-14L-26,-8L-31,-1',D,5)+limb('M14,-14L24,-9L31,-4',D,5)
  o+=p('M-26,-20C-26,-32 -8,-31 6,-30C18,-31 24,-24 20,-16C10,-9 -14,-8 -24,-12Z',F,2.6)+p('M-14,-30v8M-6,-30.500v8M2,-30v8',w=2.8,s=D)
  o+=limb('M-18,-13L-14,-6L-18,0',F,5.2)+limb('M12,-13L14,-6L20,0',F,5.2)
  o+=p('M8,-40L8,-56L18,-49H26L36,-56L36,-40C37,-29 30,-26 22,-26C14,-26 7,-30 8,-40Z',F,2.6)+f('M11,-46v-5l4,3ZM33,-46v-5l-4,3Z','#f5b9a8')
  o+=p('M19,-48v4M22,-48.500v5M25,-48v4',w=2,s=D)+p('M13,-39q3,-4 6,0M26,-39q3,-4 6,0',w=2.2)+f('M20,-35h5l-2.500,3Z','#7a2740')+p('M9,-35l-7,-1M9,-32l-6,2',w=1.3)
  o+=p('M8,-33q-3,-1 -3,2M37,-33q3,-1 2,2',w=1.8)
  # sardine across the mouth
  o+=g(23,-28,1.05,p('M-15,0C-8,-7 6,-7 13,0L20,-6V6L13,0C6,7 -8,7 -15,0Z','#a9c4d6',2.2)+f('M-13,-1C-7,-6 5,-6 11,-1Z','#5f8fb3')+c(-9,-1,1.4,I,0),1,-6)
  return g(92,447,.82,o)

def lights():
  # garlands: paper pennants and lanterns between the houses
  o=''; cols=['#e8b34a','#df7296','#69b89c','#7f9bdc','#ec8b62','#f0dcc6']
  def rope(x0,y0,x1,y1,sag,n,big,off=0):
    q=''; pt=lambda t:(x0+(x1-x0)*t,y0+(y1-y0)*t+4*sag*t*(1-t))
    q+=p(f'M{x0},{y0}Q{(x0+x1)/2},{(y0+y1)/2+2*sag} {x1},{y1}',w=2)
    for i in range(1,n):
      x,y=pt(i/n); k=cols[(i+off)%6]; z=big
      if i%4==2: q+=g(round(x,1),round(y,1),z,p('M0,0V3',w=2)+p('M-4,3H4C12,8 12,18 4,23H-4C-12,18 -12,8 -4,3Z',k,2)+p('M-9,9H9M-9,17H9',w=1.3,x=' stroke-opacity=".6"')+p('M0,23v6M-3,23v5M3,23v5',w=1.6,s=k))
      else: q+=g(round(x,1),round(y,1),z,p('M-7,0H7V14L3.500,10L0,15L-3.500,10L-7,14Z',k,2)+c(0,6,2,'#4a3a74',0))
    return q
  o+=p('M272,275Q366,289 458,274',w=1.7)
  return o+rope(130,96,458,104,24,17,.95)+rope(278,206,458,196,14,10,.85,2)

def wash():
  # laundry with silly socks across house B
  o=p('M128,216Q205,236 276,212',w=2.2)
  y=lambda x:216+(212-216)*((x-128)/148)+40*((x-128)/148)*(1-(x-128)/148)
  peg=lambda x:r(x-1.5,round(y(x)-4,1),3,7,'#e3c072',1.2)
  def sock(x,k1,k2,L,extra=''):
    b=p(f'M-6,0H6V{L}Q8,{L+4} 14,{L+5}Q18,{L+12} 11,{L+13}H0Q-7,{L+12} -6,{L+4}Z',k1,2.2)
    n=6
    while n<L: b+=p(f'M-5,{n}H5',w=3.4,s=k2); n+=8
    return g(x,round(y(x),1),1,b+extra)+peg(x)
  o+=sock(143,'#df7296','#f8e2d2',20)
  o+=sock(168,'#69b89c','#f2c45a',14,f('M9,20.500h1','none')+c(14,24,4,'#f3c6a0',1.8)+p('M14.500,22.500l2,.6',w=1.2))
  # pants with hearts
  Y=round(y(203),1); o+=g(203,Y,1,p('M-15,0H15L17,20H4L0,11L-4,20H-17Z','#f4e8e2',2.3)+''.join(f'<path transform="translate({a} {b})" d="M0,3.500C-5,0 -2.500,-3 0,-.8C2.500,-3 5,0 0,3.500Z" fill="#df5f86"/>' for a,b in((-9,5),(1,4),(10,5),(-11,14),(11,14))))+peg(191)+peg(215)
  o+=sock(234,'#8f86d6','#f8e2d2',34)
  o+=sock(258,'#f2b24a','#6a4a90',12,c(0,17,3,'#fff',1.4)+c(.6,17,1.2,I,0)+p('M7,25q4,-3 7,0',w=1.3))
  return o

def scene():
  C.R.seed(41); old,oshirt=C.NAVY,C.SHIRT
  C.NAVY=(0x8a,0x5f,0x95); C.SHIRT=['#5fa8a0','#f0e4dc','#ffc95a','#7d8fd6','#e58a5c','#9a6fb8']
  h=svg(far())
  h+=svg(g(388,334,.85,p('M-14,0H14L10,7H-10Z','#e9d6d0',2)+p('M0,-2V-24L13,-3Z','#fbe6cf',1.8)+p('M-2,-3V-18L-11,-3Z','#f2b24a',1.6)),'lisboa-boat')
  h+=svg(lower()+houses())
  g0=neighbour(36,250,.6)+neighbour(574,248,.62)
  g1=neighbour(103,250,.56)+neighbour(498,248,.62)
  C.NAVY,C.SHIRT=old,oshirt
  h+=C.layer(g0+cook(),0,0)+C.layer(g1,1,1)
  fr=flowers(16,266,40)+flowers(86,266,34)+flowers(480,264,36,'#7d5a8f')+flowers(556,264,36,'#7d5a8f')
  h+=svg(fr+lights()+grill()+cat()+tram()+gull())
  h+=svg(wash(),'lisboa-wash')
  h+=C.layer(sardine(377,450,.88,0,1,-5)+sardine(436,452,.88,1,1,5),0,1)+C.layer(sardine(406,433,.86,2,-1,0),1,0)
  h+=svg(f'<g transform="translate(47.5 30) scale(.93)">{granny()}</g>'+balcony())
  sm=lambda x,y,s:g(x,y,s,p('M0,0C-8,-8 8,-14 0,-24C-6,-32 6,-36 2,-44',w=5,s='#e9dbe6',x=' stroke-opacity=".6"'))
  h+=svg(sm(18,400,.8)+sm(36,396,.7)+sm(52,402,.75),'lisboa-smoke')
  return h
