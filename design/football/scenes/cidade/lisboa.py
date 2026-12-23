from lib import *
import os
from PIL import ImageDraw
O=load('lisboa'); r,g,b=O[...,0],O[...,1],O[...,2]
def boxedge(bx,s): return smooth(np.minimum(np.minimum(X-bx[0],bx[2]-X if bx[2]<W else 999),np.minimum(Y-bx[1],bx[3]-Y if bx[3]<H else 999)),0,s)
def add(base,light): return np.clip(1-(1-base)*(1-np.clip(light,0,1)),0,1)  # screen: never burns out
warm=np.clip(r-b-.10,0,1)
# ---- reflections on the wet stones: every stone glints on its own
ref=smooth(PY,53.6,55.5)*np.maximum.reduce([
  np.exp(-(np.clip(abs(PX-(88.6+(PY-80)*.03))/6.2,0,4)**2))*smooth(PY,65.5,74),
  np.exp(-(np.clip(abs(PX-66.3)/3.6,0,4)**4))*(1-smooth(PY,70,77)),
  np.exp(-(np.clip(abs(PX-(52.4+(PY-55)*.05))/3.2,0,4)**4))*(1-smooth(PY,78,90)),
  .8*np.exp(-(np.clip(abs(PX-56.4)/1.3,0,4)**4))*(1-smooth(PY,62,70))])
curb=(PY<55+(PX-62.5)*.93*1.0)&(PX>62.5)&(PY<68)&(PX>69); ref=ref*(1-curb)
rl=np.clip(warm*1.1,0,1)*ref
rng=np.random.default_rng(2)
N=512; noise=nd.gaussian_filter(rng.standard_normal((N,N)),(2.0,2.0),mode='wrap'); noise/=noise.std()
dy=np.maximum(Y-780,8); u=(X-1000)/dy*62; v=np.log(dy)*62
n=nd.map_coordinates(noise,[v%N,u%N],order=1,mode='wrap')
share=smooth(n,-.35,.35)
tone=np.array([1,.76,.36],np.float32)
cut=np.clip(rl*1.15,0,.6); Rb=O*(1-cut[...,None]*np.array([.88,1,1]))
bx=(1000,820,2048,1526)
dim=layer(O,Rb)
save(dim,'lisboa-calcada.webp',bx,.62,45,65); B=over(O,dim)
glints=[]
bA=(1560,1000,2048,1526); bB=(1000,820,1460,1260)
for nm,bb in (('perto',bA),('longe',bB)):
    e=boxedge(bb,90 if nm=='perto' else 45)
    for k,s in ((1,share),(2,1-share)):
        gain=(1/(1-cut)-1)*.45+smooth(rl,.02,.35)*s*1.9; T=B+(1-B)*(1-np.exp(-1.25*B*(gain*e)[...,None]*np.array([1.1,.76,.40])))
        L=layer(B,T,3/255); glints.append(L); save(L,f'lisboa-brilho-{nm}-{k}.webp',bb,.55 if nm=='perto' else .7,45,65)
# ---- the street lamp and the wall it lights
lx,ly=1693,266
bl=(1500,60,2048,900); d=np.hypot(X-lx,Y-ly)
wall=np.clip(warm*1.05,0,1)*np.exp(-(np.hypot((X-1800)/330,(Y-300)/420))**2.4)*(PY<53)*smooth(PX,74,78)
wall=wall*(1-np.exp(-(d/52)**4))
wk=np.clip(wall*.6,0,.31); Wd=O*(1-wk[...,None]*np.array([.72,1.08,1.15])); de=layer(O,Wd); save(de,'lisboa-parede.webp',bl,.5,35,50)
B=over(B,de)
halo=.40*np.exp(-(d/36)**2)+.30*np.exp(-(d/85)**2)+.13*np.exp(-(d/190)**2)
e=boxedge(bl,60)
T=add(np.clip(B+(O*(1+.45*wk[...,None]*np.array([1,.55,.2]))-B)*(e*smooth(wk,0,.04))[...,None],0,1),(halo*e)[...,None]*np.array([1,.60,.24]))
lamp=layer(B,T); save(lamp,'lisboa-candeeiro.webp',bl,.5,42,75)
# ---- lamps far down the street
lum=O.max(2); far=((PX>50.8)&(PX<58.5)&(PY>41)&(PY<53.5))
pk=(blur(lum*(r>.75)*(r-b>.12),1.5)); pp=(pk==nd.maximum_filter(pk,17))&(pk>.35)&far
bf=(1000,600,1230,830); h=0
for x,y in ((1072,662),(1165,720),(1059,730),(1052,753),(1125,750),(1109,764),(1093,782),(1146,789),(1150,805)):
    dd=np.hypot(X-x,Y-y); q=1.0 if y<740 else .6; h=h+q*(.7*np.exp(-(dd/6)**2)+.38*np.exp(-(dd/19)**2)+.10*np.exp(-(dd/45)**2))
farl=layer(B,add(B,(np.clip(h,0,.9)*boxedge(bf,20))[...,None]*np.array([1,.68,.32]))); save(farl,'lisboa-fundo.webp',bf,.8,50,80)
# ---- tram: cabin light and headlight
inside=np.zeros((H,W),np.float32)
for x0,y0,x1,y1 in ((1272,580,1326,670),(1334,612,1386,668),(1398,612,1438,668),(1300,506,1405,532)):
    inside=np.maximum(inside,smooth(np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y)),0,5))
bt=(1240,480,1460,700); lit=np.clip((r-.32)*1.2,0,1)*inside
glow=.10*np.exp(-(((X-1350)/75)**2+((Y-625)/48)**2)**1.5)*boxedge(bt,15)
cab=layer(B,B*(1-(.45*np.clip(lit*2,0,1))[...,None]*np.array([.8,.95,1]))); save(cab,'lisboa-cabine.webp',bt,.9,55,75)
hx,hy=1366,734; dd=np.hypot(X-hx,Y-hy); bh=(1180,560,1560,910)
hl=layer(B,add(B,((.75*np.exp(-(dd/19)**2)+.36*np.exp(-(dd/42)**2)+.14*np.exp(-(dd/95)**2))*boxedge(bh,30))[...,None]*np.array([1,.74,.34]))); save(hl,'lisboa-farol.webp',bh,.4,50,85)
# ---- windows somebody comes home to
def poly(p):
    im=Image.new('L',(W*2,H*2)); ImageDraw.Draw(im).polygon([(x*2,y*2) for x,y in p],fill=255); return blur(np.asarray(im.resize((W,H),Image.LANCZOS)).astype(np.float32)/255,.6)
wins=dict(a=[(1612,374),(1632,362),(1632,474),(1612,474)],b=[(1553,416),(1572,404),(1572,506),(1553,506)],c=[(1613,632),(1621,613),(1630,607),(1634,610),(1634,728),(1613,730)])
ws=[]
for k,p in wins.items():
    m=poly(p); med=blur(O,.6); L0=med.mean(2)
    if k=='c': glass=1-smooth(med[...,0]-med[...,2],.09,.17)
    else: glass=smooth(med[...,2]-med[...,0],-.10,.0)*smooth(L0,.12,.26)
    ys=np.array([q[1] for q in p]); t=(Y-ys.min())/(ys.max()-ys.min())
    tx=.8+.35*(L0-blur(L0,8))/.2
    col=np.array([1,.62,.26])*((1.0-.28*t)*np.clip(tx,.6,1.15))[...,None]
    T=B*(1-(m*glass*.9)[...,None])+np.clip(col,0,1)*(m*glass*.9)[...,None]
    cx,cy=np.mean(p,0); ha=.16*np.exp(-(((X-cx)/26)**2+((Y-cy)/75)**2))
    bw=(int(cx-55),int(ys.min()-70),int(cx+55),int(ys.max()+70)); T=add(T,(ha*boxedge(bw,20))[...,None]*np.array([1,.66,.3]))
    L=layer(B,T); ws.append(L); save(L,f'lisboa-janela-{k}.webp',bw,1,55,80)
# ---- mist
def cloud(seed,w,h,name):
    q=np.random.default_rng(seed); z=0
    for s,k in ((26,1),(12,.55),(6,.3),(3,.14)): c=nd.gaussian_filter(q.standard_normal((h,w)),(s*.5,s)); z=z+k*c/c.std()
    z=(z-z.min())/(z.max()-z.min()); yy,xx=np.mgrid[0:h,0:w]; e=np.clip(1-np.hypot((xx-w/2)/(w/2),(yy-h/2)/(h/2)),0,1)
    a=smooth(z,.25,.8)*smooth(e,0,.6); im=np.dstack([np.full((h,w),v) for v in (.80,.76,.80)]+[a]); Image.fromarray((im*255).astype(np.uint8),'RGBA').save(PUB+name,quality=30,alpha_quality=70,method=6); print(name,os.path.getsize(PUB+name))
cloud(9,360,110,'lisboa-nevoa.webp')
A=B
for L in (glints[0],glints[2],lamp,farl,cab,hl,ws[0]): A=over(A,L)
C=B
for L in (glints[1],glints[3],ws[1],ws[2]): C=over(C,L,.9)
show(np.concatenate([z[100:,1000:] for z in (O,B,A,C)],1)[::1],'out/L-parts.png')
