from squid import *
from PIL import ImageDraw
X0,Y0=30,600;H,Wd=400,980
C=I[Y0:Y0+H,X0:X0+Wd];Y,X=np.mgrid[0:H,0:Wd].astype(float);gx,gy=X+X0,Y+Y0
pm=Image.new('L',(Wd,H));P=[(246,690),(270,672),(390,672),(395,652),(470,650),(530,640),(585,630),(620,640),(700,655),(728,740),(800,762),(890,775),(945,825),(942,866),(915,896),(840,900),(806,916),(784,926),(560,940),(300,925),(200,900),(48,892),(48,868),(246,864)]
ImageDraw.Draw(pm).polygon([(x-X0,y-Y0) for x,y in P],fill=255)
M=nd.binary_dilation(np.asarray(pm)>0,iterations=4)
back=828-.1*gx;side=853-.18*(935-gx);edge=np.maximum(back,side)
wall=gy<edge
rng=np.random.default_rng(4)
# wall: the column above carries on downwards, the mouldings come from the left
out=C.copy();top=np.argmax(M,axis=0)
prof=nd.gaussian_filter1d(C[:, 225-X0:243-X0].mean(1),.8,axis=0)
for x in range(Wd):
    if not M[:,x].any() or x+X0<246:continue
    t=top[x];ref=C[max(t-16,0):t-3,max(x-1,0):x+2].mean((0,1))
    ys=np.arange(H);sl=.1*(x+X0-236)
    pr=np.stack([np.interp(ys+sl,ys,prof[:,c]) for c in range(3)],1);p0=pr[max(t-12,0):t].mean(0)
    k=np.clip(1-(x+X0-246)/420,0,1)                 # mouldings fade into the dark corner
    f=ref*((pr/p0.clip(4))**.9*k+(1-k))
    f=f*np.exp(-np.clip(ys-t,0,None)/(150 if x+X0<700 else 210))[:,None]
    out[:,x]=np.where((M[:,x]&wall[:,x])[:,None],f,out[:,x])
g=nd.gaussian_filter(out,(1.0,1.6,0));out=np.where((M&wall)[...,None],g,out)
# table top: smooth light from all around, grain along the edge
T=M&~wall;s=nd.gaussian_filter(C,(3,5,0))
rim=(gy-edge<0)  # wall must not bleed into the table
s=np.where((wall)[...,None],s*0+[34,14,9],s)
tb=fill(s,T)
n=rng.normal(0,1,(H+300,Wd+300));q=nd.gaussian_filter(n,(.7,22));q=(q/q.std());q=nd.map_coordinates(q,[Y+.17*X+20,X],order=1)
sh=q[...,None]*np.array([2.6,1.5,1.0])
dd=smooth(0,40,nd.distance_transform_edt(M))[...,None]
out=np.where(T[...,None],tb*(1-.16*dd)+sh*(.4+.6*dd),out)
# table far edge: a thin lit line, as on the visible part
d=gy-edge;ln=np.exp(-((d-1.5)/1.6)**2)*M*np.interp(gx,[246,500,750,935],[.25,.12,.35,.8])
out=out+ln[...,None]*np.array([46,24,15])
out+=rng.normal(0,1.1,Y.shape)[...,None]*M[...,None]
pa=nd.gaussian_filter(nd.binary_dilation(M,iterations=2).astype(float),2.2)
pa=np.where(M,1,pa)
put('submarino-mesa.webp',out,pa,X0,Y0,60,75)
full=I.copy();full[Y0:Y0+H,X0:X0+Wd]=out*pa[...,None]+C*(1-pa[...,None])
v=full[520:1040,0:1200];Image.fromarray(np.vstack([v,v*2.2]).clip(0,255).astype('uint8')).save('v.png')
