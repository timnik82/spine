import sys;sys.path.insert(0,'/tmp/claude-0/s/989853249996/scratchpad/scene-tools')
from lib import *
def puffq(name,col,seed,w=240,h=150,sx=26,sy=20,lo=.18,hi=.8):
    yy,xx=np.mgrid[-1:1:h*1j,-1:1:w*1j];a=sm(1-np.hypot(xx,yy),0,.75)*sm(cloud(w,h,seed,sx,sy),lo,hi)
    save(np.ones((h,w,3))*np.array(col),a/a.max(),name,50,1,100)

im=load('piratas');gy,gx=np.mgrid[0:H0,0:W0];X=gx/W0*100;Y=gy/H0*100
p=lambda L:[(40+x*.04071,10+y*.05462) for x,y in L]
m=poly(p([(700,25),(738,25),(745,110),(800,140),(805,270),(850,290),(858,150),(885,150),(890,285),(960,300),(1015,305),(1020,330),(1030,440),(1035,540),(1075,540),(1110,570),(1112,720),(1085,800),(1030,860),(1015,893),(490,893),(470,800),(440,745),(355,750),(355,728),(420,725),(380,675),(400,650),(425,570),(465,480),(470,370),(480,250),(555,240),(560,155),(585,155),(590,235),(625,240),(615,130),(690,110)]))
m=N.gaussian_filter(N.binary_dilation(m>.5,iterations=12).astype(float),3.5)*(1-sm(Y,57.7,58.7))
cut(im,m,'piratas-navio.webp',64,1,45)
m=(1-sm(X,25,31))*sm(Y,17,25)*(1-sm(Y,50,55.5))
k=int(.05*W0);y0,y1,x1=int(.17*H0),int(.555*H0),int(.341*W0)
# the sky carries on past the edge of the picture, for the drift to bring in
save(np.hstack([im[y0:y1,k:0:-1],im[y0:y1,:x1]]),np.hstack([m[y0:y1,k:0:-1],m[y0:y1,:x1]]),'piratas-nuvens.webp',60,.6)
print('left',-k/W0*100,'top',y0/H0*100,'w',(x1+k)/W0*100,'h',(y1-y0)/H0*100)
# the light the water throws back
L=lum(im);d=N.gaussian_filter(L,.5)-N.gaussian_filter(L,(4,14));warm=im[...,0]-im[...,2]
w=sm(Y,57.9,58.7)*(1-sm(Y,61.2,62.2))*sm(X,33,38);a=.8*(1-np.exp(-np.clip(d/13-.06,0,None)*1.1))*w*sm(N.gaussian_filter(warm,2),4,20)
gl=const((255,196,122));gl+=np.clip(d/30,0,1)[...,None]*np.array([0,28,60]);n=cloud(W0//4,H0//4,9,7,2);n=np.asarray(Image.fromarray((n*255).astype(np.uint8)).resize((W0,H0),3))/255.;md=np.median(n)
y0,y1,x0,x1=int(.578*H0),int(.624*H0),int(.33*W0),int(1*W0)
for i,s in((1,sm(n,md-.05,md+.05)),(2,1-sm(n,md-.05,md+.05))):
    save(gl[y0:y1,x0:x1],(a*s)[y0:y1,x0:x1],f'piratas-reflexo-{i}.webp',40,.75,88)
# a line of foam
h,w=44,1200;g=np.random.default_rng(5);y=np.arange(h)[:,None];x=np.arange(w)
def wob(s,k):n=N.gaussian_filter1d(g.normal(size=w),s);return n/n.std()*k
c=20+wob(110,4)+wob(28,1.4);t=1.5+np.clip(wob(30,.9)+.6,0,3)
a=np.exp(-((y-c)/t)**2)*(.55+.45*np.clip(wob(18,.6)+.5,0,1))
c2=c-5-abs(wob(50,3));a=np.maximum(a,np.exp(-((y-c2)/1.1)**2)*.55*np.clip(wob(25,.8)+.3,0,1))
a=np.maximum(a,.28*sm(y,c-15,c)*(y<c))
a*=np.clip(.75+N.gaussian_filter(g.normal(size=(h,w)),(.7,1.6))*1.2,0,1)*sm(x,0,190)*(1-sm(x,w-190,w))
save(np.ones((h,w,3))*np.array([232,214,186]),a/a.max(),'piratas-espuma.webp',50,1,60)
puffq('piratas-bruma.webp',(226,178,112),21,300,110,40,13)
