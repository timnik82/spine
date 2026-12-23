# monitor picture as SVG (viewBox 800x450): graphene monolayer on SiO2/Si, 532 nm
import math,random
X0,X1,Y0,Y1=66,534,66,350; A,B=1200,2900
px=lambda s:X0+(s-A)/(B-A)*(X1-X0)
lor=lambda s,c,w,h:h/(1+((s-c)/(w/2))**2)
BL=.035
def I(s): return BL+lor(s,1583,14,.36)+lor(s,2678,29,.86)+lor(s,2455,45,.03)+lor(s,1450,40,.010)
py=lambda v:Y1-v*(Y1-Y0)*.97
def pts():
  R=random.Random(9); o=[]; s=A
  while s<=B: o.append((px(s),py(I(s)+R.gauss(0,.0045)))); s+=(3 if 1550<s<1620 or 2610<s<2750 else 6.5)
  return o
def trace(): return 'M'+'L'.join(f'{x:.1f},{y:.1f}' for x,y in pts())
FF='font-family="Inter,Nunito,Arial,sans-serif" font-weight="600"'
def static():
  t=lambda x,y,s,f,c='#b9cbd8',a='middle',e='':f'<text x="{x}" y="{y}" font-size="{f}" fill="{c}" text-anchor="{a}" {e}>{s}</text>'
  o=f'<rect width="800" height="450" fill="#0d161e"/><rect width="800" height="40" fill="#182631"/><g {FF}>'
  o+=t(16,30,'Grafeno / SiO₂ / Si',25,'#dbe7ee','start')+t(784,30,'532 nm',25,'#6fe08a','end')
  for s in(1500,2000,2500): o+=f'<path d="M{px(s):.1f} {Y0}V{Y1}" stroke="#1d2f3b" stroke-width="1.5"/>'+t(round(px(s)),Y1+31,s,27)
  o+=f'<path d="M{X0} {Y0}V{Y1}H{X1}" fill="none" stroke="#7f97a6" stroke-width="2.5"/>'
  o+=t((X0+X1)/2,Y1+72,'Desvio Raman (cm⁻¹)',32,'#dbe7ee')+f'<text transform="translate(42 {(Y0+Y1)/2}) rotate(-90)" font-size="32" fill="#dbe7ee" text-anchor="middle">Intensidade (u.a.)</text>'
  o+=t(676,82,'Imagem ao vivo',25)+'<g transform="translate(77.5 14) scale(.9)">'
  o+='<rect x="540" y="86" width="246" height="246" fill="#6d5a8e"/><path d="M572 238L604 168 668 140 742 176 756 246 700 300 622 292Z" fill="#5a4a80"/><path d="M742 176L786 150V262L756 246Z" fill="#473a6c"/><path d="M553 110l9 4-5 6zM764 118l7 2-4 6zM566 306l6 3-6 4z" fill="#8f7fae"/>'
  o+='<circle cx="663" cy="218" r="15" fill="#39ff6a" opacity=".25"/><circle cx="663" cy="218" r="8" fill="#6dff8e" opacity=".6"/><circle cx="663" cy="218" r="4" fill="#efffee"/><path d="M724 320H774" stroke="#fff" stroke-width="5"/>'+t(746,309,'10 µm',24,'#fff')+'</g>'
  o+=t(565,360,'Objetiva 50×',26,a='start')+t(565,398,'CCD −70 °C',26,a='start')
  return o+'</g>'
def labels():
  t=lambda x,y,s:f'<text x="{x:.0f}" y="{y:.0f}" font-size="29" font-weight="700" fill="#ffd98a" text-anchor="middle">{s}</text>'
  return t(px(1583),py(.36+BL)-9,'G')+t(px(2678)-36,py(.86)+18,'2D')
if __name__=='__main__':
  open('bg/raman_img/screen.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="800" height="450">'+static()+f'<path d="{trace()}" fill="none" stroke="#7df0a0" stroke-width="3" stroke-linejoin="round"/><g {FF}>'+labels()+'</g></svg>')
