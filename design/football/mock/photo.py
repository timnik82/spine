# Turns one generated 16:9 picture into a full-screen scene: extends the foreground downwards, adds fog, birds and light twinkles
import numpy as np,base64,io
from PIL import Image,ImageFilter
def extend(src,y0,H=2050,zoom=1.75,blend=170,q=80,w=2048,dark=.8):
  im=Image.open(src).convert('RGB'); W,h=im.size; add=H-h
  strip=im.crop((0,y0,W,h)); need=add+blend; z=max(zoom,need/(h-y0))
  s=strip.resize((int(W*z),int((h-y0)*z)),Image.LANCZOS); x=(s.width-W)//2; s=s.crop((x,s.height-need,x+W,s.height)) if s.height>=need else s
  A=np.zeros((H,W,3),np.float32); A[:h]=np.asarray(im,np.float32); S=np.asarray(s,np.float32)
  t=np.linspace(0,1,blend)[:,None,None]; t=t*t*(3-2*t)
  A[h-blend:h]=A[h-blend:h]*(1-t)+S[:blend]*t; A[h:]=S[blend:]
  f=np.ones(H); f[h-blend:]=np.linspace(1,dark,H-h+blend); A*=f[:,None,None]
  o=Image.fromarray(A.clip(0,255).astype('uint8')).resize((w,round(H*w/W)),Image.LANCZOS)
  b=io.BytesIO(); o.save(b,'WEBP',quality=q,method=6); import os,re; n=re.sub(r'\W','',os.path.basename(src).split('.')[0]); open(f'mock/img/{n}.webp','wb').write(b.getvalue()); return f'img/{n}.webp',o
def scene(uri,pos,fog=True,birds=True,extra=''):
  h=f'<img alt="" loading="lazy" src="{uri}" style="--p:{pos}">'
  if fog: h+='<i class="fg a"></i><i class="fg b"></i>'
  if birds: h+='<svg class="bd" viewBox="0 0 120 50" fill="none" stroke="#0b0f16" stroke-width="2.4" stroke-linecap="round"><path d="M10,20 q6,-8 11,0 q5,-8 11,-1 M46,10 q5,-7 9,0 q4,-7 9,-1 M74,28 q6,-8 11,0 q5,-8 11,-1 M40,38 q4,-6 8,0 q4,-6 8,-1"/></svg>'
  return h+extra
def css(k): return f'''[data-v="{k}"] #sky{{height:100%}}[data-v="{k}"] #pitch{{display:none}}#v-{k} img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:var(--p) 100%}}
#v-{k} .fg{{position:absolute;left:-60%;width:220%;height:26%;top:36%;background:radial-gradient(closest-side,#c9d8ea55,#c9d8ea00) 0 0/50% 100%;animation:{k}-f 46s linear infinite}}#v-{k} .b{{top:46%;height:18%;opacity:.8;animation-duration:31s;animation-direction:reverse}}
@keyframes {k}-f{{to{{transform:translateX(50%)}}}}#v-{k} .bd{{inset:auto;width:clamp(70px,14vmin,130px);height:auto;top:27%;left:0;opacity:.8;animation:{k}-b 38s linear infinite}}@keyframes {k}-b{{from{{transform:translate(105vw,0)}}to{{transform:translate(-30vw,-9vh)}}}}
@media(prefers-reduced-motion:reduce){{#v-{k} .fg,#v-{k} .bd{{animation:none}}}}'''
