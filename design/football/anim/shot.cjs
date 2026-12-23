const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const mode=process.argv[2];const b=await chromium.launch();const S=mode=='sheet'?520:900;const p=await b.newPage({viewport:{width:S,height:S}});
await p.setContent('<style>body{margin:0;background:#fff}svg{width:100vw;display:block}</style>'+fs.readFileSync('anim/superhomem.svg','utf8'));
await p.evaluate(()=>document.getAnimations().forEach(a=>a.pause()));
const ts=mode=='sheet'?[0,1.1,2.5,4.3,5.6,6.4,6.7,8,9.8]:[...Array(330)].map((_,i)=>i/30);
fs.mkdirSync('anim/f',{recursive:true});let i=0;
for(const t of ts){await p.evaluate(t=>document.getAnimations().forEach(a=>a.currentTime=t*1000),t);await p.screenshot({path:`anim/f/${mode}${String(i++).padStart(3,'0')}.png`})}
await b.close()})()
