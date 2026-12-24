import numpy as np,cv2
from PIL import Image
from scipy import ndimage as nd
S='/tmp/claude-0/s/989853249996/scratchpad/'; R='/home/user/spine/public/worlds/'
im=np.asarray(Image.open(R+'dinossauros.webp').convert('RGB')); H0,W0=im.shape[:2]; OX,OY=1000,350
def spline(p,n=160):
  p=np.array(p,float)+[OX,OY]; t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; u=np.linspace(0,t[-1],n)
  q=np.c_[np.interp(u,t,p[:,0]),np.interp(u,t,p[:,1])]
  for c in (0,1): q[:,c]=nd.gaussian_filter1d(q[:,c],n/22,mode='nearest')
  return q
def matte(poly,box):
  x0,y0,x1,y1=box; m=np.zeros((H0,W0),'uint8'); cv2.fillPoly(m,[np.array(poly,'int32')+[OX,OY]],1)
  big=cv2.dilate(m,np.ones((13,13),'uint8')); core=cv2.erode(m,np.ones((9,9),'uint8'))
  g=np.full(m.shape,cv2.GC_BGD,'uint8'); g[big>0]=cv2.GC_PR_BGD; g[m>0]=cv2.GC_PR_FGD; g[core>0]=cv2.GC_FGD
  c=(slice(y0-30,y1+30),slice(x0-30,x1+30)); gc=g[c].copy(); cv2.grabCut(im[c][...,::-1].copy(),gc,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
  o=np.zeros(m.shape); o[c]=(gc==1)|(gc==3); l,n=nd.label(o); 
  if n>1: o=(l==1+np.argmax(nd.sum(o,l,range(1,n+1)))).astype(float)
  return (cv2.GaussianBlur(o,(0,0),2.2)>.5).astype(float)  # no jags from grabCut
def clean(mask):
  k=cv2.dilate(mask.astype('uint8'),np.ones((19,19),"uint8"))>0
  o=im.astype(float).copy(); idx=nd.distance_transform_edt(k,return_distances=False,return_indices=True); o=o[idx[0],idx[1]]
  ys,xs=np.where(k); c=(slice(ys.min()-3,ys.max()+4),slice(xs.min()-3,xs.max()+4)); f=o[c]; kk=k[c]; base=im[c].astype(float)
  for sg in (40,20,10,5,2,2,1,1): 
    for _ in range(12): f=np.where(kk[...,None],cv2.GaussianBlur(f,(0,0),sg),base)
  for _ in range(400): f=np.where(kk[...,None],cv2.blur(f,(3,3)),base)
  f=np.where(kk[...,None],f+np.random.default_rng(1).normal(0,1.6,f.shape[:2])[...,None],f); o=im.astype(float).copy(); o[c]=f; return o,k
def still(mask,box):
  """The animal alone, its colour carried a little outwards so no sky travels along."""
  x0,y0,x1,y1=box; core=cv2.erode(mask.astype('uint8'),np.ones((5,5),'uint8'))>0
  ix=nd.distance_transform_edt(~core,return_distances=False,return_indices=True); rgb=im.astype(float)[ix[0],ix[1]]
  a=cv2.GaussianBlur(mask.astype('float32'),(0,0),.9)
  return np.dstack([rgb,a*255])[y0:y1,x0:x1]
def joints(sp,mask,box,n,over=6):
  """Cut the neck into n pieces across its spine. Each piece hangs from the one before."""
  x0,y0,x1,y1=box; w,h=x1-x0,y1-y0; m=len(sp); T=np.gradient(sp,axis=0); T/=np.hypot(*T.T)[:,None]; N=np.c_[-T[:,1],T[:,0]]
  step=np.hypot(*np.diff(sp,axis=0).T).mean(); cut=np.linspace(0,.86*(m-1),n+1).round().astype(int)
  def reach(i,sign):
    r=0
    for d in range(90):
      x,y=(sp[i]+sign*N[i]*d).round().astype(int)
      if 0<=y<H0 and 0<=x<W0 and mask[y,x]: r=d
      elif d>r+4: break
    return r+7
  bend=lambda i:np.clip(i/(m-1)/.86,0,1)**1.15
  ys,xs=np.where(mask); near=np.array([np.argmin(((sp-q)**2).sum(1)) for q in np.c_[xs,ys]]); out=[]
  for k in range(n):
    a,b=cut[k],cut[k+1]; mid=(a+b)//2; o=round(over/step)
    if k==n-1:
      q=np.c_[xs,ys][near>=a-o].astype('float32'); c=cv2.convexHull(q)[:,0]; g=c.mean(0); d=c-g; poly=g+d*(1+7/np.hypot(*d.T))[:,None]; poly=cv2.approxPolyDP(poly.astype('float32'),1.2,True)[:,0]
      turn=1-bend((cut[k-1]+a)//2)
    else:
      r=np.linspace(0 if k==0 else max(a-o,0),min(b+o,m-1),4).round().astype(int)
      poly=np.r_[[sp[i]+N[i]*reach(i,1) for i in r],[sp[i]-N[i]*reach(i,-1) for i in r[::-1]]]
      if k==0: poly=np.r_[poly[:4],[sp[0]+N[0]*reach(0,1)-T[0]*0],poly[4:]]; poly[0]-=T[0]*60; poly[-1]-=T[0]*60
      turn=bend(mid)-(bend((cut[k-1]+a)//2) if k else 0)
    pc=lambda q:[round(float((q[0]-x0)/w*100),2),round(float((q[1]-y0)/h*100),2)]
    out.append(dict(origin=pc(sp[a]),share=round(float(turn),4),clip=[pc(q) for q in poly]))
  return out
J=[('pescoco',[(405,285),(372,245),(330,205),(285,163),(235,118),(195,88),(160,76),(112,92)],[(112,96),(116,84),(130,62),(150,62),(180,68),(215,92),(262,130),(310,168),(360,200),(405,212),(420,250),(415,300),(372,300),(350,277),(307,237),(278,208),(250,180),(205,120),(180,104),(150,102),(125,104)],(1072,372,1430,672),14),
   ('cabeca',[(290,345),(268,347),(245,348),(230,336),(218,326),(190,333)],[(192,334),(204,320),(218,314),(230,322),(240,337),(250,337),(264,342),(284,350),(288,368),(262,368),(242,358),(228,344),(215,336),(200,339)],(1165,640,1295,745),10)]
allm=np.zeros((H0,W0)); L=[]
for n,sp,po,box,N in J:
  m=matte(po,box); L.append((n,spline(sp),m,box,N)); allm=np.maximum(allm,m)
cl,k=clean(allm); D={}
for n,sp,m,box,N in L:
  f=still(m,box).clip(0,255).astype('uint8'); h,w=f.shape[:2]; Image.fromarray(f).save(R+f'dinossauros-{n}.webp',quality=86,alpha_quality=92,method=6)
  D[n]=joints(sp,m,box,N); x0,y0,x1,y1=box; print(n,(w,h),f'top:{y0/H0*100:.3f}%;left:{x0/W0*100:.3f}%;width:{w/W0*100:.3f}%;height:{h/H0*100:.3f}%')
p=lambda q:f'{q[0]:g}% {q[1]:g}%'
ts="/** One piece of a neck; every piece hangs from the one before. */\nexport interface Joint {\n  /** The point it turns about. */\n  origin: string;\n  /** Its part of the whole bend; the parts add up to 1. */\n  share: number;\n  clip: string;\n}\n\n// Written by design/football/scenes/dinos_neck.py.\n"
for n,js in D.items():
  ts+=f'export const {n}: Joint[] = [\n'+''.join(f"  {{\n    origin: '{p(j['origin'])}',\n    share: {j['share']:g},\n    clip: 'polygon({', '.join(p(q) for q in j['clip'])})',\n  }},\n" for j in js)+'];\n'
open('/home/user/spine/src/components/worlds/dinossaurosNecks.ts','w').write(ts)
# the still patch: clean sky wherever an animal was, except at the fixed end
al=cv2.GaussianBlur(k.astype('float32'),(0,0),2.5); al=np.clip(al*1.25,0,1)
Y,X=np.mgrid[0:H0,0:W0]
for bx,by,r in ((1405,630,75),(1290,697,41)): al*=np.clip((np.hypot(X-bx,Y-by)-r)/25,0,1)
ys,xs=np.where(al>.004); b=(xs.min(),ys.min(),xs.max()+1,ys.max()+1); Image.fromarray(np.dstack([cl,al*255])[b[1]:b[3],b[0]:b[2]].clip(0,255).astype('uint8')).save(R+'dinossauros-limpo.webp',quality=82,method=6)
print('limpo',f'top:{b[1]/H0*100:.3f}%;left:{b[0]/W0*100:.3f}%;width:{(b[2]-b[0])/W0*100:.3f}%;height:{(b[3]-b[1])/H0*100:.3f}%')
