import numpy as np, sys
from PIL import Image
from scipy import ndimage as N
P='/home/user/spine/public/worlds/';S='/tmp/claude-0/s/989853249996/scratchpad/scene-selva/'
im=np.asarray(Image.open(P+'selva.webp').convert('RGB')).astype(float);H0,W0=im.shape[:2]
lum=lambda a:a@np.array([.3,.59,.11])
def sm(x,a,b):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def save(rgb,a,box,name,q=72,scale=1,aq=70):
    x0,y0,x1,y1=box;o=np.dstack([np.clip(rgb,0,255),np.clip(a,0,1)*255]).round().astype(np.uint8)
    o=Image.fromarray(o,'RGBA')
    if scale!=1:o=o.resize((round(o.width*scale),round(o.height*scale)),Image.LANCZOS)
    o.save(P+name,quality=q,method=6,alpha_quality=aq);import os
    print(name,o.size,os.path.getsize(P+name),'left %.2f top %.2f width %.2f height %.2f'%(x0/W0*100,y0/H0*100,(x1-x0)/W0*100,(y1-y0)/H0*100))
px=lambda x:int(round(x/100*W0));py=lambda y:int(round(y/100*H0))
# --- the vine hanging in front of the fall
L=lum(im)
vx0,vx1,vy0,vy1=px(68.9),px(71.3),py(11.6),py(47)
reg=L[vy0-30:vy1+30,vx0-40:vx1+40]
clo=N.grey_closing(N.gaussian_filter(reg,(2,.6)),size=(1,27));clo=N.gaussian_filter(clo,(5,5))
drop=N.gaussian_filter(np.clip(clo-reg,0,None),(3,.45))
yq=(np.arange(reg.shape[0])[:,None]+vy0-30)/H0*100;lo=.3-.12*sm(yq,37,41);va=sm(drop/np.maximum(clo-28,18),0,1)*0+np.clip((drop/np.maximum(clo-28,18)-lo)/.38,0,1);va=va*va*(3-2*va)
m=np.zeros_like(reg);m[30:-30,40:-40]=1;m=N.gaussian_filter(m,(5,3))*1.0
va*=np.clip(m*1.3-.1,0,1);full=np.zeros((H0,W0));full[vy0-30:vy1+30,vx0-40:vx1+40]=va;xs=np.arange(reg.shape[1])[None]+vx0-40;ys_=(np.arange(reg.shape[0])[:,None]+vy0-30)/H0*100;kn=.17*sm(ys_,25,25.8)*(1-sm(ys_,30.5,31.5));va*=1-sm(xs/W0*100+kn,70.3+.35*sm(ys_,40,43),70.45+.4*sm(ys_,40,43))
lab,n=N.label(va>.3);sz=N.sum(va>.3,lab,range(1,n+1));keep=np.isin(lab,1+np.where((sz>150)|((sz>25)&(np.array(N.center_of_mass(va>.3,lab,range(1,n+1)))[:,0]+vy0-30>.40*H0)))[0]);va*=N.binary_dilation(keep,iterations=2)
big=np.zeros((H0,W0));big[vy0-30:vy1+30,vx0-40:vx1+40]=va
vf=sm(np.arange(H0)/H0*100,12.6,14.2)[:,None];hole=N.binary_dilation(big>.08,iterations=3)&(vf>.4);big=big*sm(np.arange(H0)/H0*100,11.8,13.2)[:,None]
clean=im.copy()
for c in range(3):
    w=(~hole).astype(float);num=N.gaussian_filter(im[...,c]*w,(5,9));den=N.gaussian_filter(w,(5,9))+1e-6
    clean[...,c]=np.where(hole,num/den,im[...,c])
ff=N.gaussian_filter(hole.astype(float),1.2)[...,None];clean=clean*ff+im*(1-ff)
vb=(vx0-6,vy0,vx1+6,vy1+8);sl=np.s_[vb[1]:vb[3],vb[0]:vb[2]]
dark=im.copy()
idx=N.distance_transform_edt(big<.8,return_distances=False,return_indices=True)
dark=im[idx[0],idx[1]]
top=np.ones_like(big)
gk=N.gaussian_filter((big>.8).astype(float),4)+1e-4
soft=np.dstack([N.gaussian_filter(im[...,c]*(big>.8),4)/gk for c in range(3)]);leaf=(im[...,1]-im[...,2]>38)&(big>.4)
lf=N.gaussian_filter(leaf.astype(float),1.2)[...,None];dark=np.where(gk[...,None]>.01,soft*.55,dark*.75)*(1-lf)+im*lf
save(dark[sl],big[sl],vb,'selva-liana.webp',74,1,92)
# --- rectified fall, the same geometry as .fb-selva-fall in the css
s,th=1.85,np.radians(60);x0,y0=70.0/100*W0,17.5/100*H0;Hs=.465*H0;HH=Hs/(np.cos(th)*s);d=HH*np.sin(th)*s/(s-1);WW=.077*W0;tan=-(6.85/100*W0)/Hs
print('css: width %.2f%% height %.2f%% persp %.4f*h skew %.2f'%(6.8,HH/H0*100,d/H0,np.degrees(np.arctan(tan))))
nu,nv=224,800;v,u=np.mgrid[0:nv,0:nu];v=(v+.5)/nv*HH;u=((u+.5)/nu-.5)*WW
k=d/(d-v*np.sin(th));Y=y0+v*np.cos(th)*k;X=x0+u*k+tan*(Y-y0)
strip=np.dstack([N.map_coordinates(clean[...,c],[Y,X],order=1) for c in range(3)])
# water mask in the photo
CL=lum(clean);sat=clean.max(2)-clean.min(2)
gx,gy=np.meshgrid(np.arange(W0),np.arange(H0))
v_=(gy-y0)/(np.cos(th)*d+(gy-y0)*np.sin(th))*d;kk=d/(d-v_*np.sin(th));u_=(gx-x0-tan*(gy-y0))/kk
inq=(gy>=y0)&(gy<=y0+Hs)&(abs(u_)<WW*.5)
wm=sm(N.gaussian_filter(CL-1.2*sat,3),52,100)*(gy<py(63.3))
wm=wm*(1-sm(abs(u_)/WW,.5,.62))*(gy>y0)
lab,n=N.label(wm>.4);sz=N.sum(wm>.4,lab,range(1,n+1));main=lab==(1+np.argmax(sz));wm*=N.gaussian_filter(N.binary_dilation(main,iterations=6).astype(float),2)
vz=(gx>px(68.6))&(gx<px(72.3))&(gy>py(20))&(gy<py(47));wm=np.where(vz,np.maximum(wm,N.grey_closing(wm,size=(61,61))),wm);wm=N.gaussian_filter(np.maximum(wm,N.grey_closing(wm,size=(9,9))),1.5)
tp=np.where((wm>.4).any(0),(wm>.4).argmax(0),H0);tp=N.gaussian_filter1d(N.median_filter(tp,61).astype(float),8)
wm=wm*sm(gy-tp[None],4,120)  # the lip stays as the camera saw it, the water starts to move below it
Image.fromarray((wm*255).astype(np.uint8)).crop((px(54),py(10),px(80),py(68))).save(S+'wm.png')
# --- base: the fall smoothed along its flow
st=np.dstack([N.map_coordinates(clean[...,c],[Y,X],order=1) for c in range(3)]);mw=N.map_coordinates(wm,[Y,X],order=1)+1e-3
bl=np.dstack([N.gaussian_filter(st[...,c]*mw,(55,3))/N.gaussian_filter(mw,(55,3)) for c in range(3)])
iu=(u_/WW+.5)*nu-.5;iv=v_/HH*nv-.5
base=np.dstack([N.map_coordinates(bl[...,c],[np.clip(iv,0,nv-1),np.clip(iu,0,nu-1)],order=1) for c in range(3)])
base=base*.7+clean*.3
wmm=wm[...,None]
patch=clean*(1-wmm)+base*wmm
bb=(px(55.4),py(11.4),px(76),py(64.5));sl=np.s_[bb[1]:bb[3],bb[0]:bb[2]]
pa=np.maximum(N.gaussian_filter(N.binary_dilation(wm>.02,iterations=5).astype(float),3),N.gaussian_filter(N.binary_dilation(hole,iterations=5).astype(float),2.5))
save(patch[sl],pa[sl],bb,'selva-queda.webp',74,.8)
# --- everything the moving water must stay behind
fa=(1-wm)*N.gaussian_filter(N.binary_dilation(inq,iterations=8).astype(float),2)
save(clean[sl],fa[sl],bb,'selva-margem.webp',72,1,80)
# --- streaks, periodic: falling threads and clumps
th_,tw=560,200
def fld(r,sy,sx):
    n=N.gaussian_filter(r.normal(size=(th_,tw)),(sy,sx),mode='wrap');return n/n.std()
def streak(seed,name,g):
    r=np.random.default_rng(seed)
    # threads wander sideways a little, so that they do not look combed
    T=.75*fld(r,13,.7)+.5*fld(r,18,1.6)+.42*fld(r,15,5)
    vv,uu=np.mgrid[0:th_,0:tw];T=N.map_coordinates(T,[vv+7*fld(r,30,7),uu+1.5*fld(r,26,14)],order=1,mode='wrap')
    T=T/T.std()*np.clip(1+.7*fld(r,11,8),.05,2.4)
    e=np.minimum(np.arange(tw)+.5,tw-np.arange(tw)-.5)/tw;T=T*sm(e,0,.12)[None]
    a=np.clip((abs(T)-.25)*g,0,.95);f=sm(T,-.1,.1)[...,None]
    rgb=np.array([238,247,243])*f+np.array([104,128,118])*(1-f);a=a*np.where(T>0,1,.55)
    t2=np.vstack([np.dstack([rgb,a[...,None]])]*2)
    save(t2[...,:3],t2[...,3],(0,0,tw,th_*2),name,24,.8,22)
streak(3,'selva-agua-1.webp',.46);streak(11,'selva-agua-2.webp',.4)
# --- a leaf
h,w=132,72;yy,xx=np.mgrid[-1:1:h*1j,-1:1:w*1j];mid=.12*np.sin(yy*2.2);half=.8*np.clip(1-abs(yy)**2.1,0,1)*(1-.28*yy)
al=sm(half-abs(xx-mid),0,.07);sh=np.where(xx>mid,1.,.72)*(1-.25*abs(np.sin((yy*1.0+abs(xx-mid)*.7)*16))**8);rib=np.exp(-((xx-mid)/.05)**2)*.5
save((np.array([92,122,44])*sh[...,None])+rib[...,None]*np.array([70,70,40]),al,(0,0,w,h),'selva-folha.webp',70,.5)
# --- mist and rays from noise
def cloud(w,h,seed,sx,sy):
    r=np.random.default_rng(seed);a=sum(N.gaussian_filter(r.normal(size=(h,w)),(sy/2**o,sx/2**o))*(sx*sy)**.5/2**o/1.7**o for o in range(4));a=(a-a.min())/(a.max()-a.min());return a
h,w=150,240;yy,xx=np.mgrid[-1:1:h*1j,-1:1:w*1j];rr=np.hypot(xx,yy)
a=sm(1-rr,0,.75)*sm(cloud(w,h,5,26,20),.18,.8)
save(np.ones((h,w,3))*np.array([216,232,224]),a/a.max(),(0,0,w,h),'selva-nevoa.webp',50,1,100)
h,w=360,420;yy,xx=np.mgrid[0:h,0:w];r=np.hypot(xx,yy)/w;an=np.degrees(np.arctan2(yy,xx))
for i,seed in enumerate((2,)):
    g=np.random.default_rng(seed);t=np.linspace(0,90,900);nz=N.gaussian_filter(g.normal(size=900),13);nz=nz/nz.std();pr=np.clip(nz*.6+.15,0,None)
    a=np.interp(an,t,pr)*sm(an,14,30)*sm(-an,-84,-66)*sm(r,.04,.3)*sm(-r,-.84,-.3)
    save(np.ones((h,w,3))*np.array([232,250,226]),a/a.max(),(0,0,w,h),'selva-raios.webp',50,1,95)
