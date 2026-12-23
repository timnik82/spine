import numpy as np, os
from PIL import Image
from scipy import ndimage as nd
W='/home/user/spine/public/worlds/'
def smooth(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def saveA(rgb,a,name,q=70,aq=70):
    a=np.clip(a,0,1);rgb=np.broadcast_to(np.asarray(rgb,float),a.shape+(3,))
    im=Image.fromarray(np.dstack([rgb.clip(0,255),a*255]).round().astype('uint8'),'RGBA')
    im.save(W+name,quality=q,alpha_quality=aq,method=6);print(name,im.size,round(os.path.getsize(W+name)/1024,1),'KB')
    return im
def caustic(u,v,t,inten=.005):
    px=np.mod(u*2*np.pi,2*np.pi)-250;py=np.mod(v*2*np.pi,2*np.pi)-250
    ix,iy=px,py;c=np.ones_like(px)
    for n in range(5):
        s=t*(1-3.5/(n+1))
        ix,iy=px+np.cos(s-ix)+np.sin(s+iy),py+np.sin(s-iy)+np.cos(s+ix)
        c=c+1/np.hypot(px/(np.sin(ix+s)/inten),py/(np.cos(iy+s)/inten))
    c=1.17-(c/5)**1.4
    return np.clip(np.abs(c)**8,0,1)
def bubbles(w,h,list_,ss=4):
    """RGBA bubbles: bright thin rim, near clear body, a small highlight."""
    Y,X=np.mgrid[0:h*ss,0:w*ss]/ss;a=np.zeros(X.shape)
    for x,y,r in list_:
        d=np.hypot(X-x,(Y-y)*1.08)/r
        body=.16*(d<1);rim=.75*np.exp(-((d-.86)/.13)**2)*(.55+.45*np.clip(-(Y-y)/r,-1,1))
        hl=.95*np.exp(-(np.hypot(X-x+.35*r,Y-y+.38*r)/(.24*r))**2)
        a=np.maximum(a,np.clip(body+rim+hl,0,1)*(d<1.15))
    return a.reshape(h,ss,w,ss).mean((1,3))
