import re,random,sys
sys.path.insert(0,'mock')
from crowd import scene,night,day
import importlib.util,os
import cameos
def load(k):
  sp=importlib.util.spec_from_file_location('bg_'+k,f'bg/{k}.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return (k,m.TITLE,m.scene(),m.PITCH,getattr(m,'CSS',''))
G=lambda a,b:f'background:repeating-linear-gradient(90deg,{a} 0 12.5%,{b} 12.5% 25%)'
BASE=[('adeptos','Estádio cheio',scene,G('#2f9e4f','#278a44')),('noite','Final à noite',night,G('#1f7a48','#1a6b40')),('bairro','Campo do bairro',day,G('#4cb84f','#41a846'))]
NEW=['fdinos','fselva','fgelo','fpirata','flua','festadio','fmar','fsub','flisboa','castelo','vale','raman','submarino','laboratorio','pirata','dinos','lua','selva','mar','gelo','lisboa']
if len(sys.argv)>1: SC=[load(sys.argv[1])]; OUT=f'bg/{sys.argv[1]}.html'
else: SC=[(k,t,f(),p,'') for k,t,f,p in BASE]+[load(k) for k in NEW if os.path.exists(f'bg/{k}.py') and k not in os.environ.get('SKIP','').split(',')]; OUT='mock/index.html'
svg=open('anim/superhomem.svg').read()
svg=re.sub(r'@media\(prefers-reduced-motion:reduce\)\{\*\{animation:none!important\}\}','',svg)
svg=svg.replace('viewBox="0 0 1024 1024"','id="boy" role="img" aria-label="Futebolista a fazer o super-homem" viewBox="8 238 1010 650"')
random.seed(4)
cols=['#d7263d','#f4f1e8','#ffd23f','#6f8fe0','#eeb48c','#8c5a3c']
crowd=''.join(f'<circle cx="{x*50+(25 if y%2 else 0)+random.randint(-5,5)}" cy="{y*44+20}" r="13" fill="{random.choice(cols)}"/>' for y in range(5) for x in range(12))
html='''<!DOCTYPE html><html lang="pt"><head><meta charset="utf-8"><title>Super-homem em ecrã inteiro</title>
<meta name="claude:search" content="Full-screen exercise screen mock-up in Portuguese. A comic-style footballer on a mat in a stadium alternates arms and legs in front of one of many funny selectable worlds, from a wizard castle to the Moon, with surprise visitors running past, while a very large counter adds each repetition. Pause, restart and watch the ball row fill up. Workout screen, exercise timer prototype.">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lilita+One&family=Nunito:wght@800&display=swap">
<style>
*{box-sizing:border-box;min-width:0}
html,body{height:100%;margin:0}
body{--ink:#17121c;background:#1d2a5b;color:#fff;font:800 18px/1.25 Nunito,Arial,sans-serif;overflow:hidden;-webkit-user-select:none;user-select:none}
#sky,#pitch{position:fixed;left:0;right:0}
#sky{top:0;height:62%}
#sky{overflow:hidden}.v{position:absolute;inset:0;display:none}/*SCENES*//*CAM*/
#v-adeptos::after{content:"";position:absolute;inset:0;background:linear-gradient(#131c42cc,#131c4200 62%)}
.tw{animation:tw 1.6s ease-in-out infinite alternate}@keyframes tw{to{opacity:.35}}
@media(orientation:landscape){[data-v="bairro"] #who{background:#17121ccc;padding:6px 14px;border-radius:14px}}
#pick{position:absolute;z-index:2;left:50%;transform:translateX(-50%);top:calc(max(22px,env(safe-area-inset-top)) + 46px);display:flex;gap:6px}
#pick button{min-height:44px;width:44px;padding:0;font-size:20px;border-width:3px;border-radius:12px;flex:none;opacity:.85}#pick{align-items:center}#bn{font-size:16px;line-height:1.1;text-align:center;width:92px;-webkit-text-stroke:.22em var(--ink);paint-order:stroke fill}
#sky svg{position:absolute;inset:0;width:100%;height:100%;display:block}
.fan{animation:bob 2.6s ease-in-out infinite alternate}.f10{animation-delay:-1.3s}.f01{animation-delay:-.7s}.f11{animation-delay:-2s}
@keyframes bob{to{transform:translateY(-.7%)}}
.goal .fan{animation:jump .42s cubic-bezier(.2,.7,.4,1) infinite alternate}.goal .f10,.goal .f01{animation-delay:-.21s}
@keyframes jump{to{transform:translateY(-3.2%)}}
#conf{position:fixed;inset:0;pointer-events:none;overflow:hidden}#conf i{position:absolute;top:-30px;width:12px;height:20px;animation:fall linear 2 both}
@keyframes fall{to{transform:translateY(110vh) rotate(900deg)}}
@media(prefers-reduced-motion:reduce){.fan,.goal .fan,.tw,#conf i{animation:none}}
#pitch{top:58%;bottom:0;border-top:6px solid #fff;background:repeating-linear-gradient(90deg,#2f9e4f 0 12.5%,#278a44 12.5% 25%)}
main{position:fixed;inset:0;display:grid;grid-template:auto minmax(0,1fr) auto/minmax(0,1fr) minmax(0,1fr);padding:max(20px,env(safe-area-inset-top)) max(24px,env(safe-area-inset-right)) max(20px,env(safe-area-inset-bottom)) max(24px,env(safe-area-inset-left));gap:8px 16px}
h1,#n,#cue,button{font-family:"Lilita One","Arial Black",sans-serif;font-weight:400}
h1{grid-column:1/-1;margin:0;font-size:clamp(24px,4vmin,36px);line-height:1.1;text-align:center;position:absolute;-webkit-text-stroke:.18em var(--ink);paint-order:stroke fill;left:0;right:0;top:max(22px,env(safe-area-inset-top))}
#score{padding-top:clamp(28px,5vmin,48px);line-height:.9}
#n{font-size:clamp(120px,30vmin,300px);-webkit-text-stroke:.07em var(--ink);paint-order:stroke fill;font-variant-numeric:tabular-nums}
#n small{font-size:.4em}
#side{padding-top:clamp(44px,8vmin,80px);text-align:right;font-size:clamp(20px,4vmin,36px)}
#cue{font-size:clamp(42px,10vmin,100px);line-height:1;color:#ffd23f;-webkit-text-stroke:.09em var(--ink);paint-order:stroke fill;margin-bottom:.12em}
#stage{grid-column:1/-1;display:flex;align-items:flex-end;justify-content:center;min-height:0}
#boy{width:100%;height:100%;max-height:100%;display:block}
footer{grid-column:1/-1;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
#balls{display:flex;gap:clamp(4px,1vmin,10px)}
#balls svg{width:clamp(28px,6.4vmin,58px);height:auto;opacity:.32}
#balls svg.on{opacity:1}
#who{display:inline-block;white-space:pre-line;-webkit-text-stroke:.22em var(--ink);paint-order:stroke fill}
.b{display:flex;gap:12px;margin-left:auto}
button{min-height:60px;padding:0 26px;font-size:24px;border:4px solid var(--ink);border-radius:18px;background:#fff;color:var(--ink);cursor:pointer;touch-action:manipulation}
[hidden]{display:none!important}#snd{padding:0;width:60px;flex:none;display:grid;place-items:center}#snd .on,#snd[aria-pressed=true] .off{display:none}#snd[aria-pressed=true] .on{display:inline}#snd[aria-pressed=true]{background:#ffd23f}#go{background:#ffd23f;min-width:160px}
button:focus-visible{outline:4px solid #fff;outline-offset:3px}
/* wide: the numbers move into the corners and the player takes the full height */
@media(orientation:landscape){#stage{grid-row:1/3;grid-column:1/-1;padding-top:8vh}#score,#side{grid-row:1;z-index:1}#score{grid-column:1}#side{grid-column:2}footer{grid-row:3}#n{font-size:clamp(90px,27vh,260px)}#cue{font-size:clamp(36px,9vh,90px)}}
@media(max-width:480px){#pick{top:190px}.b button{padding:0 8px;font-size:20px;min-width:0!important}}@media(orientation:portrait){footer{flex-direction:column;flex-wrap:nowrap;gap:18px}#balls{width:100%;justify-content:space-between}#balls svg{width:11%}.b{margin:0;width:100%}button{flex:1}}
</style></head><body>
<div id="sky" aria-hidden="true">CROWD</div>
<div id="pitch" aria-hidden="true"></div><div id="cam" aria-hidden="true"></div>TEMPLATES
<main><h1>Super-homem</h1><div id="pick" role="group" aria-label="Fundo"><button id="bp" aria-label="Fundo anterior">‹</button><span id="bn" aria-live="polite"></span><button id="bx" aria-label="Fundo seguinte">›</button></div>
<div id="score" aria-live="polite"><span id="n">0<small>/8</small></span></div>
<div id="side"><div id="cue">Prepara</div><span id="who">De mãos e joelhos</span></div>
<div id="stage">SVG</div>
<footer><div id="balls" aria-hidden="true"></div><div class="b"><button id="snd" aria-pressed="false" aria-label="Som dos animais"><svg viewBox="0 0 32 32" width="30" height="30" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M4,12 v8 h6 l8,6 V6 l-8,6Z" fill="currentColor"/><path class="on" d="M22,11 q4,5 0,10 M26,7 q7,9 0,18"/><path class="off" d="M23,12 l7,8 M30,12 l-7,8"/></svg></button><button id="again">Recomeçar</button><button id="go">Pausar</button></div></footer></main><div id="conf" aria-hidden="true"></div>
<script>{
const $=i=>document.getElementById(i),REPS=8,LOOP=11000
$('balls').innerHTML=Array(REPS).fill('<svg viewBox="-34 -34 68 68"><circle r="30" fill="#fff" stroke="#17121c" stroke-width="5"/><path d="M0,-13L12,-4 8,11 -8,11 -12,-4Z" fill="#17121c"/><path d="M0,-13V-29M12,-4L28,-9M8,11L17,25M-8,11L-17,25M-12,-4L-28,-9" stroke="#17121c" stroke-width="4"/></svg>').join('')
let last=0,tm=0
const cheer=ms=>{$('sky').classList.add('goal');clearTimeout(tm);if(ms)tm=setTimeout(()=>$('sky').classList.remove('goal'),ms)}
const party=()=>$('conf').innerHTML=Array.from({length:44},(_,i)=>`<i style="left:${(i*37)%100}%;background:${['#ffd23f','#fff','#d7263d','#6f8fe0'][i%4]};animation-duration:${2.6+(i%7)*.35}s;animation-delay:${(i%11)*.18}s"></i>`).join('')
const anims=$('boy').getAnimations({subtree:true})
let run=true,done=false,shown=''
const time=()=>Number(anims[0]?.currentTime||0)
function draw(){
  const t=time(),c=t/LOOP,f=c%1,h=f%.5,n=Math.min(REPS,Math.floor(c+.04))
  if(n>=REPS&&!done){done=true;run=false;anims.forEach(a=>a.pause())}
  if(n>last)done?(cheer(),party()):cheer(1900)
  last=n
  const right=f<.5
  const cue=done?'Golo!':h<.03||h>=.46?'Prepara':h<.17?'Expira':h<.31?'Mantém':'Inspira'
  const who=done?'Muito bem, terminaste!':(right!==(h>=.46))?'Braço direito\\nPerna esquerda':'Braço esquerdo\\nPerna direita'
  const key=[n,cue,who,run].join()
  if(key!==shown){shown=key
    $('n').firstChild.data=n;$('cue').textContent=cue;$('who').textContent=who
    ;[...$('balls').children].forEach((b,i)=>b.classList.toggle('on',i<n))
    $('go').textContent=run?'Pausar':'Continuar';$('go').hidden=done}
  requestAnimationFrame(draw)}
const L=LIST;let cur=0,vis=null,wait=4
const pick=i=>{vis?.cancel();wait=3;cur=(i+L.length)%L.length;document.body.dataset.v=L[cur][0];$('bn').textContent=L[cur][1];try{localStorage.fundo=L[cur][0]}catch{}}
$('bp').onclick=()=>pick(cur-1);$('bx').onclick=()=>pick(cur+1)
const at=k=>L.findIndex(x=>x[0]===k)
// Shuffled bag of the realistic worlds: none repeats until all were shown, and a new bag never opens with the last one shown
const REAL=REALN;let bag=[]
function next(){
  let last='';try{bag=bag.length?bag:JSON.parse(localStorage.saco||'[]').filter(k=>REAL.includes(k));last=localStorage.fundo||''}catch{}
  if(!bag.length){bag=[...REAL];for(let i=bag.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[bag[i],bag[j]]=[bag[j],bag[i]]}
    if(bag[0]===last)bag.push(bag.shift())}
  const k=bag.shift();try{localStorage.saco=JSON.stringify(bag)}catch{}
  pick(at(k))}
at(location.hash.slice(1))>=0?pick(at(location.hash.slice(1))):next()
/*CAMJS*/
$('go').onclick=()=>{run=!run;vis&&(run?vis.play():vis.pause());anims.forEach(a=>run?a.play():a.pause())}
$('again').onclick=()=>{next();last=0;clearTimeout(tm);$('sky').classList.remove('goal');$('conf').innerHTML='';done=false;run=true;anims.forEach(a=>{a.currentTime=0;a.play()})}
draw()
}</script></body></html>'''
skies=''.join(f'<div class="v" id="v-{k}">{h}</div>' for k,t,h,p,c in SC)
SC.sort(key=lambda x:0 if x[0]=='vale' else 1 if x[0]=='raman' or x[0] in('fdinos','fselva','fgelo','fpirata','flua','festadio','fmar','fsub','flisboa') else 2)
css=''.join(f'[data-v="{k}"] #v-{k}{{display:block}}[data-v="{k}"] #pitch{{{p}}}{c}' for k,t,h,p,c in SC)
import json
out=html.replace('/*SCENES*/',css).replace('/*CAM*/',cameos.CSS).replace('TEMPLATES',cameos.defs()).replace('/*CAMJS*/',cameos.js()).replace('REALN',json.dumps([k for k,*_ in SC if k in('vale','raman') or (k[0]=='f')] or [SC[0][0]])).replace('LIST',json.dumps([[k,t] for k,t,*_ in SC],ensure_ascii=False)).replace('CROWD',skies).replace('SVG</div>',svg+'</div>')
open(OUT,'w').write(out); print(OUT,len(out))
