from lib import *
I=np.asarray(Image.open(W+'lua.webp').convert('RGB')).astype(float);L=I.mean(2);H,Wd=L.shape
YY,XX=np.mgrid[0:H,0:Wd]
from scipy.optimize import least_squares
# limb of the Earth: strongest outward drop along rays
c0=np.array([1445.,470.]);P=[]
for a in np.arange(150,292,3):
    d=np.array([np.cos(np.radians(a)),np.sin(np.radians(a))]);r=np.arange(220,330,.5)
    v=nd.map_coordinates(nd.gaussian_filter(I[...,2],1.2),[c0[1]+r*d[1],c0[0]+r*d[0]],order=1)
    k=np.argmin(np.gradient(v));P.append(c0+r[k]*d)
P=np.array(P);q=least_squares(lambda q:np.hypot(P[:,0]-q[0],P[:,1]-q[1])-q[2],(1445,470,280),loss='soft_l1',f_scale=2).x
cx,cy,R=q;print('earth',q.round(1),'res',np.abs(np.hypot(P[:,0]-cx,P[:,1]-cy)-R).round(1)[::4])
def put(name,rgb,a,x0,y0,q=60,aq=90,sc=1):
    ys,xs=np.where(a>.008);b=(max(xs.min()-2,0),max(ys.min()-2,0),min(xs.max()+3,a.shape[1]),min(ys.max()+3,a.shape[0]))
    aa=a[b[1]:b[3],b[0]:b[2]];rr=rgb if np.ndim(rgb)==1 else rgb[b[1]:b[3],b[0]:b[2]]
    if sc!=1:aa=nd.zoom(aa,sc,order=1)
    saveA(rr,aa,name,q,aq);print('  top: %.2f%%;\n  left: %.2f%%;\n  width: %.2f%%;\n  height: %.2f%%;'%((b[1]+y0)/15.26,(b[0]+x0)/20.48,(b[2]-b[0])/20.48,(b[3]-b[1])/15.26))
# stars of the picture, brightened
bg=nd.gaussian_filter(L,6);pk=(L==nd.maximum_filter(L,9))&(L-bg>34)
ground=np.interp(np.arange(Wd),[0,120,260,420,600,740,960,1100,1240,1420,1600,1760,1940,2048],[505,520,555,555,580,580,640,625,605,520,440,450,375,385])
earth=np.hypot(XX-cx,YY-cy)<R+10
pk&=(YY<ground[None,:]-22)&~earth&(YY>6)
S=[(x,y,L[y,x]-bg[y,x]) for y,x in np.argwhere(pk)];S.sort(key=lambda s:-s[2]);print(len(S),'stars')
rng=np.random.default_rng(6)
Z=[(0,.40),(.18,.60),(.33,.72),(.55,1.)]
used=set()
for g,(lo,hi) in enumerate(Z):
    a=np.zeros((640,Wd));n=0
    cand=[s for s in S if lo*Wd<=s[0]<hi*Wd and (s[0],s[1]) not in used];pick=cand[:8]+[cand[i] for i in rng.permutation(np.arange(8,min(len(cand),70)))[:16]]
    for x,y,v in pick:
        used.add((x,y));w=rng.choice([1.15,1.4,1.7,2.3],p=[.35,.3,.23,.12]);k=np.clip(v/110,.5,1)*(.7+.3*(w>1.5));x0,x1,y0,y1=max(x-16,0),min(x+17,Wd),max(y-16,0),min(y+17,640)
        yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)
        a[y0:y1,x0:x1]=np.maximum(a[y0:y1,x0:x1],k*np.exp(-(d/w)**2)+.26*k*k*np.exp(-(d/(3.2*w))**2))
    put(f'lua-estrelas-{g+1}.webp',(222,234,255),a.clip(0,1),0,0,40,75)
# atmosphere: a soft ring, brightest where the Sun touches it
ox,oy=int(cx-R-70),int(cy-R-70);n=int(2*R+140)
Y,X=np.mgrid[0:n,0:n];dx,dy=X+ox-cx,Y+oy-cy;r=np.hypot(dx,dy)-R;an=np.degrees(np.arctan2(dy,dx))%360
lit=smooth(148,170,an)*(1-smooth(262,318,an))
ring=.85*np.exp(-(r/3.2)**2)+np.where(r>0,.42*np.exp(-r/17),.36*np.exp(r/15))
gr=np.interp(X+ox,np.arange(Wd),ground);lit=lit*smooth(4,26,gr-(Y+oy))
col=np.array([120,190,255.])+(np.array([225,242,255])-[120,190,255.])*np.exp(-(r/5)**2)[...,None]
put('lua-atmosfera.webp',col,(ring*lit).clip(0,1),ox,oy,50,90)
# city lights on the night side
nz=lambda s,k:(lambda z:(z-z.min())/(z.max()-z.min()))(nd.gaussian_filter(np.random.default_rng(k).normal(size=(n,n)),s))
land=smooth(.40,.62,nz(30,14))*smooth(.40,.72,nz(7,8))+.12*smooth(.4,.6,nz(18,3))
rr=np.random.default_rng(12);dots=np.zeros((n,n));m=rr.random((n,n))<.075*land
dots[m]=rr.uniform(.3,1,m.sum())**2
ci=nd.gaussian_filter(dots,.65)*3.0+nd.gaussian_filter(dots,3)*2.2
night=smooth(-10,60,(dx*.80+dy*.35)-24)*smooth(6,40,-r)
top=smooth(6,24,gr-(Y+oy))
put('lua-cidades.webp',(255,200,132),(ci*night*top).clip(0,.95),ox,oy,50,80)
# base windows with a halo and a spill on the ground
x0,y0=1700,620;Y,X=np.mgrid[0:130,0:240];gx,gy=X+x0,Y+y0
a=np.zeros(X.shape)
for wx,wy in ((1832.3,690.5),(1847.6,690),(1861,690.5)):
    a=np.maximum(a,.95*np.exp(-(((gx-wx)/5.2)**2+((gy-wy)/3.8)**2)**1.5))
a=np.maximum(a,.55*np.exp(-(((gx-1847)/46)**2+((gy-691)/24)**2)))
a=np.maximum(a,.40*np.exp(-(((gx-1846)/62)**2+((gy-722)/13)**2)))
put('lua-base.webp',(255,186,108),a*smooth(0,14,X)*smooth(0,14,240-X)*smooth(0,8,Y)*smooth(0,8,130-Y),x0,y0,50,90)
# rover, driving to the left
s=6;Y,X=np.mgrid[0:34*s,0:120*s]/s;rgb=np.zeros(X.shape+(3,));a=np.zeros(X.shape)
def box(x0,y0,x1,y1,c,al=1):
    m=(X>=x0)&(X<x1)&(Y>=y0)&(Y<y1);rgb[m]=c;a[m]=al
beam=.55*np.exp(-(((X-58)/26)**2+((Y-26)/4.2)**2));rgb[:]=(255,226,176);a=beam
def disc(x,y,r,c):
    m=np.hypot(X-x,Y-y)<r;rgb[m]=c;a[m]=1
sh=(np.hypot((X-104)/15,(Y-27.6)/2.2)<1);rgb[sh]=(18,20,26);a[sh]=.7
box(90,17,112,22.5,(150,155,166));box(90,17,112,18.4,(226,230,238));box(93,10.5,101,17.4,(58,64,78));box(93,10.5,101,11.8,(214,220,230))
box(108.5,6,109.3,17,(170,176,186))
for x in (93.5,101.5,109):disc(x,24,3.9,(34,36,44));disc(x,24,1.6,(120,124,134))
g=np.exp(-(np.hypot(X-89,Y-19.5)/3.2)**2);rgb=rgb*(1-g[...,None])+np.array([255,244,214])*g[...,None];a=np.maximum(a,g)
A=a.reshape(34,s,120,s).mean((1,3));C=(rgb*a[...,None]).reshape(34,s,120,s,3).mean((1,3))/np.maximum(A,1e-3)[...,None]
saveA(C,A*smooth(0,20,np.arange(120))[None,:],'lua-rover.webp',85,90)
# glints of dust
for k in (1,2):
    r=np.random.default_rng(30+k);a=np.zeros((330,1300))
    for i in range(17):
        x,y=r.uniform(20,1280),20+290*r.random()**1.3;w=.9+y/330*1.0;yy,xx=np.mgrid[0:330,0:1300]
        d=np.hypot(xx-x,yy-y);a=np.maximum(a,np.exp(-(d/(1.8*w))**2)+.28*np.exp(-(d/(5*w))**2))
    saveA((236,243,255),a,f'lua-brilhos-{k}.webp',40,70)
