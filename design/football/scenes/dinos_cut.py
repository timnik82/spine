import sys;sys.path.insert(0,'/tmp/claude-0/s/989853249996/scratchpad/scene-tools')
from lib import *
def puffq(name,col,seed,w=240,h=150,sx=26,sy=20,lo=.18,hi=.8):
    yy,xx=np.mgrid[-1:1:h*1j,-1:1:w*1j];a=sm(1-np.hypot(xx,yy),0,.75)*sm(cloud(w,h,seed,sx,sy),lo,hi)
    save(np.ones((h,w,3))*np.array(col),a/a.max(),name,50,1,100)


im=load('dinossauros');gy,gx=np.mgrid[0:H0,0:W0];X=gx/W0*100;Y=gy/H0*100
p=lambda L:[(50+x*.03757,8+y*.05042) for x,y in L]
R=lambda x,y:np.hypot(gx-(50+x*.03757)/100*W0,gy-(8+y*.05042)/100*H0)
# neck
m=poly(p([(103,392),(140,364),(200,368),(262,405),(325,466),(390,530),(450,556),(500,580),(480,680),(425,672),(395,655),(338,605),(285,545),(232,482),(190,448),(120,444),(103,420)]))
m=N.gaussian_filter(N.binary_dilation(m>.5,iterations=5).astype(float),3.5)*sm(R(462,625),35,105)
cut(im,m,'dinossauros-pescoco.webp',80)
# the small one on the left
m=poly(p([(206,716),(225,696),(262,694),(290,714),(312,730),(296,775),(270,776),(248,752),(212,748)]))
m=N.gaussian_filter(N.binary_dilation(m>.5,iterations=3).astype(float),2)*sm(R(304,748),14,40)
cut(im,m,'dinossauros-cabeca.webp',80)
# plume
q=p([(560,95),(700,95),(930,170),(985,250),(965,372),(934,381),(903,381),(860,340),(760,290),(600,250),(540,180)])
m=N.gaussian_filter(poly(q),16)*(1-sm(Y+0*X,26.6,27.2))
# keep the smoke and only a little of the sky round it
cut(im,m,'dinossauros-fumo.webp',70,.8)
print('smoke colour',im[int(.235*H0),int(.8455*W0)],im[int(.21*H0),int(.835*W0)])
# glints
L=lum(im);d=N.gaussian_filter(L,.8)-N.gaussian_filter(L,(1.8,6));lo=N.gaussian_filter(L,(4,10))
w=sm(lo,105,140)*sm(Y,49.3,50.4)*(1-sm(Y,57.5,60))*sm(X,30,38)*(1-sm(X,94,98))
a=.9*(1-np.exp(-np.clip(d/5-.1,0,None)*1.2))*w*N.gaussian_filter(sm(N.grey_erosion(N.gaussian_filter(L,2.5),size=(17,23)),88,118),4)
n=cloud(W0//4,H0//4,4,10,4);n=np.asarray(Image.fromarray((n*255).astype(np.uint8)).resize((W0,H0),3))/255.
md=np.median(n)
for i,s in((1,sm(n,md-.06,md+.06)),(2,1-sm(n,md-.06,md+.06))):
    # one common box, so that both share their css
    aa=a*s;y0,y1,x0,x1=int(.493*H0),int(.60*H0),int(.30*W0),int(.98*W0)
    save(const((255,247,220))[y0:y1,x0:x1],aa[y0:y1,x0:x1],f'dinossauros-brilho-{i}.webp',40,.75,85)
# light from the upper right
h,w=300,400;yy,xx=np.mgrid[0:h,0:w];xx=w-xx;r=np.hypot(xx,yy*1.15)/w;an=np.degrees(np.arctan2(yy*1.15,xx))
g=np.random.default_rng(6);t=np.linspace(0,90,900);z=N.gaussian_filter(g.normal(size=900),24);z/=z.std();z2=N.gaussian_filter(g.normal(size=900),8);z2/=z2.std()
a=np.interp(an,t,np.clip(z*.6+z2*.2+.25,0,None))*sm(an,14,34)*sm(-an,-84,-60)*sm(r,.05,.3)*sm(-r,-1,-.35)
save(np.ones((h,w,3))*np.array([255,226,172]),a/a.max(),'dinossauros-raios.webp',50,1,95)
puffq('dinossauros-nevoa.webp',(236,206,160),23,300,110,46,20,.05,.95)
puffq('dinossauros-puff.webp',(116,97,78),7,150,150,16,16,.1,.7)
