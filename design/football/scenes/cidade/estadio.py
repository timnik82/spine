from lib import *
import os
O=load('estadio'); lum=O.max(2)
rng=np.random.default_rng(3)
# ---- phone lights in the stands
op=np.dstack([nd.grey_opening(O[...,i],size=(9,9)) for i in range(3)]); op=blur(op,1.5)
res=O.min(2)-op.min(2); op=np.dstack([nd.median_filter(O[...,i],size=(15,15)) for i in range(3)])
stand=(PX>44)&(PY>np.maximum(22,43-(PX-53)*.45))&(PY<54.3)&(PY>54-(PX-42)*1.1)
goal=(PX>75)&(PX<96.2)&(PY>37.5+0*(PX))&(PY<61); goal|=(PX>95.6)&(PX<98.5)&(PY>31)
zone=stand&~goal
pk=(res==nd.maximum_filter(res,9))&(res>.27)&zone
ys,xs=np.nonzero(pk); n=len(xs); print(n,'phones')
grp=rng.integers(0,4,n)  # 0 stays as it is
dist=np.full((H,W),1e9,np.float32); own=np.full((H,W),-1)
for k,(y,x) in enumerate(zip(ys,xs)):
    s=np.s_[max(0,y-9):y+10,max(0,x-9):x+10]; d=np.hypot(X[s]-x,Y[s]-y); m=d<dist[s]; dist[s]=np.where(m,d,dist[s]); own[s]=np.where(m,k,own[s])
g=np.where(own>=0,grp[np.maximum(own,0)],0)
w=1-smooth(dist,3,5.5)
D=O*(1-(w*(g>0))[...,None])+op*(w*(g>0))[...,None]; D=np.minimum(O,D)
box=(870,330,2048,840)
off=layer(O,D); save(off,'estadio-apagado.webp',box,.8,40,60)
B=over(O,off); lit=[]
for k in (1,2,3):
    amp=np.clip(lum[ys,xs]*rng.uniform(.75,1.25,n),.4,1.1); a=np.zeros((H,W),np.float32)
    for y,x,q in zip(ys[grp==k],xs[grp==k],amp[grp==k]):
        s=np.s_[max(0,y-14):y+15,max(0,x-14):x+15]; d=np.hypot(X[s]-x,Y[s]-y)
        a[s]=np.maximum(a[s],np.clip(q*(np.exp(-(d/2.1)**2)+.07*np.exp(-(d/6)**2)),0,1))
    L=np.dstack([np.broadcast_to(np.array([.93,.96,1],np.float32),O.shape),a]); lit.append(L); save(L,f'estadio-luzes-{k}.webp',box,.8,20,70)
# ---- floodlights: their own glare and beams, again
sm=blur(O,7)
def glare(c,name,b,k):
    x0,y0,x1,y1=[v*s/100 for v,s in zip(c,(W,H,W,H))]
    m=np.exp(-(np.clip(np.hypot((X-(x0+x1)/2)/((x1-x0)/2),(Y-(y0+y1)/2)/((y1-y0)/2)),0,3)**3))
    edge=smooth(np.minimum(np.minimum(X-b[0],b[2]-X if b[2]<W else 999),np.minimum(Y-b[1],b[3]-Y)),0,60)
    a=np.clip(sm.mean(2)-.16,0,None)*k*m*edge; a=blur(.5*(1-np.exp(-a/.5)),4)
    L=np.dstack([np.broadcast_to(np.array([.87,.94,1],np.float32),O.shape),a]); save(L,name,b,.3,50,85); return L
g1=glare((75,4,103,36),'estadio-farol-1.webp',(1430,60,2048,620),1.35)
g2=glare((55,23,72,44),'estadio-farol-2.webp',(1080,330,1500,700),1.3)
# ---- the net: strands lifted off a background without them
nb=np.dstack([nd.grey_opening(O[...,i],size=(8,8)) for i in range(3)]); nb=blur(nb,2.2)
nb=np.minimum(nb,O)
# the mouth of the goal, from post to post: the crossbar above, the ground bar below
t=(Y-690)/(870-690); xl=1557.; xr=np.where(Y<680,1784,1781.5+np.clip(t,0,1)*5)
top=np.interp(X,[1557,1640,1700,1760,1784],[617,636,656,671,677]); bot=np.interp(X,[1557,1566,1786],[889,903.5,916.5])
def soft(d,w): return smooth(d,0,w)
win=soft(X-xl,2.5)*soft(xr-X,2.5)*soft(Y-top,3)*soft(bot-Y,3)
# strands are the long thin bright lines; the crowd's specks and the grass stay behind
br=np.clip(O.max(2)-nd.grey_opening(O.max(2),size=(9,9)),0,1)
ln=np.maximum.reduce([nd.grey_opening(br,footprint=np.array(f)) for f in (np.ones((9,1)),np.ones((1,9)),np.eye(5),np.eye(5)[::-1])]+[nd.grey_opening(br,size=(5,2)),nd.grey_opening(br,size=(2,5))])
hit=nd.binary_dilation(nd.binary_opening(ln>.10,np.ones((2,2)))|(ln>.2),np.ones((3,3)))
lab,k=nd.label(hit); big=np.bincount(lab.ravel()); hit&=big[lab]>150
hit=nd.binary_dilation(hit,np.ones((3,3))); fm=blur(hit.astype(np.float32),.8); w0=(~hit).astype(np.float32); w0*=(Y>top-2)&(Y<bot+2)&(X>xl-1)&(X<xr+1)
fill=blur(O*w0[...,None],25)/np.maximum(blur(w0,25),1e-4)[...,None]
for q in (12,6,3,1.8):
    c=np.clip(blur(w0,q)*12,0,1)[...,None]; fill=fill*(1-c)+blur(O*w0[...,None],q)/np.maximum(blur(w0,q),1e-4)[...,None]*c
fill=np.minimum(fill,O+.05)
nb=O*(1-smooth(fm,.02,.3))[...,None]+fill*smooth(fm,.02,.3)[...,None]
S=layer(nb,O); S[...,3]=np.where(S[...,3]<.06,0,S[...,3])
clean=np.dstack([nb,np.ones((H,W),np.float32)])
S[...,3]*=win; clean[...,3]*=win
nbx=(1554,612,1790,922)
save(clean,'estadio-rede-fundo.webp',nbx,1,60,80)
# two halves that stretch from their own post and meet between two strands
M=1674
save(S,'estadio-rede-1.webp',(1554,612,M,922),1,45,70); save(S,'estadio-rede-2.webp',(M,612,1790,922),1,45,70)
# ---- mist
def cloud(seed,w,h,name):
    r=np.random.default_rng(seed); z=0
    for s,k in ((26,1),(12,.55),(6,.3),(3,.14)): q=nd.gaussian_filter(r.standard_normal((h,w)),(s*.55,s)); z=z+k*q/q.std()
    z=(z-z.min())/(z.max()-z.min()); yy,xx=np.mgrid[0:h,0:w]; e=np.clip(1-np.hypot((xx-w/2)/(w/2),(yy-h/2)/(h/2)),0,1)
    a=smooth(z,.32,.85)*smooth(e,0,.6)
    im=np.dstack([np.full((h,w),v) for v in (.80,.87,.95)]+[a]); Image.fromarray((im*255).astype(np.uint8),'RGBA').save(PUB+name,quality=30,alpha_quality=70,method=6); print(name,os.path.getsize(PUB+name))
cloud(5,360,130,'estadio-nevoa.webp')
# ---- drizzle caught by the light
w,h=360,420; a=np.zeros((h,w),np.float32); yy,xx=np.mgrid[0:h,0:w]; r=np.random.default_rng(12)
for i in range(46):
    x,y,l=r.uniform(15,w-15),r.uniform(25,h-25),r.uniform(7,15); c,s=np.cos(1.4),np.sin(1.4)
    u=(xx-x)*c*-1+(yy-y)*s; v=(xx-x)*s+(yy-y)*c
    a=np.maximum(a,r.uniform(.35,.9)*np.exp(-(u/l)**2-(v/.95)**2))
e=np.clip(1-np.hypot((xx-w/2)/(w/2),(yy-h/2)/(h/2)),0,1); a*=smooth(e,0,.35)
im=np.dstack([np.full((h,w),v) for v in (.9,.95,1)]+[a]); Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8),'RGBA').save(PUB+'estadio-chuvisco.webp',quality=20,alpha_quality=75,method=6); print('chuvisco',os.path.getsize(PUB+'estadio-chuvisco.webp'))
R=over(over(over(over(over(B,lit[0]),lit[1]),lit[2]),g1),g2)

import importlib
def rd(n): return np.asarray(Image.open(PUB+n).convert('RGBA')).astype(np.float32)/255
bgc=np.asarray(Image.open(PUB+'estadio-rede-fundo.webp').convert('RGBA').resize((236,310),Image.BICUBIC)).astype(np.float32)/255
c=O[612:922,1554:1790]; c1=over(c,bgc); st=np.concatenate([rd('estadio-rede-1.webp'),rd('estadio-rede-2.webp')],1); show(np.concatenate([c,c1,over(c1,st)],1).repeat(3,0).repeat(3,1),'out/net.png')
