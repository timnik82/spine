import sys;sys.path.insert(0,'../scene-lua')
from lib import *
# rays inside the window (over ellipse box): parallel shafts leaning like the painted ones
w,h=280,320;Y,X=np.mgrid[0:h,0:w]/np.array([h,w]).reshape(2,1,1)
for k,seed in ((1,3),(2,8)):
    r=np.random.default_rng(seed);p=X+(.42+.10*(X-.5))*(Y)
    g=np.linspace(0,1.7,1701);pr=np.zeros_like(g)
    for c in np.arange(.1,1.6,.17):
        c+=r.uniform(-.05,.05);pr+=r.uniform(.3,1)*np.exp(-((g-c)/r.uniform(.015,.05))**2)
    a=np.interp(p,g,pr/pr.max());a*=(1-smooth(.35,1,Y))*smooth(0,.08,Y)*smooth(0,.15,X)*(1-smooth(.85,1,X))
    saveA((205,255,250),nd.gaussian_filter(a,1.2)*.5,f'submarino-raios-{k}.webp',50,88)
saveA((222,255,252),bubbles(70,250,[(35,22,6),(24,48,3.5),(44,70,7.5),(30,96,4.5),(47,110,3),(26,136,8.5),(42,162,5),(33,186,3.2),(38,214,6.5),(24,236,3.5)]),'submarino-bolhas.webp',50,80)
# teal light of the water on the carpet x 52-94 %, y 61-88 %, and on the wood
w,h=480,230
for k,t,rot in ((1,23.,.5),(2,37.3,-.5)):
    Y,X=np.mgrid[0:h,0:w];x=52+X/w*42;y=61+Y/h*27
    z=1/((y-46)/52);U=(x-73)/100*z*3.6;V=z*2.5
    U=U+.1*np.sin(V*2.2+k);V=V+.1*np.sin(U*2.1+k)
    c=caustic(U*np.cos(rot)+V*np.sin(rot),-U*np.sin(rot)+V*np.cos(rot),t)
    c=np.clip(nd.gaussian_filter(c,(.6,1.0))*1.6-.16,0,1)*.85+.0
    f=np.exp(-(((x-73.5)/11)**2+((y-70)/7.5)**2))
    a=(.42*c+.20+.25*nd.gaussian_filter(c,7))*f*smooth(61,63.5,y)*smooth(52,57,x)*(1-smooth(88,94,x))*(1-smooth(80,88,y))
    saveA((84,222,214),a*.62,f'submarino-reflexo-{k}.webp',45,85)
Y,X=np.mgrid[0:200,0:240];U=X/70;V=Y/95
c=caustic(U+.07*np.sin(V*7),V*.8+.07*np.sin(U*6),23.);c=np.clip(nd.gaussian_filter(c,1.0)*1.6-.16,0,1)
f=np.exp(-(((X-120)/62)**2+((Y-100)/52)**2))*smooth(0,20,X)*smooth(0,20,Y)*smooth(0,20,240-X)*smooth(0,20,200-Y)
saveA((70,190,186),(.5*c+.12+.3*nd.gaussian_filter(c,6))*f*.5,'submarino-reflexo-3.webp',45,70)
