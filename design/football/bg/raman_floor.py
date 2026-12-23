# floor below the optical table: dark table side, then glossy epoxy floor with soft reflections
import numpy as np
from PIL import Image,ImageFilter
W,H=1200,900; y,x=np.mgrid[0:H,0:W].astype(np.float32); x/=W; y/=H; R=np.random.default_rng(4)
base=np.stack([.085+.050*y,.108+.060*y,.142+.072*y],-1)
g=lambda cx,cy,sx,sy:np.exp(-((x-cx)/sx)**2-((y-cy)/sy)**2)[...,None]
f=base+g(.20,.42,.30,.40)*[.035,.050,.070]+g(.76,.24,.13,.30)*[.012,.040,.045]+g(.55,.22,.05,.26)*[.004,.040,.018]
n=np.asarray(Image.fromarray((R.random((90,120))*255).astype(np.uint8)).resize((W,H),3)).astype(np.float32)/255-.5; f*=1+.10*n[...,None]
for u in(.18,.52,.86): f*=1-.0*x[...,None]
t=.085  # table side
side=np.stack([.030+0*x,.034+0*x,.042+0*x],-1)*(1+.5*(1-y/t))[...,None]; k=(1/(1+np.exp(-(y-t)*420)))[...,None]
sh=1-.38*np.exp(-np.maximum(y-t,0)/.10)[...,None]; o=side*(1-k)+f*sh*k
o[:3]=[.20,.23,.28]; o[3:6]=[.10,.12,.15]
o+=R.normal(0,.0065,(H,W,1)); Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8)).save('bg/raman_img/floor.webp',quality=88,method=6)
