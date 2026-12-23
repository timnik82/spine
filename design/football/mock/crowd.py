import random
R=random.Random(11); NAVY=(0x16,0x1f,0x4a)
def mix(c,k):
  v=[int(c[i:i+2],16) for i in(1,3,5)]; return '#%02x%02x%02x'%tuple(round(a*(1-k)+b*k) for a,b in zip(v,NAVY))
SKIN=['#f3c6a0','#eeb48c','#c98a5e','#8c5a3c','#f7d5b8','#6e4530']; HAIR=['#2e2430','#5a3822','#c98a3a','#8a3a22','#e3c072','#17121c','#9a96a4']
SHIRT=['#d7263d','#d7263d','#d7263d','#f4f1e8','#ffd23f','#3f66c9','#d7263d']
def person(x,y,s,k):
  c=lambda h:mix(h,k); ink=mix('#17121c',k*.35); sk=c(R.choice(SKIN)); hr=c(R.choice(HAIR)); sh=c(R.choice(SHIRT)); red=c('#d7263d'); wh=c('#f7f5ee'); yel=c('#ffd23f')
  o=[]; a=lambda t:o.append(t)
  pose=R.choice(['down','down','up','up','one','clap','scarf','flag','down'])
  def limb(d,col,w): a(f'<path d="{d}" stroke="{ink}" stroke-width="{w+5}"/><path d="{d}" stroke="{col}" stroke-width="{w}"/>')
  def fist(px,py): a(f'<circle cx="{px}" cy="{py}" r="6.5" fill="{sk}" stroke="{ink}" stroke-width="2.6"/>')
  if pose=='flag':
    a(f'<path d="M27,10 L36,-74" stroke="{ink}" stroke-width="4"/><path d="M36,-74 C50,-82 60,-66 78,-74 L74,-42 C58,-36 48,-50 33,-43Z" fill="{red}" stroke="{ink}" stroke-width="3"/><circle cx="56" cy="-59" r="9" fill="{wh}" stroke="{ink}" stroke-width="2"/><path d="M56,-63 l4,3 -1.500,4.500 h-5 l-1.500,-4.500Z" fill="{ink}"/>')
  a(f'<path d="M-27,70 V26 C-27,8 -14,4 0,4 C14,4 27,8 27,26 V70Z" fill="{sh}" stroke="{ink}" stroke-width="3.2"/><path d="M12,6 C24,9 27,14 27,26 V70 H16Z" fill="{ink}" fill-opacity=".22"/>')
  st=R.random()
  if st<.25: a(f'<path d="M-9,5 V70 M9,5 V70" stroke="{wh}" stroke-width="6" stroke-opacity=".8"/>')
  elif st<.5: a(f'<path d="M-9,5 L0,17 L9,5" stroke="{wh}" stroke-width="4"/>')
  a(f'<path d="M-6,-6 H6 V6 Q0,11 -6,6Z" fill="{sk}" stroke="{ink}" stroke-width="2.6"/>')
  hair=R.choice(['short','spiky','long','cap','bun','curly','beanie','short'])
  if hair=='long': a(f'<path d="M-20,-26 C-24,-52 24,-52 20,-26 L23,4 C16,9 10,6 8,0 H-8 C-10,6 -16,9 -23,4Z" fill="{hr}" stroke="{ink}" stroke-width="3"/>')
  if hair=='bun': a(f'<circle cx="0" cy="-48" r="8" fill="{hr}" stroke="{ink}" stroke-width="3"/>')
  if hair=='curly': a(f'<path d="M-18,-10 C-30,-14 -28,-28 -22,-30 C-26,-44 -10,-50 -4,-46 C4,-54 20,-48 20,-36 C30,-32 28,-14 18,-10Z" fill="{hr}" stroke="{ink}" stroke-width="3"/>')
  a(f'<circle cx="-17" cy="-19" r="4.5" fill="{sk}" stroke="{ink}" stroke-width="2.4"/><circle cx="17" cy="-19" r="4.5" fill="{sk}" stroke="{ink}" stroke-width="2.4"/><path d="M-17,-24 C-17,-46 17,-46 17,-24 C17,-8 9,0 0,0 C-9,0 -17,-8 -17,-24Z" fill="{sk}" stroke="{ink}" stroke-width="3"/>')
  d={'short':'M-18,-22 C-22,-48 22,-48 18,-22 C15,-30 8,-33 -2,-31 C-10,-30 -15,-28 -18,-22Z','spiky':'M-18,-20 L-24,-34 L-15,-36 L-16,-48 L-5,-42 L2,-52 L8,-42 L19,-46 L17,-35 L25,-30 L18,-20 L12,-31 L5,-26 L0,-32 L-7,-26 L-11,-31Z','long':'M-18,-18 C-22,-47 22,-47 18,-18 C15,-28 6,-34 0,-35 C-6,-34 -15,-28 -18,-18Z','bun':'M-18,-24 C-20,-46 20,-46 18,-24 C10,-34 -10,-34 -18,-24Z','curly':'M-18,-24 C-16,-42 16,-42 18,-24 C12,-31 6,-27 0,-32 C-6,-27 -12,-31 -18,-24Z'}
  if hair in d: a(f'<path d="{d[hair]}" fill="{hr}" stroke="{ink}" stroke-width="2.8"/>')
  if hair=='cap': a(f'<path d="M-18,-25 C-19,-48 19,-48 18,-25Z" fill="{red}" stroke="{ink}" stroke-width="3"/><path d="M-14,-25 C-6,-31 18,-31 28,-22 C16,-20 0,-22 -14,-25Z" fill="{wh}" stroke="{ink}" stroke-width="2.8"/>')
  if hair=='beanie': a(f'<circle cx="0" cy="-48" r="6" fill="{wh}" stroke="{ink}" stroke-width="2.6"/><path d="M-18,-26 C-19,-50 19,-50 18,-26Z" fill="{red}" stroke="{ink}" stroke-width="3"/><path d="M-19,-27 H19" stroke="{ink}" stroke-width="11"/><path d="M-19,-27 H19" stroke="{wh}" stroke-width="6"/>')
  if R.random()<.3: a(f'<path d="M-10,-18 q3,-4 6,0 M4,-18 q3,-4 6,0" stroke="{ink}" stroke-width="2.6"/>')
  else: a(f'<circle cx="-6.500" cy="-18" r="2.500" fill="{ink}"/><circle cx="6.500" cy="-18" r="2.500" fill="{ink}"/>')
  if R.random()<.18: a(f'<circle cx="-7" cy="-18" r="5.5" stroke="{ink}" stroke-width="2.2"/><circle cx="7" cy="-18" r="5.5" stroke="{ink}" stroke-width="2.2"/>')
  if R.random()<.65: a(f'<path d="M-7,-12 H7 C7,-3 -7,-3 -7,-12Z" fill="{mix("#6e1420",k*.6)}" stroke="{ink}" stroke-width="2.2"/><path d="M-5,-11 H5" stroke="{wh}" stroke-width="2.4"/>')
  else: a(f'<path d="M-6,-10 Q0,-4 6,-10" stroke="{ink}" stroke-width="2.6"/>')
  if R.random()<.2: a(f'<path d="M-14,-13 h5 M9,-13 h5" stroke="{red}" stroke-width="3.4"/><path d="M-14,-9.500 h5 M9,-9.500 h5" stroke="{wh}" stroke-width="2.6"/>')
  if pose!='scarf' and R.random()<.3: a(f'<path d="M-13,6 Q0,15 13,6 M8,10 L11,34" stroke="{ink}" stroke-width="12"/><path d="M-13,6 Q0,15 13,6 M8,10 L11,34" stroke="{red}" stroke-width="7.5"/><path d="M8.500,16 l6,-1 M10,26 l6,-1" stroke="{wh}" stroke-width="3.5" transform="translate(-2.5 0)"/>')
  if pose=='up': limb('M-23,22 L-31,-8 L-27,-36',sk,8); limb('M23,22 L31,-8 L27,-36',sk,8); fist(-27,-39); fist(27,-39); limb('M-22,22 L-27,8',sh,11); limb('M22,22 L27,8',sh,11)
  if pose=='one': limb('M-23,22 L-32,-6 L-28,-38',sk,8); fist(-28,-41); limb('M-22,22 L-28,8',sh,11)
  if pose=='flag': limb('M22,22 L33,12 L31,-8',sk,8); fist(30,-10); limb('M22,20 L29,14',sh,11)
  if pose=='clap': limb('M-23,24 L-27,42 L-5,32',sk,8); limb('M23,24 L27,42 L5,32',sk,8); a(f'<ellipse cx="0" cy="29" rx="8" ry="9" fill="{sk}" stroke="{ink}" stroke-width="2.6"/>')
  if pose=='scarf':
    limb('M-23,22 L-33,-10 L-32,-46',sk,8); limb('M23,22 L33,-10 L32,-46',sk,8); limb('M-22,22 L-28,6',sh,11); limb('M22,22 L28,6',sh,11)
    a(f'<path d="M-40,-60 Q0,-50 40,-60 L41,-46 Q0,-36 -41,-46Z" fill="{red}" stroke="{ink}" stroke-width="3"/>'+''.join(f'<path d="M{p},{-57+abs(p)*-.05+3.5:.1f} v10" stroke="{wh}" stroke-width="6"/>' for p in(-28,-10,10,28))); fist(-33,-49); fist(33,-49)
  f=-1 if R.random()<.5 else 1
  return f'<g transform="translate({x:.0f} {y:.0f}) scale({s*f:.3f} {s:.3f})">'+''.join(o)+'</g>'
V='viewBox="0 0 600 500" preserveAspectRatio="xMidYMax slice"'
def scene():
  lamps=''.join(f'<ellipse cx="{x}" cy="{243-20*(1-((x-300)/300)**2):.0f}" rx="9" ry="5" fill="#fff6cf"/><ellipse cx="{x}" cy="{243-20*(1-((x-300)/300)**2):.0f}" rx="22" ry="13" fill="#fff6cf" fill-opacity=".16"/>' for x in range(30,600,60))
  h=f'<svg {V}><rect x="-300" width="1200" height="500" fill="#1d2a5b"/><path d="M60,0 L-60,330 H250Z M540,0 L350,330 H660Z" fill="#fff" fill-opacity=".07"/><path d="M-300,245 Q0,245 0,245 Q300,205 600,245 H900 V500 H-300Z" fill="#131c42"/><path d="M0,240 Q300,200 600,240" stroke="#5d6fae" stroke-width="7" fill="none"/>{lamps}</svg>'
  rows=[(296,.50,31,.62),(336,.60,37,.5),(384,.72,45,.38),(438,.86,54,.26)]
  for i,(y,s,gap,k) in enumerate(rows):
    step=mix('#2b3a78',.35+k*.5)
    h+=f'<svg {V}><path d="M-300,{y+18} H900 V500 H-300Z" fill="{step}"/><path d="M-300,{y+18} H900" stroke="{mix("#8fa0dc",.5+k*.4)}" stroke-width="2"/></svg>'
    g=['','']; n=0; x=-gap*2+(i%2)*gap/2
    while x<600+gap*2:
      g[n%2]+=person(x+R.uniform(-3,3),y+R.uniform(-4,4),s*R.uniform(.93,1.06),k); x+=gap; n+=1
    for j in(0,1): h+=f'<svg class="fan f{j}{i%2}" {V} fill="none" stroke-linecap="round" stroke-linejoin="round">{g[j]}</svg>'
  h+=board('#b71f33',['FORÇA!','CAMPEÃO','VAMOS!','CAMPEÃO'])
  return h

def board(col,texts,ink='#17121c',y=442):
  return f'<svg {V} style="font:18px \'Lilita One\',\'Arial Black\',sans-serif" fill="#fff"><path d="M-300,{y} H900 V500 H-300Z" fill="{col}" stroke="{ink}" stroke-width="4"/><path d="M0,{y} V500 M150,{y} V500 M300,{y} V500 M450,{y} V500 M600,{y} V500" stroke="{ink}" stroke-width="3"/>'+''.join(f'<text x="{75+150*i}" y="{y+19}" text-anchor="middle">{t}</text>' for i,t in enumerate(texts))+'</svg>'
def layer(g,j,i): return f'<svg class="fan f{j}{i%2}" {V} fill="none" stroke-linecap="round" stroke-linejoin="round">{g}</svg>'

def night():
  R.seed(23)
  stars=''.join(f'<circle cx="{R.randint(0,600)}" cy="{R.randint(0,190)}" r="{R.choice([1,1.4,2])}" fill="#fff" fill-opacity="{R.choice([.4,.7,.9])}"/>' for _ in range(40))
  def tower(x,f):
    l=''.join(f'<circle cx="{x+dx}" cy="{118+dy}" r="6.5" fill="#fffbe0"/>' for dx in(-24,-8,8,24) for dy in(-9,9))
    return f'<path d="M{x},118 L{x+f*330},520 H{x+f*20}Z" fill="#cfe0ff" fill-opacity=".1"/><path d="M{x},136 V330" stroke="#3a4783" stroke-width="8"/><rect x="{x-36}" y="98" width="72" height="40" rx="5" fill="#2a3569" stroke="#0a0f28" stroke-width="3"/>{l}<ellipse cx="{x}" cy="118" rx="80" ry="54" fill="#fffbe0" fill-opacity=".1"/>'
  h=f'<svg {V}><rect x="-300" width="1200" height="500" fill="#0c1234"/>{stars}{tower(62,1)}{tower(538,-1)}<path d="M-300,262 H0 Q300,222 600,262 H900 V500 H-300Z" fill="#141c4c"/><path d="M0,262 Q300,222 600,262" stroke="#4f62b0" stroke-width="5" fill="none"/></svg>'
  cols=['#34428c','#28357a','#1d2966','#131c4e','#0b1236']
  lights=''
  for i,(y,s,gap) in enumerate([(292,.45,25),(322,.55,30),(357,.68,37),(398,.84,46),(446,1.02,56)]):
    g=['','']; n=0; x=-40.0
    while x<650:
      X=x+R.uniform(-4,4); Y=y+R.uniform(-4,4); c=cols[i]; p=R.random()
      hd=R.choice(['','<path d="M-17,-24 C-19,-50 19,-50 17,-24 L28,-22 L17,-27Z"/>','<path d="M-20,-20 L-24,-36 L-13,-38 L-11,-49 L0,-42 L9,-50 L14,-39 L24,-36 L19,-20Z"/>','<path d="M-20,-26 C-24,-52 24,-52 20,-26 L23,4 H-23Z"/>','<circle cy="-48" r="8"/>'])
      arms=''
      if p<.25: arms=f'<path d="M-22,24 L-31,-8 L-26,-42 M22,24 L31,-8 L26,-42" stroke="{c}" stroke-width="12" fill="none"/>'
      elif p<.6:
        arms=f'<path d="M22,24 L32,-6 L27,-42" stroke="{c}" stroke-width="12" fill="none"/>'
        if R.random()<.75: lights+=f'<g class="tw" style="animation-delay:-{R.uniform(0,3):.1f}s"><circle cx="{X+27*s:.0f}" cy="{Y-52*s:.0f}" r="{13*s:.1f}" fill="#dfeaff" fill-opacity=".28"/><circle cx="{X+27*s:.0f}" cy="{Y-52*s:.0f}" r="{5*s:.1f}" fill="#fff"/></g>'
      g[n%2]+=f'<g transform="translate({X:.0f} {Y:.0f}) scale({s:.2f})" fill="{c}">{arms}<path d="M-27,90 V26 C-27,8 -14,5 -6,3 V-3 H6 V3 C14,5 27,8 27,26 V90Z"/><path d="M-18,-24 C-18,-47 18,-47 18,-24 C18,-8 9,0 0,0 C-9,0 -18,-8 -18,-24Z"/>{hd}<path d="M-17,-28 C-15,-46 15,-46 17,-28" stroke="#8ea6ff" stroke-opacity="{.5-.06*i:.2f}" stroke-width="3" fill="none"/></g>'
      x+=gap; n+=1
    # large club flags waving above the heads
    if i in(1,2,3):
      for fx in {1:(190,455),2:(75,330),3:(235,530)}[i]:
        w=s*1.5; g[fx%2]+=f'<g transform="translate({fx} {y-20}) scale({w:.2f})"><path d="M0,30 L10,-70" stroke="#0a0f28" stroke-width="4"/><path d="M10,-70 C26,-80 42,-62 66,-72 L61,-26 C42,-17 26,-34 5,-25Z" fill="#d7263d" stroke="#0a0f28" stroke-width="3"/><circle cx="36" cy="-49" r="14" fill="#fff" stroke="#0a0f28" stroke-width="2.5"/><path d="M36,-55 l6,4.500 -2.300,7 h-7.400 l-2.300,-7Z" fill="#0a0f28"/></g>'
    h+=layer(g[0],0,i)+layer(g[1],1,i)
  h+=f'<svg {V}>{lights}</svg>'
  return h+board('#101842',['FINAL','FORÇA!','CAMPEÃO','VAMOS!'],'#5d74d6')

def day():
  global NAVY
  R.seed(5); I='#17121c'
  cloud=lambda x,y,s:f'<path transform="translate({x} {y}) scale({s})" d="M0,0 C-26,0 -26,-30 -2,-28 C2,-52 40,-54 46,-30 C70,-38 82,-4 56,0Z" fill="#fff"/>'
  tree=lambda x,y,s:f'<g transform="translate({x} {y}) scale({s})"><path d="M-6,0 V70 H6 V0" fill="#8a5a36" stroke="{I}" stroke-width="3"/><path d="M-40,12 C-62,0 -56,-34 -34,-36 C-34,-66 14,-74 24,-48 C54,-50 62,-6 38,10 C22,24 -22,24 -40,12Z" fill="#3fa65a" stroke="{I}" stroke-width="3.500"/><path d="M-30,-20 C-24,-42 -8,-52 8,-50" stroke="#8fd68f" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
  house=lambda x,c,r:f'<g transform="translate({x} 0)"><path d="M0,330 V232 H84 V330Z" fill="{c}" stroke="{I}" stroke-width="3.500"/><path d="M-10,236 L42,198 L94,236Z" fill="{r}" stroke="{I}" stroke-width="3.500"/><path d="M16,250 h18 v20 h-18Z M50,250 h18 v20 h-18Z" fill="#cfeaff" stroke="{I}" stroke-width="3"/></g>'
  h=f'<svg {V}><rect x="-300" width="1200" height="500" fill="#4db4ec"/><rect x="-300" y="150" width="1200" height="350" fill="#9ddcf7" fill-opacity=".5"/><circle cx="318" cy="150" r="34" fill="#ffd23f"/><circle cx="318" cy="150" r="52" fill="#ffd23f" fill-opacity=".25"/>{cloud(70,188,1)}{cloud(415,206,1.15)}{cloud(545,128,.7)}{house(30,"#fbe3bd","#d9603b")}{house(188,"#fff6e4","#c94f36")}{house(400,"#f7cfa9","#d9603b")}{house(508,"#fff6e4","#c94f36")}{tree(150,276,1)}{tree(330,272,1.1)}{tree(590,280,1.05)}{tree(2,290,.9)}<path d="M-300,325 H900 V500 H-300Z" fill="#d8dde6"/><path d="M-300,325 H900" stroke="{I}" stroke-width="4"/><path d="M-300,372 H900 V500 H-300Z" fill="#b8c0cf"/><path d="M-300,372 H900" stroke="{I}" stroke-width="3"/></svg>'
  old=NAVY; NAVY=(0xb8,0xd4,0xe8)
  for i,(y,s,gap,k) in enumerate([(338,.92,61,.26),(400,1.16,80,.1)]):
    g=['','']; n=0; x=-20.0+i*24
    while x<650: g[n%2]+=person(x+R.uniform(-4,4),y+R.uniform(-3,3),s*R.uniform(.9,1.05),k); x+=gap; n+=1
    h+=layer(g[0],0,i)+layer(g[1],1,i)
  NAVY=old
  return h+board('#2f66c4',['FORÇA!','EQUIPA','VAMOS!','CRAQUE'])
