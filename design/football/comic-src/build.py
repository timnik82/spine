import os
OUT='comic/'  # run from design/football: python3 comic-src/build.py
INK='#17121c'
SH='#1c0a3a'
V=dict(shirt='var(--shirt,#d7263d)',shirt2='var(--shirt2,#ffffff)',shorts='var(--shorts,#1d2a5b)',socks='var(--socks,#d7263d)',
 boots='var(--boots,#ffd23f)',skin='var(--skin,#eeb48c)',hair='var(--hair,#2e2430)')
class S:
  def __init__(s,pose,title):
    s.p='comic-%s-'%pose; s.t=title; s.defs=[]; s.b=[]; s.seen=set()
  def add(s,x): s.b.append(x)
  def g(s,label,tr=None): s.add('<g id="%s%s"%s>'%(s.p,label,' transform="%s"'%tr if tr else ''))
  def end(s): s.add('</g>')
  def part(s,n,d,col,inside='',over='',w=4.5,off=(2,3),join=''):
    i=s.p+n
    if n not in s.seen:
      s.seen.add(n)
      s.defs.append('<path id="%s" d="%s"/>\n<clipPath id="%s-clip"><use href="#%s"/></clipPath>'%(i,d,i,i))
    j=' stroke-linejoin="miter" stroke-miterlimit="9"' if join else ''
    s.add('<use href="#%s" transform="translate(%s %s)" fill="%s" stroke="%s" stroke-width="%s"%s/>'%(i,off[0],off[1],INK,INK,w+1.5,j))
    s.add('<use href="#%s" style="fill:%s"/>'%(i,V.get(col,col)))
    if inside: s.add('<g clip-path="url(#%s-clip)">%s</g>'%(i,inside))
    s.add('<use href="#%s" fill="none" stroke="%s" stroke-width="%s"%s/>'%(i,INK,w,j))
    if over: s.add(over)
  def digits(s,palm,fs,over='',col='skin'):
    # fs: list of (d,width): ink silhouettes first, then skin, so that everything fuses to one hand
    o=['<g fill="none" stroke="%s">'%INK]
    if palm:o.append('<path d="%s" fill="%s" stroke-width="9"/>'%(palm,INK))
    o+=['<path d="%s" stroke-width="%s"/>'%(d,w+8.5) for d,w in fs]
    o.append('</g><g style="fill:none;stroke:%s">'%V[col])
    if palm:o.append('<path d="%s" style="fill:%s;stroke:none"/>'%(palm,V[col]))
    o+=['<path d="%s" stroke-width="%s"/>'%(d,w) for d,w in fs]
    o.append('</g>'+over); s.add(''.join(o))
  def save(s,f):
    x='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" role="img" aria-label="%s" stroke-linejoin="round" stroke-linecap="round">
<defs>
<pattern id="%sdots" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="4.5" cy="4.5" r="2.5" fill="%s"/></pattern>
%s
</defs>
%s
</svg>
'''%(s.t,s.p,SH,'\n'.join(s.defs),'\n'.join(s.b))
    open(OUT+f,'w').write(x)
def dark(d,o=.27): return '<path d="%s" fill="%s" fill-opacity="%s"/>'%(d,SH,o)
def light(d,o=.38): return '<path d="%s" fill="#fff" fill-opacity="%s"/>'%(d,o)
def ink(d,w=3.5,j=''): return '<path d="%s" fill="none" stroke="%s" stroke-width="%s"%s/>'%(d,INK,w,' stroke-linejoin="miter" stroke-miterlimit="9"' if j else '')
def solid(d,c=INK): return '<path d="%s" fill="%s"/>'%(d,c)
def col(d,c): return '<path d="%s" style="fill:%s"/>'%(d,V[c])
def band(d,c,w): return '<path d="%s" style="fill:none;stroke:%s" stroke-width="%s" stroke-linecap="butt"/>'%(d,V[c],w)
def spikes(start,pts,k=.22):
  """pts: (tip, next valley). Leading edge bulges, trailing edge is hollow: swept, dynamic locks."""
  out='M%d,%d'%start; a=start
  def q(p,r,k):
    mx,my=(p[0]+r[0])/2,(p[1]+r[1])/2; dx,dy=r[0]-p[0],r[1]-p[1]
    return ' Q%d,%d %d,%d'%(mx+dy*k,my-dx*k,r[0],r[1])
  for t,v in pts:
    out+=q(a,t,k)+q(t,v,-k*.7); a=v
  return out

exec(open('comic-src/head.py').read())
exec(open('comic-src/poses.py').read())
