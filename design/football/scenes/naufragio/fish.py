import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.sparse import lil_matrix
W='/home/user/spine/public/worlds/'
I=np.asarray(Image.open(W+'naufragio.webp').convert('RGB')).astype(float)
O=(980,40)
# cx,cy,w,h,angle in the doubled crop c1
F={ # near-left school
'a':[(362,988,92,64),(167,1121,96,48),(236,1114,30,52),(405,1138,62,64),(317,1156,96,44),(393,1199,88,44),(128,1222,130,76),(313,1259,66,46),(240,1315,104,48)],
'b':[(700,865,76,44),(640,943,76,50),(713,938,56,34),(632,846,44,40),(582,1028,76,62),(666,1022,118,60),(671,1110,110,50),(458,1012,26,42),(657,992,40,30)],
'c':[(1190,640,108,48),(1357,632,38,76),(1271,704,112,44),(1160,738,92,46),(1239,741,110,48),(1340,787,90,34),(951,838,80,44),(1023,875,44,38)]}
H,Wd=I.shape[:2]
yy,xx=np.mgrid[0:H,0:Wd]
def mask(f,g=0):
    m=np.zeros((H,Wd),bool)
    for (x,y,w,h) in f:
        m|=((xx-O[0]-x/2)/(w/4+1+g))**2+((yy-O[1]-y/2)/(h/4+1+g))**2<1
    return m
allm=mask(sum(F.values(),[]))
x0,x1,y0,y1=980,1720,40,800
J=I[y0:y1,x0:x1].copy(); M=allm[y0:y1,x0:x1]
B=J.copy()
Y,X=np.mgrid[0:y1-y0,0:x1-x0]
near=np.zeros_like(M)
# membrane fill
def fill(img,m):
    idx=-np.ones(m.shape,int);p=np.argwhere(m);idx[m]=range(len(p))
    from scipy.sparse import csr_matrix
    from scipy.sparse.linalg import spsolve
    r,c,dv=[],[],[];b=np.zeros((len(p),3))
    for k,(y,x) in enumerate(p):
        r.append(k);c.append(k);dv.append(4)
        for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
            q=idx[y+dy,x+dx]
            if q>=0:r.append(k);c.append(q);dv.append(-1)
            else:b[k]+=img[y+dy,x+dx]
    A=csr_matrix((dv,(r,c)),shape=(len(p),)*2).tocsc()
    o=img.copy()
    for ch in range(3):o[...,ch][m]=spsolve(A,b[:,ch])
    return o
sm=nd.gaussian_filter(J,(1.2,1.2,0))
src=J.copy()
# the leaning mast behind some fish: continue it along its own axis
S0=sm.copy();ax=lambda y:279.4+(y-428.3)*.42
rows=np.arange(400,600)
for u in np.arange(-13,14):
    xsx=ax(rows)+u
    val=np.stack([nd.map_coordinates(sm[...,c],[rows,xsx],order=1) for c in range(3)],1)
    known=nd.map_coordinates(nd.binary_dilation(M,iterations=1).astype(float),[rows,xsx],order=1)<.01
    for r,y in enumerate(rows):
        x=int(round(xsx[r]))
        if M[y,x]:
            S0[y,x]=[np.interp(y,rows[known],val[known,c]) for c in range(3)];near[y,x]=True
B=fill(np.where((M&~near)[...,None],J,np.where(near[...,None],S0,sm)),M&~near)
B=np.where(M[...,None],B,J)
rng=np.random.default_rng(3)
grain=J-sm
g=np.roll(grain,(90,-130),(0,1)); 
B2=B.copy()
w=nd.gaussian_filter((near).astype(float),1.2)[...,None]
B2=np.where(M[...,None],nd.gaussian_filter(B,(.6,.6,0))*1,J)
Image.fromarray(B2.clip(0,255).astype('uint8')).resize((1480,1520)).save('filled.png')
def save(a,rgb,name,q=80):
    im=Image.fromarray(np.dstack([rgb.clip(0,255),a*255]).round().astype('uint8'),'RGBA')
    im.save(name,quality=q,alpha_quality=85,method=6)
import os,json
out={}
soft=nd.gaussian_filter(nd.binary_dilation(M,iterations=2).astype(float),1.0)
ys,xs=np.where(soft>.01);bb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
save(soft[bb[1]:bb[3],bb[0]:bb[2]],B2[bb[1]:bb[3],bb[0]:bb[2]],W+'naufragio-agua.webp',72)
def rec(n,bb):out[n]=dict(left=(bb[0]+x0)/20.48,top=(bb[1]+y0)/15.26,width=(bb[2]-bb[0])/20.48,height=(bb[3]-bb[1])/15.26,kb=os.path.getsize(W+f'naufragio-{n}.webp')/1024,px=(bb[2]-bb[0],bb[3]-bb[1]))
rec('agua',bb)
D=np.abs(J-B2).max(2)
al=np.clip((nd.gaussian_filter(D,.5)-7)/34,0,1)
al=np.where(M,al,0)
core=nd.binary_closing(al>.35,iterations=3);core=nd.binary_fill_holes(core)
lab,n=nd.label(core);sz=nd.sum(core,lab,range(1,n+1));core=np.isin(lab,1+np.where(sz>25)[0])
al=np.where(nd.binary_dilation(core,iterations=2),al,0)
al=np.maximum(al,nd.gaussian_filter(nd.binary_erosion(core,iterations=1).astype(float),.8)*.92)
al=np.maximum(al,nd.grey_closing(al,(3,3))*.95)*nd.gaussian_filter(nd.binary_erosion(M,iterations=1).astype(float),.8).clip(0,1)
col=(J-(1-al[...,None])*B2)/np.maximum(al,.25)[...,None]
col=np.where(al[...,None]>.02,col,J).clip(0,255)
np.savez('fish.npz',al=al,col=col,J=J,B=B2)
for k,n in (('a','peixes-1'),('b','peixes-2'),('c','peixes-3')):
    m=mask(F[k],1)[y0:y1,x0:x1]; a=al*m
    ys,xs=np.where(a>.02);bb=(xs.min()-2,ys.min()-2,xs.max()+3,ys.max()+3)
    save(a[bb[1]:bb[3],bb[0]:bb[2]],col[bb[1]:bb[3],bb[0]:bb[2]],W+f'naufragio-{n}.webp',84);rec(n,bb)
t=np.full(J.shape,[60,20,60.]);t=t*(1-al[...,None])+col*al[...,None]
Image.fromarray(t.clip(0,255).astype('uint8')).resize((1480,1520)).save('cut.png')
for k,v in out.items():print(k,{a:(round(b,2) if isinstance(b,float) else b) for a,b in v.items()})
