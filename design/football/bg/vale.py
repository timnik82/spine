import sys,os; sys.path.insert(0,'mock')
import photo
TITLE='Vale sombrio'; PITCH='background:none'
def pic(uri,pos,inner): return f'<div class="pic" style="--q:{pos}"><img alt="" loading="lazy" src="{uri}">{inner}</div>'
CSS=photo.css('vale').replace('#v-vale img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:var(--p) 100%}','''#v-vale .pic{--w:max(100vw,134.2vh);--h:max(100vh,74.52vw);position:absolute;width:var(--w);height:var(--h);left:calc((100vw - var(--w))*var(--q));bottom:0}#v-vale .pic>img,#v-vale .pic>svg{position:absolute;inset:0;width:100%;height:100%}
#v-vale .pic>.wn{left:43.945%;top:0;width:56.055%;height:58.98%;animation:vale-w 3.1s ease-in-out infinite alternate}#v-vale .pic>.w1x{animation-duration:4.7s;animation-delay:-2s}#v-vale .pic>.w2x{animation-duration:2.3s;animation-delay:-1s}@keyframes vale-w{0%{opacity:.05}35%{opacity:.75}50%{opacity:.4}70%{opacity:.95}100%{opacity:.25}}
#v-vale .lt{opacity:0;animation:vale-l 17s linear -4s infinite}@keyframes vale-l{0%,70%{opacity:0}70.6%{opacity:.95}72%{opacity:.25}73.4%{opacity:.7}78%,100%{opacity:0}}
#v-vale .pr{animation:vale-p 58s linear infinite}@keyframes vale-p{0%{transform:translateX(26.5%);opacity:0}4%{opacity:1}94%{opacity:1}100%{transform:translateX(0);opacity:0}}
@media(prefers-reduced-motion:reduce){#v-vale .wn,#v-vale .lt,#v-vale .pr{animation:none}}''')
BOLT='M1010,150 L990,205 L1006,232 L972,290 L992,312 L958,372 L974,392 L946,452 L952,500'
def scene():
  uri=photo.extend('gen/castle.jpg',1290)[0]
  wins=''.join(f'<img class="wn w{k}x" alt="" loading="lazy" src="img/win{k}.webp">' for k in range(3))
  light=f'''<svg class="lt" viewBox="0 0 2048 1526"><defs><radialGradient id="vale-g"><stop offset="0" stop-color="#e6f0ff" stop-opacity=".85"/><stop offset=".45" stop-color="#a9c4ea" stop-opacity=".3"/><stop offset="1" stop-color="#8fb0e0" stop-opacity="0"/></radialGradient></defs><ellipse cx="960" cy="300" rx="760" ry="380" fill="url(#vale-g)"/><g fill="none" stroke-linejoin="bevel"><path d="{BOLT}" stroke="#bcd4ff" stroke-opacity=".35" stroke-width="16"/><path d="{BOLT}" stroke="#fff" stroke-width="4"/><path d="M972,290 L930,330 L936,350 L906,392 M958,372 L996,420 L990,446" stroke="#e8f1ff" stroke-width="2"/></g></svg>'''
  lamp=''.join(f'<g transform="translate({1405+i*17} {y})"><circle r="15" fill="#ffb45a" fill-opacity=".16"/><circle r="6.500" fill="#ffbe6a" fill-opacity=".45"/><circle r="2.600" fill="#fff0cf"/><path d="M4,-2 q3,-5 6,0 l1.500,11 h-9Z" fill="#0a0d13"/></g>' for i,y in enumerate((546,545,546,544,545,546)))
  proc=f'<svg class="pr" viewBox="0 0 2048 1526">{lamp}</svg>'
  return photo.scene(uri,'78%').replace(f'<img alt="" loading="lazy" src="{uri}" style="--p:78%">',pic(uri,'.78',light+wins+proc))
