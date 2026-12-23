from lib import *
O=load('aurora')
# ---- the light of the aurora: green in excess of the night sky
filled=np.dstack([nd.grey_closing(O[...,i],size=(9,9)) for i in range(3)])  # ropes gone
filled=np.dstack([nd.grey_opening(filled[...,i],size=(7,7)) for i in range(3)])  # stars gone
F=blur(filled,3)
e=F[...,1]-(.35*F[...,0]+.65*F[...,2])
sky=smooth(PX,24,29)*(1-smooth(PX,84,89))*(1-smooth(PY,30,36))
e=np.clip(e-.012,0,None)*sky
# solid masts leave gaps: fill from the sides
mast=((abs(PX-68.5)<1)&(PY>11))|((abs(PX-75)<1)&(PY>7))|((abs(PX-81.1)<.9)&(PY>10))
yard=(PX>64)&(PX<72.8)&(abs(PY-20.6)<1.1)
bad=mast|yard
w=(~bad).astype(np.float32); e=np.where(bad,blur(e*w,14)/np.maximum(blur(w,14),1e-3),e)
e=blur(e,2.5); print('e max',e.max())
show(e*3,'out/A-e.png')
tint=np.array([.55,1.05,.62],np.float32)
# the still picture keeps 40 % of it
D=np.clip(O-(e*1.15)[...,None]*np.dstack([.55+.5*smooth(e,.05,.15),np.full_like(e,1.05),np.full_like(e,.62)])*np.minimum(1,O/np.maximum(F,.02)),0,1)
Dl=layer(O,D); 
save(Dl,'aurora-ceu.webp',(500,0,1810,550),.5,60,100)
# ---- ropes and masts, once more, in front of the moving curtains
rope=np.clip(1-O.max(2)/np.maximum(blur(filled,1).max(2),.02),0,1)
solid=((abs(PX-68.5)<.45)&(PY>12))|((abs(PX-75)<.45)&(PY>8))|((abs(PX-81.1)<.35)&(PY>11))
rope=np.maximum(smooth(rope,.10,.38),blur((solid&(O.max(2)<.30)).astype(np.float32),.7))
rb=(1290,60,1800,470); rope*=(1-smooth(PY,19.5,23.5))*(1-smooth(PX,81.8,82.6))
print('rope',rope.max(),rope.mean()); save(np.dstack([O,rope]).astype(np.float32),'aurora-cordame.webp',rb,1,45,70)
# ---- moving curtains: the same light, combed into rays
rng=np.random.default_rng(4)
def rays(seed,scales):
    r=np.random.default_rng(seed); u=X+.22*Y+500; out=0
    n=np.zeros(4096)
    for s,k in scales:
        z=nd.gaussian_filter1d(r.standard_normal(4096),s,mode='wrap'); n+=k*z/z.std()
    n=(n-n.min())/(n.max()-n.min()); return n[np.clip(u,0,4095).astype(int)]
# light drawn upwards along the rays
up=e.copy()
for i,k in ((40,.8),(80,.62),(130,.42)):
    s=np.roll(e,(-i,int(i*.22)),(0,1)); s[-i:]=0; up=np.maximum(up,s*k)
up=blur(up,4)
def curtain(seed,win,gain):
    r=smooth(rays(seed,[(34,1),(13,.55),(5,.22)]),.3,.72)
    L=up*(.12+1.25*r)*win*gain
    a=np.clip(L*1.25,0,.8)
    hot=smooth(L,.15,.6)[...,None]
    C=np.array([.42,.98,.56])*(1-hot)+np.array([.74,1,.72])*hot
    return np.dstack([np.broadcast_to(C,O.shape),a]).astype(np.float32)
left=1-smooth(PX,46,56); right=1-left
out=[]
for n,s,win,box in (('1',11,left,(480,0,1160,560)),('2',23,left,(480,0,1160,560)),('3',35,right,(930,0,1840,440)),('4',47,right,(930,0,1840,440))):
    L=curtain(s,win,2.3); out.append(L); save(L,f'aurora-cortina-{n}.webp',box,.36,62,100)
B=over(O,Dl)
show(np.concatenate([x[:560,480:1840] for x in (O,B,over(over(B,out[0]),out[2]),over(over(B,out[1]),out[3]))],0),'out/A-parts.png')
# ---- lanterns: the warm light on masts, deck and snow
warm=np.clip(O[...,0]-O[...,2]*.95-.02,0,1)
ship=smooth(PX,60,61.5)*(1-smooth(PX,87.5,89))*smooth(PY,24,26)*(1-smooth(PY,54.2,55))
snow=smooth(PX,56,64)*(1-smooth(PX,94,99.5))*smooth(PY,51.6,53)*(1-smooth(PY,58,61))
snow*=1-ship*smooth(warm,.0,.0001)*(PY<53.8)
wl=np.array([1,.68,.28],np.float32)
core=O.min(2) # white hearts of the lamps
def sub(g,k,t): return np.clip(O-g[...,None]*k*t,0,1)
Ds=sub(warm*ship,.5,wl); Ds=np.clip(Ds-(warm*snow)[...,None]*.55*np.array([1,.75,.45]),0,1)
Dsl=layer(O,Ds); save(Dsl,'aurora-navio.webp',(1180,380,2040,930),.75,55,60)
B2=over(O,Dsl)
lamps=dict(a=[(1425,524,1.)],b=[(1553,440,1.)],c=[(1333,747,.6),(1428,755,.8),(1544,742,.9),(1636,708,.8),(1709,717,.95)])
near={}
def reach(l,r): 
    m=0
    for x,y,k in l: m=m+k*np.exp(-(((X-x)**2+(Y-y)**2)/(2*r*r)))
    return m
ra,rb,rc=(reach(lamps[k],r) for k,r in (('a',105),('b',105),('c',75)))
tot=ra+rb+rc+1e-4
for n,r,l,box in (('a',ra,lamps['a'],(1230,370,1620,740)),('b',rb,lamps['b'],(1390,270,1730,720)),('c',rc,lamps['c'],(1240,600,1810,850))):
    sh=r/tot
    T=B2+(warm*ship*sh)[...,None]*.78*wl
    for x,y,k in l:
        d=np.hypot(X-x,Y-y); T=T+(k*(.42*np.exp(-(d/17)**2)+(.20*np.exp(-(d/46)**2)+(.05 if n!="c" else 0)*np.exp(-(d/110)**2))*(1-.85*smooth(Y,y+8,y+34))))[...,None]*np.array([1,.66,.27])
    # fade to nothing at the box border
    x0,y0,x1,y1=box; edge=smooth(np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y)),0,40)
    T=B2+(T-B2)*edge[...,None]
    L=layer(B2,np.clip(T,0,1)); save(L,f'aurora-luz-{n}.webp',box,.62,55,78); near[n]=L
pool=np.exp(-(((PX-76)/13)**2+((PY-55.6)/2.1)**2))
T=B2+(warm*snow)[...,None]*.95*np.array([1,.75,.45])+(pool*.10*(1-ship)*smooth(PY,52.8,54))[...,None]*np.array([1,.7,.36])
Ls=layer(B2,np.clip(T,0,1)); save(Ls,'aurora-luz-neve.webp',(1120,780,2048,940),.55,60,85)
R=B2
for L in (*near.values(),Ls): R=over(R,L)
show(np.concatenate([z[260:950,1150:2048] for z in (O,B2,R)],1),'out/A-ship.png')
# ---- stars, in two groups that twinkle in turn
g=O.max(2)-nd.grey_opening(O.max(2),size=(7,7))
zone=(PX>4)&(PX<63)&(PY<27)&(up<.09)
pk=(g==nd.maximum_filter(g,15))&(g>.13)&zone
pts=sorted(((g[y,x],x,y) for y,x in zip(*np.nonzero(pk))),reverse=True)[:34]; print(len(pts),'stars')
for n in (1,2):
    a=np.zeros((H,W),np.float32)
    for k,(s,x,y) in enumerate(pts):
        if k%2==n%2:
            d=np.hypot(X-x,Y-y); a=np.maximum(a,np.clip(.95*np.exp(-(d/2.3)**2)+.3*np.exp(-(d/6.5)**2),0,1)*(.75+.25*s/pts[0][0]))
    L=np.dstack([np.broadcast_to(np.array([.88,.94,1],np.float32),O.shape),a]); save(L,f'aurora-estrelas-{n}.webp',(60,0,1300,420),.75,40,80)
# ---- snowflakes: one handful, reused at different sizes
r=np.random.default_rng(8); N=440; yy,xx=np.mgrid[0:N,0:N]; a=np.zeros((N,N),np.float32)
for i in range(17):
    x,y=r.uniform(20,N-20,2); s=r.choice([1.8,2.4,3.1,4.2],p=[.35,.3,.25,.1]); d=np.hypot(xx-x,yy-y)
    a=np.maximum(a,(1/(1+np.exp((d-s)/(s*.28))))*r.uniform(.55,.95)*min(1,3.6/s))
im=np.dstack([np.full((N,N),.9),np.full((N,N),.95),np.ones((N,N)),a]); 
import os
Image.fromarray((im*255).astype(np.uint8),'RGBA').save(PUB+'aurora-neve.webp',quality=40,alpha_quality=80,method=6); print(os.path.getsize(PUB+'aurora-neve.webp'))
