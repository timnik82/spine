import sys;sys.path.insert(0,'../scene-lua')
from lib import *
rng=np.random.default_rng(11)
# --- rays ---
w,h=340,255
for k,seed in ((1,4),(2,9)):
    r=np.random.default_rng(seed)
    Y,X=np.mgrid[0:h,0:w]; sx,sy=.27*w,-.10*h
    ang=np.degrees(np.arctan2(X-sx,Y-sy));rad=np.hypot((X-sx)/w,(Y-sy)/h)
    prof=np.zeros(1801);g=np.linspace(-90,90,1801)
    for c in np.arange(-48,66,4.6):
        c+=r.uniform(-2,2);prof+=r.uniform(.25,1)*np.exp(-((g-c)/r.uniform(.7,2.3))**2)
    prof/=prof.max();a=np.interp(ang,g,prof)
    a=nd.gaussian_filter(a,.8)
    a*=smooth(.02,.3,rad)*(1-smooth(.45,1.12,rad))
    a*=smooth(0,.12,X/w)*(1-smooth(.85,1,X/w))*(1-smooth(.82,1,Y/h))
    saveA((190,246,248),a*.62,f'naufragio-raios-{k}.webp',50,94)
# --- caustics on the sand: x 0-100 %, y 49.5-80 % ---
w,h=1100,250;top,hh=49.5,30.5
Y,X=np.mgrid[0:h,0:w];y=top+(Y+.5)/h*hh;x=(X+.5)/w*100
z=1/np.clip((y-48.2)/52,.01,1)
U=(x-45)/100*z;V=z*1.35
pic=np.asarray(Image.open(W+'naufragio.webp').convert('L')).astype(float)
py=(y/100*1526);px=(x/100*2048)
hp=nd.gaussian_filter(pic,1.2)-nd.gaussian_filter(pic,(14,30));ridge=np.clip(.5+nd.map_coordinates(hp,[py,px],order=1)/26,0,1)
hull=np.interp(x,[0,57,60,64,70,76,82,91.5,92.5,100],[50,50,54.5,56,58,59,60,60.5,54,52])
for k,t,rot in ((1,23.,.45),(2,37.3,-.6)):
    wU=U+.10*np.sin(V*2.3+k)+.05*np.sin(U*3.1+V*1.7+k*2);wV=V+.10*np.sin(U*1.9+k*3)+.06*np.sin(V*3.7-U*1.3)
    rU=wU*np.cos(rot)+wV*np.sin(rot);rV=-wU*np.sin(rot)+wV*np.cos(rot)
    c=np.zeros(X.shape)
    for ox in (-.25,.25):
        for oy in (-.25,.25): c+=caustic(rU*1.05+ox*.012,rV*.95+oy*.012+k*.37,t)/4
    c=nd.gaussian_filter(c,(.5,.9))
    c=np.clip(c*1.5-.10,0,1)
    a=c*(.3+.9*ridge)*smooth(50.5,54,y)*(1-smooth(66,79.5,y))*smooth(0,1.8,y-hull)
    a*=np.interp(x,[0,20,60,80,100],[.75,1,.95,.6,.3])
    saveA((205,248,240),a*.95,f'naufragio-luz-{k}.webp',40,70)
# --- bubbles ---
def cl(seed,n,w,h,rm):
    r=np.random.default_rng(seed);L=[]
    for i in range(400):
        rad=r.uniform(1.6,rm)*r.uniform(.5,1);p=(r.uniform(8,w-8),r.uniform(8,h-8),rad)
        p=(w/2+(p[0]-w/2)*(.35+.65*(1-p[1]/h)),p[1],rad)
        if all(np.hypot(p[0]-q[0],p[1]-q[1])>p[2]+q[2]+2 for q in L):L.append(p)
        if len(L)==n:break
    return L
saveA((214,246,250),bubbles(90,260,cl(2,13,90,260,8.5)),'naufragio-bolhas-1.webp',50,80)
saveA((214,246,250),bubbles(70,220,cl(5,10,70,220,6.5)),'naufragio-bolhas-2.webp',50,80)
# --- drifting specks ---
Y,X=np.mgrid[0:480,0:720];a=np.zeros(X.shape)
for i in range(75):
    x,y=rng.uniform(12,708),rng.uniform(12,468);r=rng.choice([1,1.2,1.5,2.4]);s=rng.uniform(.35,.95)*(.45 if r>2 else 1)
    a=np.maximum(a,s*np.exp(-((X-x)**2+(Y-y)**2)/r**2))
saveA((200,238,240),a,'naufragio-poeira.webp',40,60)
# --- the passing school, built from the picture's own fish ---
z=np.load('fish.npz');al,col=z['al'],z['col']
S=[(317,1156,110,56),(393,1199,100,54),(240,1315,116,58),(128,1222,142,84),(671,1106,120,62),(700,865,86,50)]
def fish(i,sc,rot=0,dim=1):
    x,y,w,h=S[i];b=(int(x/2-w/4),int(y/2-h/4),int(x/2+w/4)+1,int(y/2+h/4)+1)
    c,a=col[b[1]:b[3],b[0]:b[2]],al[b[1]:b[3],b[0]:b[2]]
    im=Image.fromarray(np.dstack([c,a*255]).clip(0,255).astype('uint8'),'RGBA')
    im=im.rotate(rot,Image.BICUBIC,expand=True)
    return im.resize((max(1,round(im.width*sc)),max(1,round(im.height*sc))),Image.LANCZOS)
def school(name,size,L):
    c=Image.new('RGBA',size)
    for i,x,y,sc,rot in L:c.alpha_composite(fish(i,sc,rot),(x,y))
    c.save(W+name,quality=82,alpha_quality=80,method=6);print(name,c.size,round(os.path.getsize(W+name)/1024,1),'KB')
school('naufragio-cardume.webp',(330,150),[(0,245,52,1.15,3),(3,150,22,1.0,14),(2,172,88,1.1,2),(1,92,58,1.05,3),(4,58,4,.85,2),(5,20,96,1.05,8),(0,86,112,.9,3),(1,4,40,.8,0)])
