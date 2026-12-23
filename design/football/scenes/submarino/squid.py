import sys;sys.path.insert(0,'../scene-lua')
from lib import *
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import spsolve
I=np.asarray(Image.open(W+'submarino.webp').convert('RGB')).astype(float)
def fill(img,m):
    idx=-np.ones(m.shape,int);p=np.argwhere(m);idx[m]=range(len(p));P=len(p)
    b=np.zeros((P,3));r=[np.arange(P)];c=[np.arange(P)];d=[np.full(P,4.)]
    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
        ny=np.clip(p[:,0]+dy,0,m.shape[0]-1);nx=np.clip(p[:,1]+dx,0,m.shape[1]-1);q=idx[ny,nx];k=q>=0
        r.append(np.where(k)[0]);c.append(q[k]);d.append(np.full(k.sum(),-1.));b[~k]+=img[ny[~k],nx[~k]]
    A=csr_matrix((np.concatenate(d),(np.concatenate(r),np.concatenate(c))),shape=(P,P)).tocsc()
    o=img.copy()
    for ch in range(3):o[...,ch][m]=spsolve(A,b[:,ch])
    return o
rep={}
def put(name,rgb,a,x0,y0,q,aq=90,pad=2):
    ys,xs=np.where(a>.012);b=(max(xs.min()-pad,0),max(ys.min()-pad,0),min(xs.max()+pad+1,a.shape[1]),min(ys.max()+pad+1,a.shape[0]))
    saveA(rgb[b[1]:b[3],b[0]:b[2]],a[b[1]:b[3],b[0]:b[2]],name,q,aq)
    print('   %.2f %.2f %.2f %.2f'%((b[0]+x0)/20.48,(b[1]+y0)/15.26,(b[2]-b[0])/20.48,(b[3]-b[1])/15.26),'left top width height')
if __name__=='__main__':
    X0,Y0=1165,230;H,Wd=650,700
    C=I[Y0:Y0+H,X0:X0+Wd]
    ex,ey,eA,eB,th=319.2,318.05,270.0,305.0,-.094
    Y,X=np.mgrid[0:H,0:Wd].astype(float)
    u=(X-ex)*np.cos(th)+(Y-ey)*np.sin(th);w=-(X-ex)*np.sin(th)+(Y-ey)*np.cos(th);rho=np.hypot(u/eA,w/eB)
    R,G,B=[nd.gaussian_filter(C[...,i],.5) for i in range(3)]
    m=R-.55*G;t=smooth(225,265,Y);al=np.clip((m+4+16*t)/(42-10*t),0,1)
    core=al>.45;lab,n=nd.label(core&(rho<.985)&(Y>140));sz=nd.sum(core,lab,range(1,n+1));k=1+np.argmax(sz)
    core=lab==k
    core=nd.binary_fill_holes(nd.binary_closing(core,iterations=1)) & ~((al<.4)&(X<410))
    eye=np.hypot(X-448,Y-283)<28;core|=eye
    # the lower rim of the mantle fades to blue-grey: close it by hand
    mant=(X>470)&(rho<1.01)&(Y<np.interp(X,[470,500,545,590],[323,309,290,263]))&(Y>np.interp(X,[470,500,530,552,600],[192,176,168,163,155]))
    core|=mant
    near=nd.binary_dilation(core,iterations=4)
    a=np.where(near,al,0);a=np.maximum(a,nd.gaussian_filter(nd.binary_erosion(core,iterations=1).astype(float),.8))
    # clean water behind
    M=nd.binary_dilation(a>.03,iterations=5)&(rho<1.0)
    edge=(rho>=1.0)
    src=nd.gaussian_filter(C,(1.5,1.5,0))
    # outside the glass must not leak in: extend the water outwards first
    ins=(rho<.985)&~nd.binary_dilation(a>.03,iterations=5)
    ii=nd.distance_transform_edt(~ins,return_distances=False,return_indices=True)
    ext=nd.gaussian_filter(C,(2,2,0))[ii[0],ii[1]]
    sm=np.where(ins[...,None],src,ext)
    big=(nd.binary_dilation(a>.03,iterations=5)&(rho<1.05))
    Bg=fill(sm,big&(rho<.999))
    gr=np.repeat(nd.gaussian_filter(np.random.default_rng(1).normal(0,3.2,Y.shape),.7)[...,None],3,2)
    Bg=Bg+np.where(np.abs(gr)<8,gr,0)
    pa=nd.gaussian_filter(nd.binary_dilation(big,iterations=1).astype(float),2.0)
    pa=np.where(a>.01,1,pa)
    pa=pa*np.where(X<300,1-smooth(.962,.985,rho),1)
    put('submarino-agua.webp',Bg,pa*(rho<1.04),X0,Y0,62,80)
    # squid colours without the water, and more mantle beyond the frame
    A3=np.maximum(a,.3)[...,None];col=((C-(1-a[...,None])*Bg)/A3);col=np.where(a[...,None]>.02,col,C).clip(0,255)
    d=np.array([.905,-.425]);
    for y,x in np.argwhere((rho>.978)&(X>480)&(Y>40)&(Y<340)):
        for L in range(1,190):
            sx,sy=x-d[0]*L,y-d[1]*L
            if sx<480:break
            if rho[int(sy),int(sx)]<.968:
                e=min(L,75);sx,sy=sx-d[0]*e,sy-d[1]*e
                fy,fx=sy,sx;y0,x0=int(fy),int(fx);t,s=fy-y0,fx-x0
                W4=((y0,x0,(1-t)*(1-s)),(y0,x0+1,(1-t)*s),(y0+1,x0,t*(1-s)),(y0+1,x0+1,t*s))
                a[y,x]=sum(a[p,q]*v for p,q,v in W4);col[y,x]=sum(col[p,q]*v for p,q,v in W4);break
        else:a[y,x]=0
    a[(rho>.978)&(X<=480)]=0
    fade=np.where(X<250,1-smooth(.80,.985,rho),1);a=a*fade
    far=(rho>1.2);a[far]=0
    # parts
    s=((X-350)*70-(Y-280)*28)/np.hypot(70,28)
    body=smooth(-9,9,s);arms=1-smooth(18,32,s)
    b1=np.interp(X,[60,150,180,205,235,270,300,345,420],[420,398,372,345,332,324,319,312,300])
    path=np.array([[362,340],[348,372],[325,395],[290,415],[262,432],[250,447],[238,475],[215,520]])
    b2=np.interp(X,[205,215,238,250,262,290,325,348,362,420],[560,520,475,447,432,415,395,372,345,300])
    ov=np.interp(X,[250,310],[0,6])
    g1=np.clip((b1+ov-Y)+.5,0,1);g2=np.clip((Y-b1+ov)+.5,0,1)*np.clip((b2+ov-Y)+.5,0,1);g3=np.clip((Y-b2+ov)+.5,0,1)
    put('submarino-corpo.webp',col,a*body,X0,Y0,78)
    for i,g in enumerate((g1,g2,g3)):
        p=a*arms*g;lb,n=nd.label(p>.12);k=1+np.argmax(nd.sum(p,lb,range(1,n+1)));p=p*nd.gaussian_filter(nd.binary_dilation(lb==k,iterations=2).astype(float),.6)
        put(f'submarino-tentaculos-{i+1}.webp',col,p,X0,Y0,78)
    t=np.zeros_like(C)+[90,20,20];
    v1=t*(1-a[...,None])+col*a[...,None]
    v2=Bg*(pa*(rho<1.04))[...,None]+C*(1-(pa*(rho<1.04))[...,None])
    v3=np.stack([g1*a*arms,g2*a*arms,g3*a*arms],2)*200+ (a*body*55)[...,None]
    Image.fromarray(np.hstack([v1,v2,v3]).clip(0,255).astype('uint8')).crop((0,0,1400,650)).save('v.png')
