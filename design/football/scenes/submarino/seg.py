import sys;sys.path.insert(0,'../scene-lua')
from lib import *
I=np.asarray(Image.open(W+'submarino.webp').convert('RGB')).astype(float)
C=I[230:880,1165:1785]
R,G,B=[nd.gaussian_filter(C[...,i],.6) for i in range(3)]
m=R-.55*G
Image.fromarray(np.hstack([C,np.repeat(np.clip(m+60,0,255)[...,None],3,2),np.repeat((np.clip((m+5)/45,0,1)*255)[...,None],3,2)]).astype('uint8')).save('v.png')
for y,x in ((60,300),(300,60),(500,300),(610,300),(560,120),(320,20),(320,50),(320,590),(200,560)):print(y,x,C[y,x],m[y,x].round())
# ellipse fit
cx,cy=325,319;P=[]
for a in np.arange(0,360,2):
    t=np.radians(a);d=np.array([np.cos(t),np.sin(t)])
    if (a>=300 or a<4) or 140<a<185 or 262<a<300: 
        pass
    r=np.arange(225,330,.25);xs=cx+r*d[0];ys=cy+r*d[1]
    v=nd.map_coordinates(m,[ys,xs],order=1)
    if a>=318 and a<=352 or 140<a<182 :continue
    k=np.argmax(v>5) if a<100 or a>300 else np.argmax(v>0)
    if r[k]>240:P.append((a,xs[k],ys[k]))
P=np.array(P);
from scipy.optimize import least_squares
def f(q,x,y):
    X,Y,A,Bb,th=q;c,s=np.cos(th),np.sin(th);u=(x-X)*c+(y-Y)*s;w=-(x-X)*s+(y-Y)*c
    return (np.hypot(u/A,w/Bb)-1)*290
q=least_squares(f,(325,319,268,306,0),args=(P[:,1],P[:,2]),loss='soft_l1').x
print('ellipse',q.round(3),'res',np.round(f(q,P[:,1],P[:,2]),1)[::6])
from PIL import ImageDraw
im=Image.fromarray(C.astype('uint8')).resize((1860,1950),3);dr=ImageDraw.Draw(im)
t=np.linspace(0,2*np.pi,200);X,Y,A,Bb,th=q
el=[(3*(X+A*np.cos(a)*np.cos(th)-Bb*np.sin(a)*np.sin(th)),3*(Y+A*np.cos(a)*np.sin(th)+Bb*np.sin(a)*np.cos(th))) for a in t]
dr.line(el,fill=(255,255,0),width=2)
for i in range(0,620,50):dr.line((i*3,700,i*3,1700),fill=(0,0,0));dr.text((i*3+3,700),str(i),fill=(255,255,0))
for i in range(250,560,50):dr.line((0,i*3,1860,i*3),fill=(0,0,0));dr.text((3,i*3),str(i),fill=(255,255,0))
im.save('v.png')
