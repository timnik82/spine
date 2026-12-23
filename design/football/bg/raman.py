# Raman laboratory: one path-traced still (raman_3d.py + raman_grade.py) with a vector monitor on top
import base64,json,sys,os
sys.path.insert(0,'bg')
import raman_scr as SC
TITLE='Laboratório Raman'
D='bg/raman_img/'; b64=lambda f:'data:image/webp;base64,'+base64.b64encode(open(D+f,'rb').read()).decode()
J=json.load(open(D+'info.json'))
PITCH="border-top-color:transparent;background:linear-gradient(#0b0f15 0,#111822 12%,#17202c 45%,#0d131b 100%)"
if os.path.exists(D+'floor.webp'): PITCH=f"border-top-width:0;background:#0d1219 url({b64('floor.webp')}) 50% 0/cover no-repeat"
CSS='''#v-raman svg.raman-s{background:#0c1219}
#v-raman .raman-c{animation:raman-scan 18s linear infinite}
#v-raman .raman-b{animation:raman-beam 5.3s ease-in-out infinite}
#v-raman .raman-l{animation:raman-led 2.4s steps(1,end) infinite}
@keyframes raman-scan{0%{transform:translateX(0)}34%,100%{transform:translateX(474px)}}
@keyframes raman-beam{0%,100%{opacity:.10}23%{opacity:.26}41%{opacity:.14}68%{opacity:.30}}
@keyframes raman-led{0%,70%{opacity:0}71%,100%{opacity:.85}}
@media(max-width:480px){#v-raman svg.raman-s{left:-82%;width:182%}}
@media(prefers-reduced-motion:reduce){#v-raman .raman-c,#v-raman .raman-b,#v-raman .raman-l{animation:none}#v-raman .raman-c{display:none}#v-raman .raman-b{opacity:.2}}'''
def scene():
  (x0,y0),(x1,y1),_=J['screen']; w,h=x1-x0,y1-y0
  P=J['path'][:-1]; ox,oy=J['obj']
  beam='M'+'L'.join(f'{x:g} {y:g}' for x,y in P)
  mon=(f'<svg class="raman-m" x="{x0:g}" y="{y0:g}" width="{w:g}" height="{h:g}" viewBox="0 0 800 450" preserveAspectRatio="none" style="position:static;overflow:hidden">'
    +SC.static()+f'<path d="{SC.trace()}" fill="none" stroke="#7df0a0" stroke-width="3" stroke-linejoin="round"/><g {SC.FF}>{SC.labels()}</g>'
    +f'<svg x="68" y="44" width="468" height="304" viewBox="68 44 468 304" style="position:static;overflow:hidden"><g class="raman-c"><rect x="68" y="44" width="472" height="304" fill="#0d161e"/><path d="M68 66V348" stroke="#7df0a0" stroke-width="1.5" opacity=".45"/></g></svg></svg>')
  led=''.join(f'<circle cx="{p[0]:g}" cy="{p[1]:g}" r="4.5"/>' for p,c in J['leds'][1::3] if c[1]==1 and p[1]>0)
  return (f'<svg class="raman-s" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice"><image href="{b64("scene.webp")}" width="1600" height="1000" preserveAspectRatio="none"/>'
    f'<g class="raman-b" opacity=".2" fill="none" stroke="#5dff7c" stroke-linejoin="round"><path d="{beam}" stroke-width="2"/><circle cx="{ox:g}" cy="{oy:g}" r="9" fill="#5dff7c" fill-opacity=".35" stroke="none"/></g>'
    f'<g class="raman-l" fill="#062011" opacity="0">{led}</g>{mon}</svg>')
