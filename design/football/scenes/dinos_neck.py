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
  return o
def clean(mask):
  k=cv2.dilate(mask.astype('uint8'),np.ones((19,19),"uint8"))>0
  o=im.astype(float).copy(); idx=nd.distance_transform_edt(k,return_distances=False,return_indices=True); o=o[idx[0],idx[1]]
  ys,xs=np.where(k); c=(slice(ys.min()-3,ys.max()+4),slice(xs.min()-3,xs.max()+4)); f=o[c]; kk=k[c]; base=im[c].astype(float)
  for sg in (40,20,10,5,2,2,1,1): 
    for _ in range(12): f=np.where(kk[...,None],cv2.GaussianBlur(f,(0,0),sg),base)
  for _ in range(400): f=np.where(kk[...,None],cv2.blur(f,(3,3)),base)
  f=np.where(kk[...,None],f+np.random.default_rng(1).normal(0,1.6,f.shape[:2])[...,None],f); o=im.astype(float).copy(); o[c]=f; return o,k
def frames(sp,mask,ang,box,n):
  x0,y0,x1,y1=box; Y,X=np.mgrid[y0:y1,x0:x1]; pts=np.c_[X.ravel(),Y.ravel()].astype(float)
  rgb=im.astype(float); a=cv2.GaussianBlur(mask.astype('float32'),(0,0),.9)
  # colour of the animal carried a little outwards, so no sky travels along
  ix=nd.distance_transform_edt(cv2.erode(mask.astype('uint8'),np.ones((5,5),'uint8'))==0,return_distances=False,return_indices=True); rgb=np.where((mask>0)[...,None]&(cv2.erode(mask.astype('uint8'),np.ones((5,5),'uint8'))>0)[...,None],rgb,rgb[ix[0],ix[1]])
  seg=np.diff(sp,axis=0); m=len(sp); u=np.linspace(0,1,m); out=[]
  T0=np.gradient(sp,axis=0); T0/=np.hypot(*T0.T)[:,None]
  from scipy.spatial import cKDTree
  for k in range(n):
    t=.5-.5*np.cos(np.pi*k/(n-1)); th=np.radians(ang[0]+(ang[1]-ang[0])*t)*np.clip(u/.86,0,1)**1.15
    um=(th[1:]+th[:-1])/2; c,s=np.cos(um),np.sin(um); sg=np.c_[seg[:,0]*c-seg[:,1]*s,seg[:,0]*s+seg[:,1]*c]; q=np.r_[sp[:1],sp[:1]+np.cumsum(sg,axis=0)]
    c,s=np.cos(th),np.sin(th); T=np.c_[T0[:,0]*c-T0[:,1]*s,T0[:,0]*s+T0[:,1]*c]
    # blend over neighbours for a smooth map
    dd,ii=cKDTree(q).query(pts,k=12); w=1/(dd**2+6); w/=w.sum(1,keepdims=True); src=np.zeros_like(pts)
    for j in range(12):
      i=ii[:,j]; r=pts-q[i]; al=(r*T[i]).sum(1); la=r[:,1]*T[i,0]-r[:,0]*T[i,1]
      src+=w[:,j:j+1]*(sp[i]+al[:,None]*T0[i]+la[:,None]*np.c_[-T0[i,1],T0[i,0]])
    co=[src[:,1],src[:,0]]; A=nd.map_coordinates(a,co,order=1); C=np.stack([nd.map_coordinates(rgb[...,z],co,order=1) for z in range(3)],1)
    out.append(np.c_[C,A*255].reshape(y1-y0,x1-x0,4))
  return out
J=[('pescoco',[(405,285),(372,245),(330,205),(285,163),(235,118),(195,88),(160,76),(112,92)],[(112,96),(116,84),(130,62),(150,62),(180,68),(215,92),(262,130),(310,168),(360,200),(405,212),(420,250),(415,300),(372,300),(350,272),(335,245),(290,205),(245,165),(205,120),(180,104),(150,102),(125,104)],(4,-23),(1072,372,1430,672),24),
   ('cabeca',[(290,345),(268,347),(245,348),(230,336),(218,326),(190,333)],[(192,334),(204,320),(218,314),(230,322),(240,335),(262,325),(290,320),(292,368),(262,368),(242,358),(228,344),(215,336),(200,339)],(3,-36),(1165,640,1295,745),16)]
allm=np.zeros((H0,W0)); L=[]
for n,sp,po,ang,box,N in J:
  m=matte(po,box); L.append((n,spline(sp),m,ang,box,N)); allm=np.maximum(allm,m)
cl,k=clean(allm); st=np.zeros((H0,W0))
prev=cl.copy()
for n,sp,m,ang,box,N in L:
  F=frames(sp,m,ang,box,N); h,w=F[0].shape[:2]; sheet=np.concatenate(F).clip(0,255).astype('uint8'); Image.fromarray(sheet).save(R+f'dinossauros-{n}.webp',quality=74,alpha_quality=85,method=6)
  x0,y0,x1,y1=box; print(n,'frame',(w,h),N,f'top:{y0/H0*100:.3f}%;left:{x0/W0*100:.3f}%;width:{w/W0*100:.3f}%;height:{h/H0*100:.3f}%')
  L[[l[0] for l in L].index(n)]=(n,F,box)
# the still patch: clean sky wherever an animal was, except at the fixed end
al=cv2.GaussianBlur(k.astype('float32'),(0,0),2.5); al=np.clip(al*1.25,0,1)
Y,X=np.mgrid[0:H0,0:W0]
for bx,by,r in ((1405,630,75),(1290,697,34)): al*=np.clip((np.hypot(X-bx,Y-by)-r)/25,0,1)
ys,xs=np.where(al>.004); b=(xs.min(),ys.min(),xs.max()+1,ys.max()+1); Image.fromarray(np.dstack([cl,al*255])[b[1]:b[3],b[0]:b[2]].clip(0,255).astype('uint8')).save(R+'dinossauros-limpo.webp',quality=82,method=6)
print('limpo',f'top:{b[1]/H0*100:.3f}%;left:{b[0]/W0*100:.3f}%;width:{(b[2]-b[0])/W0*100:.3f}%;height:{(b[3]-b[1])/H0*100:.3f}%')
v=[]
for t in (0,.33,.66,1):
  o=im*(1-al[...,None])+cl*al[...,None]
  for n,F,bx in L:
    f=F[int(t*(len(F)-1))]; c=(slice(bx[1],bx[3]),slice(bx[0],bx[2])); A=f[...,3:]/255; o[c]=o[c]*(1-A)+f[...,:3]*A
  v.append(o[350:820,1040:1500].clip(0,255).astype('uint8'))
v.append(cl[350:820,1040:1500].clip(0,255).astype('uint8'))
Image.fromarray(np.concatenate(v,1)).save(S+'nk.png')
