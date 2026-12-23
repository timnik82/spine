import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
im=Image.open('mock/img/castle.webp').convert('RGB'); a=np.asarray(im,float); print(im.size)
r,g,b=a[...,0],a[...,1],a[...,2]
m=(r>95)&(r-b>45); m[:,:900]=False; m[900:]=False
m=nd.binary_dilation(m,iterations=1); L,n=nd.label(m); print('windows',n)
rng=np.random.default_rng(3); grp=rng.integers(0,3,n+1)
for k in range(3):
  mk=((grp[L]==k)&(L>0)).astype(float); so=np.clip(nd.gaussian_filter(mk,1.2)*1.1+nd.gaussian_filter(mk,9)*1.6,0,1)
  o=np.zeros(a.shape[:2]+(4,),'uint8'); o[...,0]=255;o[...,1]=188;o[...,2]=96;o[...,3]=(so*235).astype('uint8')
  Image.fromarray(o).crop((900,0,2048,900)).save(f'mock/img/win{k}.webp',quality=70,method=6)
d=im.copy(); D=ImageDraw.Draw(d)
for x in range(0,2048,200): D.line((x,0,x,1526),fill=(255,0,0)); D.text((x+3,3),str(x),fill=(255,255,0))
for y in range(0,1526,100): D.line((0,y,2048,y),fill=(255,0,0)); D.text((3,y+3),str(y),fill=(255,255,0))
d.resize((1366,1018)).save('mock/grid.png')
