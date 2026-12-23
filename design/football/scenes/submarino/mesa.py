from PIL import Image
import numpy as np
from scipy.ndimage import gaussian_filter as G, shift
P='/home/user/spine/public/worlds/'
b=np.asarray(Image.open(P+'submarino.webp').convert('RGB')).astype(float)
mi=Image.open('mesa-orig.webp').convert('RGBA');m=np.asarray(mi).astype(float)
X,Y=35,618;h,w=m.shape[:2]
A=np.zeros(b.shape[:2]);A[Y:Y+h,X:X+w]=m[...,3]/255
C=b.copy();a=A[...,None];MM=np.zeros_like(b);MM[Y:Y+h,X:X+w]=m[...,:3];C=C*(1-a)+MM*a
yy,xx=np.mgrid[0:b.shape[0],0:b.shape[1]].astype(float)
edge=np.interp(xx[0],[0,240,520],[829,803.5,777])   # table line
# texture: the clean panel divided by its own light, repeated to the right along its slope
wall=(yy<edge[None,:]-1); ma=wall.astype(float); sg=10
bl=lambda z:np.stack([G(z[...,k]*ma,sg)/np.maximum(G(ma,sg),1e-3) for k in range(3)],2)
LC=bl(C)
tex=np.clip(C/np.maximum(LC,3),0.2,2.2)
s0,s1=146,220;sl=-0.062;fd=14
Tx=np.ones_like(C);wt=np.zeros(b.shape[:2])
start=212
while start<350:
    for i in range(s1-s0):
        x=start+i
        w_=min(1,(i+.5)/fd,(s1-s0-i-.5)/fd)
        c=shift(tex[:,s0+i],((start-s0)*sl,0),order=1,mode='nearest')
        Tx[:,x]=(Tx[:,x]*wt[:,x,None]+c*w_)/(wt[:,x,None]+w_);wt[:,x]+=w_
    start+=s1-s0-fd
wx=np.clip((xx-212)/14,0,1)*np.clip((347-xx)/8,0,1)
wy=np.clip((yy-608)/80,0,1);wy=wy*wy*(3-2*wy)
W=(wx*wy)[...,None]
tex2=tex*(1-W)+Tx*W
y0,y1,x0,x1=604,808,200,440
u=LC[y0:y1,x0:x1].copy();hole=np.zeros(u.shape[:2],bool);hole[1:,1:-1]=True
for it in range(8000):
    n=u.copy();n[1:-1,1:-1]=(u[:-2,1:-1]+u[2:,1:-1]+u[1:-1,:-2]+u[1:-1,2:])/4
    n[-1,1:-1]=(u[-2,1:-1]*2+u[-1,:-2]+u[-1,2:])/4
    u[hole]=n[hole]
L=LC.copy();q=np.clip((yy-604)/80,0,1);q=(q*q*(3-2*q))[y0:y1,x0:x1,None]
L[y0:y1,x0:x1]=u*q+L[y0:y1,x0:x1]*(1-q)
O=np.where(wall[...,None],L*tex2,C)
keep=np.zeros(b.shape[:2],bool);keep[y0:y1,x0:x1]=True
O=np.where(keep[...,None],O,C);O=np.clip(O,0,255)
ch=np.clip(np.abs(O-C).max(2)/2,0,1);ch=np.clip(G(ch,2)*1.5,0,1)
A2=np.maximum(A,ch)[Y:Y+h,X:X+w]
B=b[Y:Y+h,X:X+w];o=O[Y:Y+h,X:X+w];al=np.maximum(A2,1/255)[...,None]
col=np.clip((o-B*(1-al))/al,0,255);col=np.where(A2[...,None]<.02,m[...,:3],col)
out=Image.fromarray(np.dstack([col,A2*255]).round().astype('uint8'),'RGBA')
out.save('mesa-new.webp',quality=78,alpha_quality=90,method=6)
import os;print(os.path.getsize('mesa-new.webp'))
c=Image.open(P+'submarino.webp').convert('RGB');q=Image.open('mesa-new.webp').convert('RGBA');c.paste(q,(X,Y),q)
r=c.crop((0,500,860,860));s=Image.new('RGB',(1720,1440));s.paste(r.resize((1720,720)),(0,0));s.paste(r.resize((1720,720)).point(lambda v:min(255,int(v*2.2))),(0,720));s.save('m2.png')
