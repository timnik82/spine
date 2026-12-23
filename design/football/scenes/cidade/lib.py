import numpy as np
from PIL import Image
from scipy import ndimage as nd
W,H=2048,1526
PUB='/home/user/spine/public/worlds/'
def load(w): 
    im=Image.open(PUB+w+'.webp').convert('RGB'); assert im.size==(W,H),im.size
    return np.asarray(im).astype(np.float32)/255
def blur(a,s): return nd.gaussian_filter(a,(s,s,0) if a.ndim==3 else s)
def layer(O,T,eps=1.5/255):
    """Smallest-alpha normal-blend layer that turns O into T."""
    d=T-O
    a=np.where(d>0,d/np.maximum(1-O,1e-3),-d/np.maximum(O,1e-3)).max(2)
    a=np.clip(np.where(np.abs(d).max(2)<eps,0,a),0,1)
    C=np.clip((T-O*(1-a[...,None]))/np.maximum(a[...,None],1e-3),0,1)
    return np.dstack([C,a])
def over(O,L,k=1):
    a=L[...,3:]*k; return O*(1-a)+L[...,:3]*a
def save(L,name,box,scale=1,q=72,aq=70):
    """box = x0,y0,x1,y1 in pixels; prints the css placement."""
    import os
    x0,y0,x1,y1=box; c=L[y0:y1,x0:x1].copy()
    a=c[...,3]
    m=(a>.02).astype(np.float32)  # quiet colours where nothing shows
    f=blur(c[...,:3]*m[...,None],6)/np.maximum(blur(m,6),1e-3)[...,None]
    c[...,:3]=np.where(a[...,None]>.02,c[...,:3],np.clip(f,0,1))
    if scale!=1:
        p=c.copy();p[...,:3]*=p[...,3:]
        sz=(round((x1-x0)*scale),round((y1-y0)*scale))
        ch=[np.asarray(Image.fromarray(p[...,i]).resize(sz,Image.LANCZOS)) for i in range(4)]
        p=np.clip(np.dstack(ch),0,1); c=np.dstack([np.clip(p[...,:3]/np.maximum(p[...,3:],1e-3),0,1),p[...,3]])
    Image.fromarray((c*255+.5).astype(np.uint8),'RGBA').save(PUB+name,quality=q,alpha_quality=aq,method=6)
    print(f"{name} {os.path.getsize(PUB+name)/1024:.1f}KB  left:{x0/W*100:.2f}%;top:{y0/H*100:.2f}%;width:{(x1-x0)/W*100:.2f}%;height:{(y1-y0)/H*100:.2f}%")
def show(a,p): Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).save(p)
def smooth(x,a,b): 
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
Y,X=np.mgrid[0:H,0:W].astype(np.float32); PX=X/W*100; PY=Y/H*100
