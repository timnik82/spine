# tone mapping, bloom, haze, grain.  usage: raman_grade.py in.npy out.png
import numpy as np,sys
from PIL import Image
a=np.load(sys.argv[1]).astype(np.float32); H,W,_=a.shape; s=W/1920; rng=np.random.default_rng(1)
def blur(x,r):
  k=np.exp(-np.arange(-int(3*r)-1,int(3*r)+2)**2/(2*r*r)); k/=k.sum(); n=len(k)//2
  for ax in(0,1):
    y=np.pad(x,[(n,n) if i==ax else (0,0) for i in range(3)],mode='edge'); F=np.fft.rfft(y,axis=ax); sh=[1,1,1]; sh[ax]=-1; L=y.shape[ax]
    y=np.fft.irfft(F*np.fft.rfft(np.roll(np.pad(k,(0,L-len(k))),-n)).reshape(sh),L,axis=ax); x=np.take(y,range(n,L-n),axis=ax)
  return x
hi=np.clip(a-.9,0,14)
a=a+.10*blur(hi,2.2*s)+.035*blur(hi,8*s)+.030*blur(hi,30*s)+.012*blur(hi,90*s)
a=a+np.array([.0045,.0075,.0125])                       # light haze
EV=float(sys.argv[3]) if len(sys.argv)>3 else 1.35
x=a*EV; x=x*np.array([.97,1.0,1.05])
x=np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)    # filmic curve
x=np.where(x<=.0031308,x*12.92,1.055*np.maximum(x,1e-9)**(1/2.4)-.055)
yy,xx=np.mgrid[0:H,0:W]; v=1-.22*np.clip((((xx/W-.52)/.62)**2+((yy/H-.52)/.70)**2),0,1.4)[...,None]
g=rng.normal(0,1,(H,W,1)); g=blur(g,.6)*1.9; x=x*v+g*0.0068*(1-.5*x)
Image.fromarray((np.clip(x,0,1)*255+.5).astype(np.uint8)).save(sys.argv[2])
