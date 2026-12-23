# textures drawn with PIL: whiteboard, labels
from PIL import Image,ImageDraw,ImageFont
import math,random
D='bg/raman_img/'
F=lambda s,b=0,i=0:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf'%('Bold' if b else 'MediumItalic' if i else 'Medium'),s)
DJ=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
def board():
  W,H=1500,1300; im=Image.new('RGB',(W,H),'#dfe6ea'); d=ImageDraw.Draw(im); K='#20303f'; B='#1d4fa0'; G='#0a8a3a'; R='#b8322a'
  R_=random.Random(3)
  for _ in range(60):
    x,y=R_.randint(0,W),R_.randint(0,H); d.line((x,y,x+R_.randint(80,260),y+R_.randint(-30,30)),fill='#d6dfe5',width=26)
  def ln(x0,y0,x1,y1,c,w=9,dash=0):
    n=max(2,int(math.hypot(x1-x0,y1-y0)/14)); pts=[(x0+(x1-x0)*i/n+R_.uniform(-1.3,1.3),y0+(y1-y0)*i/n+R_.uniform(-1.3,1.3)) for i in range(n+1)]
    for i in range(n):
      if not dash or i%3!=2: d.line(pts[i]+pts[i+1],fill=c,width=w,joint='curve')
  def arr(x,y0,y1,c,w=12):
    s=1 if y1>y0 else -1; ln(x,y0,x,y1-s*20,c,w); d.polygon([(x,y1),(x-21,y1-s*46),(x+21,y1-s*46)],fill=c)
  v0,v1,vv,va=960,800,330,170      # va-v1 = vv-v0 = h nu0
  ln(120,v0,1290,v0,K,12); ln(120,v1,1290,v1,K,12); ln(170,vv,790,vv,K,8,1); ln(910,va,1260,va,K,8,1)
  d.text((1312,v0-42),'v = 0',font=F(62,0,1),fill=K); d.text((1312,v1-42),'v = 1',font=F(62,0,1),fill=K)
  arr(230,v0,vv,G); arr(320,vv,v0,G)
  arr(600,v0,vv,G); arr(690,vv,v1,R)
  arr(1010,v1,va,G); arr(1110,va,v0,B)
  for x,t,c in((275,'Rayleigh',G),(645,'Stokes',R),(1075,'anti-Stokes',B)): d.text((x,v0+60),t,font=F(68,1),fill=c,anchor='mm')
  d.text((480,vv-50),'nível virtual',font=F(62,0,1),fill=K,anchor='mm')
  y=1165; d.text((250,y),'Δν̃ =',font=DJ(92),fill=K,anchor='lm')
  def frac(x,b):
    d.text((x,y-54),'1',font=F(86),fill=K,anchor='mm'); ln(x-62,y+4,x+62,y+4,K,9); d.text((x-14,y+60),'λ',font=DJ(86),fill=K,anchor='mm'); d.text((x+32,y+84),b,font=F(52),fill=K,anchor='mm')
  frac(640,'0'); ln(745,y+4,815,y+4,K,10); frac(920,'1'); im.save(D+'board.png')
def tri(d,cx,top,s,K='#14120d',Y='#f2c811'):
  h=s*.88; d.polygon([(cx,top),(cx+s/2,top+h),(cx-s/2,top+h)],fill=K); d.polygon([(cx,top+s*.105),(cx+s*.405,top+h-s*.052),(cx-s*.405,top+h-s*.052)],fill=Y)
  x,y=cx-s*.06,top+h*.66
  for k in range(16):
    a=k*math.pi/8; r=s*(.145 if k%2 else .185); d.line((x,y,x+r*math.cos(a),y+r*math.sin(a)),fill=K,width=max(2,int(s*.014)))
  d.line((x,y,cx+s*.26,y),fill=K,width=max(3,int(s*.022))); d.ellipse((x-s*.055,y-s*.055,x+s*.055,y+s*.055),fill=K)
def sign():
  im=Image.new('RGB',(1500,620),'#f2c811'); d=ImageDraw.Draw(im); tri(d,300,60,560); K='#14120d'
  d.text((620,150),'RADIAÇÃO LASER',font=F(92,1),fill=K,anchor='lm')
  for i,t in enumerate(('532 nm · Classe 3B','Evitar a exposição','ao feixe')): d.text((620,290+i*105),t,font=F(76),fill=K,anchor='lm')
  im.save(D+'sign.png')
def ap():
  im=Image.new('RGB',(1300,420),'#c9cbc3'); d=ImageDraw.Draw(im); K='#14120d'
  d.rectangle((40,120,850,320),fill=K); d.rectangle((52,132,838,308),fill='#f2c811'); d.text((445,220),'SAÍDA DO LASER',font=F(88,1),fill=K,anchor='mm'); tri(d,1070,50,360); im.save(D+'ap.png')
def name():
  im=Image.new('RGBA',(760,150),(42,49,64,0)); ImageDraw.Draw(im).text((20,75),'LabRAM',font=F(130),fill='#2a3140',anchor='lm'); im.save(D+'name.png')
board();sign();ap();name()
