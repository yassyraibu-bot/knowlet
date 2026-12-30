"""右上のコイン。アプリで使うのは owl。python coin3.py 出力先 owl|city|gem 枚数 大きさ サンプル数 （枚数1なら正面のやや斜め、2以上なら半回転の連番。表と裏は同じ柄）"""
import bpy,sys,math,bmesh
from mathutils import Vector as V
OUT,KIND,N,RES,SPP=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; r.film_transparent=True; r.image_settings.color_mode='RGBA'; r.resolution_x=r.resolution_y=RES
sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.view_settings.view_transform='Standard'; sc.view_settings.exposure=.12
lin=lambda h:tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
def M(c,rough=.3,metal=0,coat=0,em=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]
    b.inputs['Base Color'].default_value=lin(c); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.05
    if em: b.inputs['Emission Color'].default_value=lin(c); b.inputs['Emission Strength'].default_value=em
    return m
gold=M('ffc944',.24,1); deep=M('ffb021',.42,1); dark=M('6a3205',.5,1); navy=M('06125a',.6,.55,0); blue=M('1a4dff',.08,.2,1,.35); amber=M('ff9a1f',.1,.2,1,.5); pupil=M('05060c',.05,0,1); lit=M('ffe08a',.3,0,.5,1.6)
O=[]
def add(o,m,b=0,smooth=False):
    o.data.materials.append(m); O.append(o)
    if smooth:
        for p in o.data.polygons: p.use_smooth=True
    if b: q=o.modifiers.new('b','BEVEL'); q.width=b; q.segments=3; q.limit_method='ANGLE'; q.angle_limit=.5
    return o
def poly(pts,y0,y1,m,b=.015):
    n=len(pts); me=bpy.data.meshes.new('p'); me.from_pydata([(x,y0,z) for x,z in pts]+[(x,y1,z) for x,z in pts],[],[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
    k=bmesh.new(); k.from_mesh(me); bmesh.ops.recalc_face_normals(k,faces=k.faces); k.to_mesh(me); k.free(); o=bpy.data.objects.new('p',me); sc.collection.objects.link(o); return add(o,m,b)
def torus(p,R,q,m):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=q,location=p,rotation=(math.pi/2,0,0),major_segments=96,minor_segments=18); return add(bpy.context.object,m,0,True)
def cyl(p,R,h,m,b=.02,vt=96,rot=(math.pi/2,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=R,depth=h,location=p,rotation=rot,vertices=vt); return add(bpy.context.object,m,b)
def ball(p,R,m,s=(1,1,1),rot=0):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=R,location=p,segments=40,ring_count=20); o=bpy.context.object; o.scale=s; o.rotation_euler=(0,rot,0); return add(o,m,0,True)
rad=math.radians
# 本体。縁のぎざぎざは両面で共通
T=.11
cyl((0,0,0),.93,T*2,gold,.03)
for i in range(84):
    a=2*math.pi*i/84; cyl((.935*math.cos(a),0,.935*math.sin(a)),.021,T*1.55,gold,0,10)
body=list(O); O.clear()
F=-T  # 表の面
torus((0,F,0),.855,.062,gold); cyl((0,F-.002,0),.80,.02,navy,.004)
for i in range(60):
    a=2*math.pi*i/60; ball((.755*math.cos(a),F-.012,.755*math.sin(a)),.021,gold)
torus((0,F-.01,0),.70,.014,gold)
def owl():
    z0=-.02
    # 翼のような羽角と頭
    head=[(0,.33),(.16,.37),(.34,.50),(.56,.60),(.53,.40),(.55,.14),(.50,-.14),(.36,-.38),(.18,-.53),(0,-.60)]
    poly([(x,z+z0) for x,z in head]+[(-x,z+z0) for x,z in head[-2:0:-1]],F,F-.05,deep,.03)
    # 胸の羽を3段
    for row,(z,n,w) in enumerate(((-.27,5,.155),(-.375,4,.145),(-.47,3,.13))):
        for i in range(n): ball(((i-(n-1)/2)*w,F-.05-.004*(3-row),z+z0),.082,gold,(1,.34,1.05))
    for s in(-1,1):
        torus((s*.245,F-.065,.07+z0),.205,.034,gold); cyl((s*.245,F-.05,.07+z0),.19,.03,dark,.004)
        for k in range(16):
            a=2*math.pi*k/16; ball((s*.245+.155*math.cos(a),F-.066,.07+z0+.155*math.sin(a)),.04,gold,(1,.35,.32),-a)
        ball((s*.245,F-.07,.07+z0),.115,blue,(1,.5,1)); ball((s*.235,F-.122,.07+z0),.05,pupil,(1,.4,1)); torus((s*.245,F-.075,.07+z0),.115,.013,gold)
        # 眉
        poly([(s*x,z+z0) for x,z in((.015,.17),(.10,.30),(.30,.40),(.55,.595),(.44,.36),(.27,.26),(.10,.16),(.035,.02))],F-.05,F-.125,gold,.02)
    # くちばし
    me=bpy.data.meshes.new('k'); me.from_pydata([(0,F-.05,.10+z0),(.075,F-.05,0+z0),(0,F-.05,-.20+z0),(-.075,F-.05,0+z0),(0,F-.19,-.01+z0)],[],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)]); o=bpy.data.objects.new('k',me); sc.collection.objects.link(o); add(o,gold,.008)
def city():
    B=-.40
    for x0,x1,h,y in((-.60,-.40,-.05,.05),(-.42,-.17,.22,.075),(.17,.40,.12,.075),(.38,.58,-.12,.05),(-.17,.17,.30,.105)):
        poly([(x0,B),(x1,B),(x1,h),(x0,h)],F,F-y,gold,.012)
        n=max(1,round((x1-x0)/.105)); c=(x1-x0)/n
        for i in range(n):
            z=B+.10
            while z<h-.06:
                if x0!=-.17 or z>-.02 or abs(x0+c*(i+.5))>.1: poly([(x0+c*(i+.5)+u,z+v) for u,v in((-.024,-.03),(.024,-.03),(.024,.03),(-.024,.03))],F-y+.004,F-y-.006,lit if (i*7+int(z*50))%3 else dark,0)
                z+=.105
    poly([(-.20,.29),(.20,.29),(0,.55)],F,F-.115,gold,.012); poly([(-.055,B),(.055,B),(.055,-.17),(0,-.11),(-.055,-.17)],F-.10,F-.112,dark,0)
    poly([(-.45,.20),(-.14,.20),(-.295,.33)],F,F-.085,gold,.01); ball((0,F-.05,.58),.035,gold)
    poly([(-.62,B-.05),(.62,B-.05),(.60,B+.01),(-.60,B+.01)],F,F-.125,gold,.012)
    for s in(-1,1): poly([(s*.42+.055*q*math.cos(rad(90+36*k)),.38+.055*q*math.sin(rad(90+36*k))) for k in range(10) for q in((1 if k%2==0 else .42),)],F,F-.03,lit,.004)
def gem():
    # 光条
    for k in range(16):
        a=2*math.pi*k/16; L=.64 if k%2==0 else .54; w=.075 if k%2==0 else .05; c,s=math.cos(a),math.sin(a)
        me=bpy.data.meshes.new('k'); q=lambda t,u:(t*c-u*s,t*s+u*c); p=[q(.30,w),q(L,0),q(.30,-w),q(.34,0)]; me.from_pydata([(p[0][0],F,p[0][1]),(p[1][0],F-.015,p[1][1]),(p[2][0],F,p[2][1]),(p[3][0],F-.085,p[3][1])],[],[(0,1,3),(1,2,3),(2,0,3)]); o=bpy.data.objects.new('k',me); sc.collection.objects.link(o); add(o,gold)
    cyl((0,F-.03,0),.385,.10,gold,.02); torus((0,F-.085,0),.35,.03,gold)
    for k in range(8):
        a=2*math.pi*(k+.5)/8; ball((.35*math.cos(a),F-.10,.35*math.sin(a)),.042,gold)
    # 輝石。面ごとに光る
    R=[(.325,.075,16,0),(.255,.15,8,.5),(.165,.185,8,0)]; v=[];f=[]
    for q,y,n,o in((.325,.075,16,0),(.25,.15,8,.0),(.16,.185,8,.5)): v.append([(q*math.cos(2*math.pi*(i+o)/n),F-y,q*math.sin(2*math.pi*(i+o)/n)) for i in range(n)])
    A,B,C=0,16,24; P=v[0]+v[1]+v[2]
    for i in range(8): f+=[(A+2*i,A+2*i+1,B+i),(A+2*i+1,A+(2*i+2)%16,B+(i+1)%8),(A+2*i+1,B+(i+1)%8,B+i),(B+i,B+(i+1)%8,C+i),(C+i,B+(i+1)%8,C+(i+1)%8)]
    f.append(tuple(range(C,C+8))); me=bpy.data.meshes.new('g'); me.from_pydata(P,[],f); me.update(); o=bpy.data.objects.new('g',me); sc.collection.objects.link(o)
    g=M('0f35ee',.03,.6,1,.05); add(o,g)
n0=len(O); {'owl':owl,'city':city,'gem':gem}[KIND]()
k={'owl':.9,'city':.97,'gem':1.08}[KIND]
from mathutils import Matrix
bpy.context.view_layer.update()
for o in O[n0:]: o.matrix_world=Matrix.Diagonal((k,1,k,1))@o.matrix_world
face=list(O)
root=bpy.data.objects.new('r',None); sc.collection.objects.link(root)
back=bpy.data.objects.new('b',None); sc.collection.objects.link(back); back.rotation_euler=(0,0,math.pi); back.parent=root
for o in body+face: o.parent=root
if N>1:
    for o in face:
        c=o.copy(); sc.collection.objects.link(c); c.parent=back
def light(loc,e,size,col,sy=None):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=size; l.color=col
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=V(loc).to_track_quat('Z','Y').to_euler()
light((-3,-4,5),380,1.6,(1,.97,.9)); light((4.5,-3,.5),170,.8,(.75,.87,1),4); light((-4.5,-2.5,-1.5),90,.6,(1,.8,.55),3); light((0,-6,-4),60,3,(1,.75,.45))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; b=[n for n in t.nodes if n.type=='BACKGROUND'][0]
g=t.nodes.new('ShaderNodeTexCoord'); s=t.nodes.new('ShaderNodeSeparateXYZ'); a=t.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.5; a.inputs[2].default_value=.5; q=t.nodes.new('ShaderNodeValToRGB'); e=q.color_ramp.elements
e[0].color=(.06,.04,.03,1); e[1].color=(.8,.9,1,1)
for p,k in((.38,.12),(.47,.75),(.53,.55),(.66,1.1),(.76,.3)): e.new(p).color=(k,k*.95,k*.88,1)
t.links.new(g.outputs['Generated'],s.inputs[0]); t.links.new(s.outputs[2],a.inputs[0]); t.links.new(a.outputs[0],q.inputs[0]); t.links.new(q.outputs[0],b.inputs[0]); b.inputs[1].default_value=.85
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=2.04; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o
FLAT=N==0  # 枚数0 なら、寝かせたコイン（積むための絵）
if FLAT: root.rotation_euler=(-math.pi/2,0,rad(12)); N=1
loc=(0,-9,4.8) if FLAT else (0,-9,1.1); o.location=loc; o.rotation_euler=V(loc).to_track_quat('Z','Y').to_euler()
for i in range(N):
    if not FLAT: root.rotation_euler=(0,0,rad(-14)+(math.pi*i/N if N>1 else 0))
    r.filepath=f'{OUT}/{KIND}_{"flat" if FLAT else f"{i:02d}"}.png'; bpy.ops.render.render(write_still=True)
