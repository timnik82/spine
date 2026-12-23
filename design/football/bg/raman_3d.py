# LabRAM-type Raman microscope, Blender/Cycles.  usage: python raman_3d.py W spp out.npy
# world: metres; x right, y depth (away), z up; table top z=0; front face of the spectrometer block y=0, left end x=0
import bpy,addon_utils,sys,math,random,json,os,numpy as np
from mathutils import Vector as V,Matrix
from bpy_extras.object_utils import world_to_camera_view
W=int(sys.argv[1]); SPP=int(sys.argv[2]); OUT=sys.argv[3]; H=int(W*.625); D='bg/raman_img/'
bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles',default_set=True)
S=bpy.context.scene; COL=S.collection
# ---------- materials
def M(n,c,r=.5,m=0,e=None,es=0,coat=0,tr=0,ior=1.45,bump=0,bs=400,tex=None):
  k=bpy.data.materials.new(n); k.use_nodes=True; N=k.node_tree.nodes; L=k.node_tree.links; I=N['Principled BSDF'].inputs
  I['Base Color'].default_value=(*c,1); I['Roughness'].default_value=r; I['Metallic'].default_value=m; I['Coat Weight'].default_value=coat; I['Transmission Weight'].default_value=tr; I['IOR'].default_value=ior
  if e: I['Emission Color'].default_value=(*e,1); I['Emission Strength'].default_value=es
  if bump:
    t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=bs; b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.0006; c2=N.new('ShaderNodeTexCoord'); L.new(c2.outputs['Object'],t.inputs['Vector']); L.new(t.outputs[0],b.inputs['Height']); L.new(b.outputs[0],I['Normal'])
  if tex:
    i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.abspath(D+tex)); L.new(i.outputs[0],I['Base Color'])
    if e: L.new(i.outputs[0],I['Emission Color'])
    if tex=='name.png': L.new(i.outputs[1],I['Alpha'])
  return k
body=M('body',(.50,.52,.62),.42,bump=.10,bs=900); slate=M('slate',(.115,.13,.19),.45,bump=.10,bs=900); blue=M('blue',(.022,.105,.36),.42,bump=.08,bs=900)
ano=M('ano',(.016,.017,.02),.34,.35,bump=.05); anoG=M('anoG',(.10,.11,.125),.32,.7); alu=M('alu',(.72,.74,.76),.28,1); steel=M('steel',(.6,.62,.65),.2,1); chrome=M('chrome',(.85,.87,.9),.09,1)
mir=M('mir',(.92,.95,.97),.02,1); cream=M('cream',(.56,.59,.54),.38,bump=.05,bs=700); rub=M('rub',(.012,.012,.014),.6); foam=M('foam',(.035,.037,.04),.9,bump=.8,bs=250); inner=M('inner',(.055,.058,.066),.40,.4)
lens=M('lens',(.9,1,.97),.02,0,tr=1,ior=1.5); filt=M('filt',(.75,.35,.45),.03,.75,coat=.6); pcb=M('pcb',(.02,.16,.07),.4); ribbon=M('rib',(.45,.47,.5),.6); conn=M('conn',(.02,.16,.55),.4)
gls=M('gls',(.80,.92,.98),.03,tr=1,ior=1.35); wall=M('wall',(.23,.29,.36),.9); wood=M('wood',(.20,.24,.29),.5); cloth=M('cloth',(.62,.66,.70),.95); dark=M('dark',(.012,.014,.018),.6)
paper=M('board',(1,1,1),.35,tex='board.png'); signm=M('sign',(1,1,1),.4,tex='sign.png'); namem=M('name',(1,1,1),.45,tex='name.png'); apm=M('ap',(1,1,1),.4,tex='ap.png')
orange=M('orange',(.9,.25,.02),.05,tr=.85,ior=1.2); amber=M('amber',(.85,.42,.03),.35); brass=M('brass',(.75,.55,.25),.25,1); red=M('red',(.5,.03,.03),.4); ringB=M('ringB',(.1,.35,.75),.4); ringY=M('ringY',(.85,.65,.05),.4); ringW=M('ringW',(.8,.8,.8),.4)
wafer=M('wafer',(.20,.12,.42),.03,1,coat=.5); G532=(.05,1,.12)
beam=M('beam',(0,0,0),1,e=G532,es=26); spot=M('spot',(0,0,0),1,e=G532,es=260); coneM=M('cone',(0,0,0),1,e=G532,es=24); hit=M('hit',(0,0,0),1,e=G532,es=18)
led=lambda c,s:M('led',(0,0,0),1,e=c,es=s)
# optical table: dark steel with the 25 mm grid of threaded holes
tb=M('tb',(.10,.105,.115),.33,.8,bump=.05); N=tb.node_tree.nodes; L=tb.node_tree.links; p=N['Principled BSDF']
tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(40,40,40); fr=N.new('ShaderNodeVectorMath'); fr.operation='FRACTION'; sb=N.new('ShaderNodeVectorMath'); sb.operation='SUBTRACT'; sb.inputs[1].default_value=(.5,.5,0); mu=N.new('ShaderNodeVectorMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=(1,1,0); ln=N.new('ShaderNodeVectorMath'); ln.operation='LENGTH'
ra=N.new('ShaderNodeValToRGB'); e=ra.color_ramp.elements; e[0].position=.125; e[0].color=(.002,.002,.002,1); e[1].position=.14; e[1].color=(.26,.27,.29,1); q=e.new(.17); q.color=(.10,.105,.115,1)
for a,b in((tc.outputs['Object'],mp.inputs[0]),(mp.outputs[0],fr.inputs[0]),(fr.outputs[0],sb.inputs[0]),(sb.outputs[0],mu.inputs[0]),(mu.outputs[0],ln.inputs[0]),(ln.outputs['Value'],ra.inputs[0]),(ra.outputs[0],p.inputs['Base Color'])): L.new(a,b)
# ---------- geometry helpers
def add(me,m,mat=None,smooth=0,bev=0,seg=3):
  o=bpy.data.objects.new('o',me); COL.objects.link(o); me.materials.append(m)
  if mat is not None: o.matrix_world=mat
  if smooth:
    for f in me.polygons: f.use_smooth=len(f.vertices)==4 or smooth==2
  if bev:
    b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'
    for f in me.polygons: f.use_smooth=True
    w=o.modifiers.new('w','WEIGHTED_NORMAL'); w.keep_sharp=True
  return o
def mesh(v,f): me=bpy.data.meshes.new('m'); me.from_pydata(v,[],f); me.update(); return me
BF=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
def box(x0,x1,y0,y1,z0,z1,m,bev=.002,mat=None):
  c=V(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)); a,b,h=(x1-x0)/2,(y1-y0)/2,(z1-z0)/2
  T=Matrix.Translation(c); return add(mesh([(sx*a,sy*b,sz*h) for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)],BF),m,(mat@T) if mat else T,0,bev)
def frame(p,n,up=V((0,0,1))):
  z=n.normalized(); x=up.cross(z); x=x.normalized() if x.length>1e-5 else V((1,0,0)); y=z.cross(x); return Matrix(((x.x,y.x,z.x,p.x),(x.y,y.y,z.y,p.y),(x.z,y.z,z.z,p.z),(0,0,0,1)))
def zup(d): return V((0,0,1)) if abs(d.normalized().z)<.99 else V((0,1,0))
def cyl(p,q,r,m,r2=None,n=48,bev=0,cap=1):
  p,q=V(p),V(q); r2=r if r2 is None else r2; h=(q-p).length; v=[];f=[]
  for i in range(n): a=2*math.pi*i/n; v+=[(r*math.cos(a),r*math.sin(a),0),(r2*math.cos(a),r2*math.sin(a),h)]
  for i in range(n): j=(i+1)%n; f.append((2*i,2*j,2*j+1,2*i+1))
  if cap: f+= [tuple(range(0,2*n,2))[::-1],tuple(range(1,2*n,2))]
  return add(mesh(v,f),m,frame(p,q-p,zup(q-p)),1,bev)
def lathe(p,prof,m,n=48,ax=(0,0,1),smooth=2):
  v=[];f=[];k=len(prof)
  for i in range(n):
    a=2*math.pi*i/n
    for r,z in prof: v.append((r*math.cos(a),r*math.sin(a),z))
  for i in range(n):
    for j in range(k-1): a=i*k+j; b=((i+1)%n)*k+j; f.append((a,b,b+1,a+1))
  ax=V(ax); return add(mesh(v,f),m,frame(V(p),ax,zup(ax)),smooth)
def quad(p,ex,ey,m):
  p,ex,ey=V(p),V(ex),V(ey); me=mesh([p,p+ex,p+ex+ey,p+ey],[(0,1,2,3)]); u=me.uv_layers.new()
  for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): u.data[i].uv=c
  return add(me,m)
import bmesh
def prism(v,n,m,bev,mat=None):
  f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
  me=mesh(v,f); b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free(); return add(me,m,mat,0,bev)
def poly(pts,x0,x1,m,bev=.004): return prism([(x0,y,z) for y,z in pts]+[(x1,y,z) for y,z in pts],len(pts),m,bev)
def polz(pts,z0,z1,m,bev=.004): return prism([(x,y,z0) for x,y in pts]+[(x,y,z1) for x,y in pts],len(pts),m,bev)
def cable(pts,r,m,flat=0):
  c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=0 if flat else r; c.extrude=r if flat else 0; s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
  for b,p in zip(s.bezier_points,pts): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
  o=bpy.data.objects.new('c',c); COL.objects.link(o); c.materials.append(m)
def light(p,q,size,power,col,sy=None):
  l=bpy.data.lights.new('l','AREA'); l.energy=power; l.color=col; l.size=size
  if sy: l.shape='RECTANGLE'; l.size_y=sy
  o=bpy.data.objects.new('l',l); COL.objects.link(o); o.matrix_world=frame(V(p),V(p)-V(q)); o.visible_camera=False
def pt(p,power,col,r=.004):
  l=bpy.data.lights.new('p','POINT'); l.energy=power; l.color=col; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); COL.objects.link(o); o.location=p; o.visible_camera=False
# ---------- camera
az,el=math.radians(-17),math.radians(21); dist=2.65; OBJ=V((.20,-.02,.178)); WID=1.62
back=V((-math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))); right=V((math.cos(az),-math.sin(az),0)); up=back.cross(right)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); COL.objects.link(co); S.camera=co
AIM=OBJ-right*((845-800)/1600*WID)+up*((590-500)/1600*WID)
co.matrix_world=frame(AIM+back*dist,back); cam.lens=36*dist/WID; cam.sensor_width=36; cam.clip_end=50
cam.dof.use_dof=True; cam.dof.focus_distance=(co.location-(OBJ+V((.12,.06,.08)))).dot(back); cam.dof.aperture_fstop=5.0; cam.dof.aperture_blades=9
S.render.resolution_x=W; S.render.resolution_y=H; S.render.resolution_percentage=100; bpy.context.view_layer.update()
def proj(p): c=world_to_camera_view(S,co,V(p)); return (round(c.x*1600,1),round((1-c.y)*1000,1))
def ray(u,v): w=36/cam.lens; return (right*((u/1600-.5)*w)+up*((.5-v/1000)*w*.625)-back).normalized()
YW=1.75
def onwall(u,v,y=YW): d=ray(u,v); return co.location+d*((y-co.location.y)/d.y)
# ---------- housing: 1.133 wide, .60 deep, .45 high
XE,YB,CX,CY0,CY1=1.133,.60,.80,.170,.550   # right end, back, compartment right wall, front and rear walls
ZF,BZ,ZT,ZD=.300,.362,.450,.335             # drawer floor, beam height, housing top, front deck
box(0,.022,-.004,YB,.03,ZT,slate,.007)                                     # left end panel
box(.022,.062,0,.05,.03,ZD,body,.004); box(.022,.40,.168,.185,.03,ZD+.004,blue,.002)   # recess behind the microscope
polz([(.062,.05),(.062,.17),(.055,.17),(.055,.05)],.03,ZD,blue,.001)
polz([(.365,.172),(.420,.002),(.425,.002),(.425,.172)],.03,ZD,blue,.001)          # slanted blue cheek
box(.422,XE-.030,0,.172,.03,ZD,body,.006)                                  # spectrometer block, front
box(.022,XE-.030,.185,YB-.002,.03,ZF-.006,body,.004)                              # spectrometer block, rear part
box(CX+.012,XE-.030,.172,YB,.28,ZT,body,.008)                              # raised rear right box
polz([(XE-.030,-.004),(XE,-.004),(XE,YB),(XE-.030,YB)],.03,ZD+.002,slate,.007); box(XE-.030,XE,.168,YB,.30,ZT+.003,slate,.007)
box(.422,XE-.032,.004,.17,.018,.034,dark,.002)
for x in(.06,.50,1.05):
  for y in(.10,.52): cyl((x,y,0),(x,y,.034),.020,rub)
quad((.458,-.0008,.3035),(.1115,0,0),(0,0,.022),namem)
for x,z in((1.118,.06),(1.118,.30)): cyl((x,-.0055,z),(x,-.001,z),.004,steel)
# CCD camera on the right end
for z0 in(.205,): box(XE+.002,XE+.018,.03,.135,z0-.006,z0+.106,alu,.003); box(XE+.018,XE+.105,.036,.129,z0,z0+.10,blue,.008); box(XE+.105,XE+.125,.032,.133,z0-.004,z0+.104,alu,.006)
for i in range(5): box(XE+.035+i*.009,XE+.039+i*.009,.0350,.0365,.225,.285,dark,0)
cable([(XE+.125,.08,.25),(XE+.19,.09,.22),(XE+.20,.13,.05),(XE+.17,.30,.008),(XE+.10,.62,.008)],.006,rub)
# ---------- open optics drawer
box(.022,CX,CY0,CY1,ZF-.006,ZF,inner,.0005)
box(.022,CX,CY1,YB,ZF-.006,ZT-.004,ano,.001); box(.022,.036,CY0,CY1,ZF,ZT-.02,ano,.001); box(CX-.002,CX+.012,CY0,CY1,ZF,ZT-.02,ano,.001); box(.022,CX,CY0-.004,CY0+.010,ZF-.006,ZF+.024,ano,.001)
box(.020,CX+.012,CY1+.004,CY1+.02,ZT-.004,ZT+.004,foam,.002); box(.022,.037,CY0,CY1,ZT-.02,ZT-.012,foam,.002); box(CX-.003,CX+.012,CY0,CY1,ZT-.02,ZT-.012,foam,.002)
# cover, hinged at the back, open 47 deg -> overall height 735 mm as in the manual
Dm=Matrix.Translation(V((0,CY1+.03,ZT)))@Matrix.Rotation(-math.radians(47),4,'X'); CL=.40
def door(y0,y1,z0,z1,m,bev=.004,x0=.0,x1=CX+.012): return box(x0,x1,y0,y1,z0,z1,m,bev,Dm)
door(-CL,0,.0,.014,body,.005); door(-CL+.012,-.01,-.006,.0,inner,.001,.014,CX); door(-CL-.012,-CL+.004,-.085,.014,body,.005)
door(-CL,-.006,-.030,.0,slate,.003,.0,.014); door(-CL,-.006,-.030,.0,body,.003,CX-.002,CX+.012)
door(-CL+.010,-CL+.022,-.018,.0,foam,.002,.014,CX); door(-.02,-.008,-.018,.0,foam,.002,.014,CX)
ond=lambda x,y,z=-.0068:Dm@V((x,y,z))
a=ond(.33,-.20); quad(a,ond(.33+.175,-.20)-a,ond(.33,-.20-.0723)-a,signm)
for x in(.030,CX-.012): A,B=V((x,.33,ZT-.03)),Dm@V((x,-.27,-.02)); cyl(A,B,.004,steel); cyl(A,A.lerp(B,.58),.007,ano)
# ---------- coupling optics
P=lambda x,y,z=BZ:V((x,y,z))
E2,M3,M5,M6,M7,F4,MC=P(.70,CY1),P(.70,.475),P(.42,.475),P(.42,.39),P(.17,.39),P(.60,.215),P(OBJ.x,.215)
Xn=V((1,0,0)); Yn=V((0,1,0)); Zn=V((0,0,1))
def post(p,m=steel): cyl((p.x,p.y,ZF),(p.x,p.y,p.z-.012),.006,m); box(p.x-.018,p.x+.018,p.y-.018,p.y+.018,ZF,ZF+.007,ano,.001)
def plate(p,n,s,t,m,off=0): return add(mesh([(x*s,y*s,z) for x in(-1,1) for y in(-1,1) for z in(off-t,off)],BF),m,frame(p,n),0,.0012)
def ringm(p,n,R,r,t,m): lathe(p,[(r,-t/2),(R,-t/2),(R,t/2),(r,t/2),(r,-t/2)],m,ax=n,smooth=1)
def mirror(p,din,dout,m=mir,r=.0127,through=0):
  n=(dout.normalized()-din.normalized()).normalized(); post(p-n*.016)
  if through: ringm(p-n*.004,n,r+.006,r-.001,.010,anoG)
  else:
    plate(p,n,.0185,.008,anoG,-.002); plate(p,n,.0185,.006,ano,-.014); T=frame(p,n)
    for x,y in((-.013,.013),(.013,.013),(.013,-.013)): cyl(T@V((x,y,-.028)),T@V((x,y,-.010)),.003,brass)
  cyl(p-n*.003,p,r,m); return n
def lensm(p,d=Xn,r=.0125): ringm(p,d,r+.005,r-.0005,.009,anoG); lathe(p,[(0,-.0035),(r*.6,-.0025),(r,-.0008),(r,.0008),(r*.6,.0025),(0,.0035)],lens,ax=d); post(p-V((0,0,.004)))
mirror(M3,-Yn,-Xn); mirror(M5,-Xn,-Yn); mirror(M6,-Yn,-Xn); mirror(M7,-Xn,F4-M7); nF=mirror(F4,F4-M7,-Xn,filt,.0127,1); mirror(MC,-Xn,-Yn)
ringm(E2-Yn*.003,Yn,.022,.008,.008,anoG)                                     # E2 entrance port
q=P(.645,.475); ringm(q,Xn,.023,.010,.012,ano); ringm(q-Xn*.008,Xn,.021,.0105,.002,alu); post(q-Zn*.012)       # P1
wc=P(.575,.475)+V((0,.022,.030)); wr=math.hypot(.022,.030); lathe(wc,[(0,-.002),(.053,-.002),(.053,.002),(0,.002)],anoG,ax=Xn,smooth=1)  # F3
cyl(wc-Xn*.012,wc+Xn*.006,.009,ano); box(.583,.600,.505,.535,ZF,BZ+.045,ano); box(.602,.605,.49,.54,ZF+.02,BZ+.035,pcb,0)
a0=math.atan2(-.030,-.022)
for k in range(9):
  a=a0+2*math.pi*k/9; q=wc+V((0,math.cos(a),math.sin(a)))*wr; g=.5*.6**k
  ringm(q,Xn,.0092,.0068,.0056,alu) if k==0 else cyl(q-Xn*.0026,q+Xn*.0026,.0088,M('nd',(g,g,g*1.05),.05,.8))
lensm(P(.495,.475))                                                          # L1
q=P(.295,.39); plate(q+Xn*.004,Xn,.017,.008,ano); cyl(q+Xn*.004,q+Xn*.0052,.009,alu); post(q); cyl(q+Yn*.017,q+Yn*.032,.004,alu); cyl(q+Zn*.017,q+Zn*.030,.004,alu)   # H1
d=(F4-M7).normalized(); lensm(M7+d*.20,d)                                   # collimation
lensm(P(.315,.215))                                                          # L2 (common path)
q=P(.640,.215); ringm(q,Xn,.017,.0115,.008,anoG); cyl(q-Xn*.001,q+Xn*.001,.0118,filt); post(q-Zn*.004)       # F5
q=P(.675,.215); plate(q+Xn*.005,Xn,.019,.010,ano); cyl(q-Xn*.0062,q-Xn*.005,.010,brass); post(q); cyl((.681,.240,BZ),(.681,.285,BZ),.010,alu)    # H2 + motor
lensm(P(.712,.215)); lensm(P(.738,.215)); mirror(P(.772,.215),Xn,-Zn); box(.752,.792,.195,.235,ZF,ZF+.018,ano)    # L3 L4 M10 H3 below
# partitions, boards and cable looms as in the real drawer
box(.500,.503,.305,.42,ZF,ZF+.052,ano,.0005); box(.505,.62,.302,.305,ZF,ZF+.030,ano,.0005)
box(.70,.78,.33,.42,ZF,ZF+.035,ano); box(.704,.775,.335,.415,ZF+.035,ZF+.038,pcb,0); box(.72,.745,.345,.36,ZF+.038,ZF+.046,conn,.001)
cable([(.735,.352,ZF+.045),(.70,.33,ZF+.075),(.655,.36,ZF+.05),(.605,.44,ZF+.012),(.604,.50,ZF+.04)],.006,ribbon,1)
for i,cc in enumerate((red,conn,rub,ringY)): cable([(.681,.285,BZ-.01+i*.003),(.66+i*.004,.30,ZF+.02),(.64+i*.004,.27+i*.004,ZF+.004),(.70+i*.003,.31,ZF+.008),(.72,.335,ZF+.03)],.0011,cc)
for x in(.075,.125,.225,.275): cyl((x,.535,ZF),(x,.535,ZF+.085),.004,steel)
box(.06,.29,.538,.548,ZF,ZF+.08,ano)
for i in range(5):
  for j in range(23): cyl((.05+j*.0325,.20+i*.075,ZF-.0002),(.05+j*.0325,.20+i*.075,ZF+.0004),.0026,dark,n=12)
# the beam: one strict polyline
path=[E2+Yn*.03,M3,M5,M6,M7,F4,MC,P(OBJ.x,.10)]
for a,b in zip(path,path[1:]): o=cyl(a,b,.0005,beam,n=10,cap=0); o.visible_diffuse=False; o.visible_glossy=False
for q,n,w in((M3,V((-1,-1,0)),.016),(M5,V((1,-1,0)),.018),(M6,V((-1,1,0)),.018),(M7,V((1,-.1,0)),.028),(F4,V((-1,.2,0)),.04),(MC,V((1,-1,0)),.03)):
  lathe(q,[(0,-.0014),(.0014,0),(0,.0014)],hit,n=12); pt(q+n.normalized()*.015+Zn*.004,w*.30,G532,.003)
# ---------- microscope in the recess, optical axis at OBJ x,y; beam arrives along -y at BZ inside the black box
ox,oy=OBJ.x,OBJ.y
poly([(oy-.155,.0),(oy+.16,.0),(oy+.16,.06),(oy+.06,.062),(oy-.10,.052),(oy-.155,.040)],ox-.062,ox+.062,cream,.012)
poly([(oy+.075,.05),(oy+.165,.05),(oy+.165,.30),(oy+.10,.30),(oy+.082,.24)],ox-.030,ox+.052,cream,.008)       # limb
quad((ox+.0525,oy+.085,.13),(0,.055,0),(0,0,.07),ringW) if 0 else None
for s in(-1,1): cyl((ox+s*.052,oy+.10,.085),(ox+s*.085,oy+.10,.085),.027,ano,bev=.002); cyl((ox+s*.085,oy+.10,.085),(ox+s*.104,oy+.10,.085),.016,anoG,bev=.002)
cyl((ox+.062,oy-.11,.03),(ox+.068,oy-.11,.03),.010,ano)
cyl((ox,oy,.052),(ox,oy,.066),.030,ano); cyl((ox,oy,.084),(ox,oy,.094),.036,ano,bev=.002); cyl((ox,oy,.094),(ox,oy,.142),.026,ano,bev=.002); box(ox-.02,ox+.02,oy+.02,oy+.09,.10,.125,ano)
# black coupling box with laser/white-light switching, camera port on the right
box(ox-.080,ox+.080,oy-.062,oy+.135,.304,.392,ano,.005); cyl((ox,oy+.13,BZ),(ox,CY0-.004,BZ),.026,ano); box(ox+.050,ox+.082,oy-.03,oy+.05,.262,.304,ano,.003)
for i in range(7): box(ox+.0815,ox+.0828,oy-.026+i*.011,oy-.021+i*.011,.268,.298,anoG,0)
for sx in(-.066,.066):
  for sz in(.318,.378): cyl((ox+sx,oy-.0635,sz),(ox+sx,oy-.061,sz),.0032,steel)
cyl((ox+.080,oy+.01,.352),(ox+.115,oy+.01,.352),.016,anoG); cyl((ox+.115,oy+.01,.352),(ox+.128,oy+.01,.352),.020,ano,bev=.001); box(ox+.128,ox+.158,oy-.014,oy+.034,.328,.376,ano,.003); cyl((ox-.080,oy+.0,.345),(ox-.118,oy+.0,.345),.013,ano,bev=.002)
cyl((ox-.081,oy-.03,.322),(ox-.105,oy-.03,.322),.003,steel); cyl((ox-.105,oy-.03,.322),(ox-.113,oy-.03,.322),.0055,ano)
# trinocular head, camera
cyl((ox,oy,.392),(ox,oy,.402),.030,ano); poly([(oy-.050,.402),(oy+.065,.402),(oy+.065,.438),(oy+.005,.452),(oy-.050,.432)],ox-.046,ox+.046,cream,.008)
ed=V((0,-.84,.54)).normalized()
for s in(-1,1): b=V((ox+s*.031,oy-.036,.424)); cyl(b,b+ed*.045,.0165,ano,bev=.001); cyl(b+ed*.045,b+ed*.078,.0175,anoG,bev=.002); cyl(b+ed*.078,b+ed*.090,.0195,rub,bev=.003); cyl(b+ed*.0905,b+ed*.091,.011,lens)
cyl((ox,oy+.03,.444),(ox,oy+.03,.482),.018,ano,bev=.001); cyl((ox,oy+.03,.482),(ox,oy+.03,.492),.0150,alu); cyl((ox,oy+.03,.492),(ox,oy+.03,.502),.0125,ano); box(ox-.023,ox+.023,oy+.007,oy+.053,.502,.524,ano,.004)
cyl((ox+.012,oy+.0065,.513),(ox+.012,oy+.008,.513),.0018,led((.1,.9,.3),8)); cable([(ox+.023,oy+.03,.513),(ox+.05,oy+.04,.505),(ox+.055,oy+.09,.44),(ox+.10,oy+.14,.36),(ox+.13,oy+.17,.20),(ox+.12,oy+.12,.01)],.0028,rub)
# cream nosepiece holder with the yellow label, tilted revolving nosepiece
box(ox-.042,ox+.042,oy-.052,oy+.06,.276,.304,cream,.004); quad((ox-.0385,oy-.0525,.2785),(.077,0,0),(0,0,.0249),apm)
be=math.radians(24); axn=V((0,math.sin(be),-math.cos(be))); tip=OBJ.z+.0115; ZN=.262
cen=V((ox,oy,ZN))+V((0,math.cos(be),math.sin(be)))*.027
lathe(cen,[(0,-.016),(.040,-.016),(.046,-.006),(.046,.004),(.040,.010),(0,.013)],ano,ax=axn); lathe(cen,[(.0462,-.005),(.0472,-.001),(.0462,.003)],anoG,ax=axn)
for k in range(40): a=2*math.pi*k/40; T=frame(cen,axn); cyl(T@V((.0465*math.cos(a),.0465*math.sin(a),-.005)),T@V((.0465*math.cos(a),.0465*math.sin(a),.003)),.0011,rub,n=8)
def objective(rot,ring,L,bod):
  R=Matrix.Translation(cen)@Matrix.Rotation(rot,4,axn)@Matrix.Translation(-cen)
  def prt(prof,m): o=lathe((ox,oy,0),prof,m); o.matrix_world=R@o.matrix_world
  z0=ZN; z=z0-L
  prt([(.0125,z0),(.0125,z0-.008),(.0140,z0-.009),(.0140,z+.026)],bod); prt([(.0141,z+.026),(.0141,z+.0232)],ring); prt([(.0140,z+.0232),(.0135,z+.018)],bod); prt([(.0135,z+.018),(.0120,z+.014),(.0068,z+.001),(.0060,z),(.0035,z)],chrome); prt([(.0035,z),(.0005,z+.0004)],lens)
AL=ZN-tip; objective(0,ringB,AL,chrome); objective(math.radians(72),ringY,.046,steel); objective(math.radians(-72),ringW,.060,ano)
for g in(144,-144):
  R=Matrix.Translation(cen)@Matrix.Rotation(math.radians(g),4,axn)@Matrix.Translation(-cen); o=lathe((ox,oy,0),[(.013,ZN),(.013,ZN-.009),(.011,ZN-.011),(0,ZN-.011)],rub); o.matrix_world=R@o.matrix_world
# XY stage; the wafer surface is at OBJ.z
zs=OBJ.z-.004
box(ox-.105,ox+.095,oy-.080,oy+.062,zs-.014,zs,ano,.004); box(ox-.080,ox+.080,oy-.060,oy+.072,zs-.026,zs-.015,anoG,.003); box(ox-.03,ox+.03,oy+.05,oy+.09,zs-.05,zs-.010,ano,.003)
box(ox+.085,ox+.120,oy-.02,oy+.03,zs-.024,zs-.006,ano,.003)
cx_,cy_=ox+.112,oy-.005; cyl((cx_,cy_,zs-.09),(cx_,cy_,zs-.024),.007,alu); cyl((cx_,cy_,zs-.088),(cx_,cy_,zs-.062),.015,ano,bev=.001); cyl((cx_,cy_,zs-.112),(cx_,cy_,zs-.092),.012,ano,bev=.001)
cyl((ox+.105,oy+.10,.085),(ox+.112,oy+.10,.085),.0165,amber)
box(ox-.050,ox+.050,oy-.036,oy+.036,zs,zs+.0028,anoG,.001); lathe((ox,oy,zs+.0028),[(0,.0012),(.0252,.0012),(.0254,.0008),(.0254,0)],wafer,n=96,smooth=1)
for s in(-1,1): box(ox+s*.034-.012,ox+s*.034+.012,oy-.003,oy+.003,zs+.0040,zs+.0056,alu,.0006)
cyl((ox,oy,tip+.0006),(ox,oy,OBJ.z+.0004),.0024,coneM,r2=.0003,n=20,cap=0); lathe((ox,oy,OBJ.z+.0003),[(0,.0006),(.0012,.0004),(.0015,0)],spot,n=20)
pt((ox,oy-.001,OBJ.z+.0055),.16,G532,.0012); pt((ox-.010,oy-.020,OBJ.z+.010),.05,G532,.003)
# ---------- optical table on pneumatic legs
TX0,TX1,TY0,TY1=-1.25,1.75,-.40,1.05
box(TX0,TX1,TY0,TY1,-.18,0,tb,.004); box(TX0-.001,TX1+.001,TY0-.0015,TY1,-.178,-.012,dark,.003)
for x in(-.85,1.35):
  for y in(-.22,.85): cyl((x,y,-.85),(x,y,-.22),.09,ano); cyl((x,y,-.27),(x,y,-.18),.11,anoG)
box(-7,7,-3,3,-.86,-.85,M('fl',(.05,.06,.075),.18,0,bump=.05,bs=8),0)
# ---------- monitor exactly parallel to the image plane -> the screen projects to an exact rectangle
mw,mh=.337,.1896; tgt=(1201,620); dd=2.30; r_=ray(*tgt); mc=co.location+r_*(dd/(-r_.dot(back)))
MT=Matrix(((right.x,up.x,back.x,mc.x),(right.y,up.y,back.y,mc.y),(right.z,up.z,back.z,mc.z),(0,0,0,1))); mb=lambda *a:box(*a,MT)
mb(-mw/2-.007,mw/2+.007,-mh/2-.014,mh/2+.007,-.022,-.001,ano,.003)
quad(MT@V((-mw/2,-mh/2,0)),MT.to_3x3()@V((mw,0,0)),MT.to_3x3()@V((0,mh,0)),M('scr',(0,0,0),.25,e=(1,1,1),es=1.0,tex='screen.png'))
b0=MT@V((0,-mh/2+.02,-.03)); cyl(b0,(b0.x,b0.y+.05,.006),.014,anoG); lathe((b0.x,b0.y+.05,0),[(.0,.009),(.085,.008),(.09,.004),(.09,0)],anoG)
SR=[proj(MT@V((sx*mw/2,sy*mh/2,0))) for sx,sy in((-1,1),(1,-1),(1,1))]
# ---------- room
box(-7,7,YW,YW+.1,-.9,3,wall,0)
def wbox(x0,x1,z0,z1,d,m,bev=.003,y=YW): return box(x0,x1,y-d,y,z0,z1,m,bev)
def ontable(u,v): d=ray(u,v); return co.location+d*(-co.location.z/d.z)
bw=.312; bh=bw*1300/1500; c0=ontable(334,650); BT=Matrix.Translation(c0)@Matrix.Rotation(-az*.75,4,'Z')@Matrix.Rotation(-math.radians(12),4,'X'); B3=BT.to_3x3()   # table-top whiteboard on an easel foot
box(-bw/2-.009,bw/2+.009,.0005,.012,.006,bh+.024,alu,.003,BT); quad(BT@V((-bw/2,0,.015)),B3@V((bw,0,0)),B3@V((0,0,bh)),paper); box(-bw/2+.02,bw/2-.02,-.022,.004,.002,.009,alu,.002,BT)
for i,cc in enumerate((red,ringB,dark)): cyl(BT@V((-.10+i*.075,-.012,.014)),BT@V((-.045+i*.075,-.012,.014)),.0045,cc)
for sx in(-1,1): cyl(BT@V((sx*.12,.01,.20)),(c0.x+sx*.12*math.cos(az*.75),c0.y+.16,.003),.004,steel)
# laser goggles (OD filter for 532 nm: orange) folded on the table
gp=ontable(330,722); GT=Matrix.Translation(gp)@Matrix.Rotation(-az+.35,4,'Z')
for k in(-1,1):
  q=GT@V((k*.036,0,.028)); ax=GT.to_3x3()@V((k*.22,-1,.12)); lathe(q,[(.026,-.005),(.031,-.005),(.031,.012),(.026,.012)],dark,ax=ax); cyl(q-ax.normalized()*.001,q+ax.normalized()*.0015,.0268,orange); cyl(GT@V((k*.066,.01,.034)),GT@V((k*.052,.125,.006)),.0035,dark)
box(-.010,.010,-.004,.004,.026,.038,dark,.002,GT)
kx=onwall(640,150).x; kz=onwall(640,165).z; v=[]; nu,nv=60,34
for j in range(nv):
  t=j/(nv-1); w=.05+.10*min(1,t*7)**.5+.04*t
  for i in range(nu): q=i/(nu-1)*2-1; v.append((kx+q*w,YW-.05-.035*math.cos(q*1.4)-.014*math.sin(q*13+t*1.5)*min(1,t*2),kz-t*.95-.05*abs(q)*(1-t)))
for q in(-1,1): cyl((kx+q*.075,YW-.055,kz-.075),(kx+q*.185,YW-.07,kz-.62),.020,cloth,.046)
polv=[(kx-.035,YW-.092,kz-.03),(kx+.035,YW-.092,kz-.03),(kx+.004,YW-.098,kz-.27)]; add(mesh(polv,[(0,1,2)]),M('neck',(.16,.19,.24),.9))
add(mesh(v,[(j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)]),cloth,None,2); cyl((kx,YW,kz),(kx,YW-.08,kz+.01),.007,steel)
v=[];cx=onwall(150,300).x
for i in range(140): x=cx-1.15+i*.0085; y=YW-.25+.04*math.sin(i*.55)+.015*math.sin(i*.23); v+=[(x,y,-.85),(x,y,2.4)]
add(mesh(v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(139)]),M('cur',(.03,.034,.045),.9),None,2)
# shelf with glassware behind
s0,s1=onwall(540,330).x,onwall(1010,330).x; sz=onwall(800,372).z; wbox(s0,s1,sz-.02,sz,.24,wood); rr=random.Random(7); x=s0+.08
liq=[(.10,.35,.55),(.55,.30,.08),(.12,.45,.35),None,None]
def bottle(x,y,z,k):
  h=rr.uniform(.13,.22); r=rr.uniform(.028,.045); c=rr.choice(liq)
  if k==0: p=[(0,0),(r,0),(r,h*.62),(r*.4,h*.80),(r*.4,h)]
  elif k==1: r*=1.35; p=[(0,0),(r,0),(r,.006),(r*.33,h*.62),(r*.33,h),(r*.40,h)]
  elif k==2: p=[(0,0),(r,0),(r,h*.75),(r*1.06,h*.77)]
  else: r=.014; h*=1.4; p=[(.035,0),(.035,.006),(r,.010),(r,h),(r*1.3,h)]
  lathe((x,y,z),p,gls)
  if k==0: cyl((x,y,z+h),(x,y,z+h+.022),r*.5,rr.choice([ringB,dark,red]))
  if c and k<3: lathe((x,y,z+.003),[(0,0),(r*.93,0),(r*(.93 if k!=1 else .62),h*.32),(0,h*.32)],M('q',c,.05,tr=.8,ior=1.33))
while x<s1-.06: bottle(x,YW-rr.uniform(.09,.16),sz,rr.choice([0,0,1,2,3])); x+=rr.uniform(.085,.14)
# equipment rack at the right
ry=YW-.55; r0=onwall(1395,450,ry).x; box(r0,r0+.62,ry,YW-.02,-.85,1.02,M('rk',(.035,.04,.05),.5),.004); rr=random.Random(5); z=-.05
cols=[((.1,1,.3),9),((.1,1,.3),9),((1,.45,.05),10),((.15,.45,1),12)]; LED=[]
while z<.95:
  h=rr.choice([.09,.09,.135]); box(r0+.03,r0+.59,ry-.012,ry,z,z+h-.006,rr.choice([ano,anoG,ano]),.002)
  for k in range(rr.randint(2,6)): q=(r0+.07+k*.03,ry-.0135,z+h*.35); cc=rr.choice(cols); cyl(q,(q[0],ry-.012,q[2]),.0042,led(*cc)); LED.append((proj(q),cc[0]))
  for k in range(rr.randint(0,3)): cyl((r0+.54-k*.06,ry-.03,z+h*.45),(r0+.54-k*.06,ry-.012,z+h*.45),.017,alu)
  z+=h
# ---------- light: dimmed room, cool
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; bgn=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); on=w.node_tree.nodes.get('World Output') or w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(bgn.outputs[0],on.inputs[0]); bgn.inputs[0].default_value=(.10,.15,.24,1); bgn.inputs[1].default_value=.20
light((-1.1,-1.0,1.9),(.25,.05,.2),1.0,15,(.74,.86,1))
light((-.3,1.35,1.9),(.3,.1,.25),.9,13,(.62,.80,1),.3)
light((2.2,-.9,1.5),(.9,.1,.2),.8,7,(1,.88,.74))
light((-.8,.7,2.3),(-.6,1.75,.2),1.6,30,(.66,.80,1),.4)
light((.36,.02,1.0),(.42,.34,.30),.45,15,(.86,.93,1),.14)
# ---------- render
S.render.engine='CYCLES'; C=S.cycles; C.samples=max(SPP,1); C.use_adaptive_sampling=True; C.adaptive_threshold=.02; C.use_denoising=True; C.denoiser='OPENIMAGEDENOISE'; C.max_bounces=9; C.transmission_bounces=8; C.sample_clamp_indirect=4; C.caustics_reflective=False; C.caustics_refractive=False; C.blur_glossy=.6
bpy.context.view_layer.update()
info=dict(screen=SR,obj=proj(OBJ),path=[proj(p) for p in path],board=[proj(BT@V((-bw/2,0,bh))),proj(BT@V((bw/2,0,0)))],table=proj((OBJ.x,TY0,0)),tablebot=proj((OBJ.x,TY0,-.18)),ends=[proj((0,0,.2)),proj((XE,0,.2))],doortop=[proj(Dm@V((x,-CL,0))) for x in(0,CX)],mbot=proj(b0),mz=mc.z,leds=LED,camera=[list(co.location),cam.lens])
print(json.dumps(info)); json.dump(info,open(D+'info.json','w'))
if SPP:
  f=os.path.abspath(OUT)+'.exr'; S.render.image_settings.file_format='OPEN_EXR'; S.render.image_settings.color_depth='32'; S.render.filepath=f
  bpy.ops.render.render(write_still=True); im=bpy.data.images.load(f)
  a=np.array(im.pixels[:],dtype=np.float32).reshape(H,W,4)[::-1,:,:3]; np.save(OUT,a); print('range',a.min(),a.max(),np.median(a))
