"""案内役のふくろう。python owl.py 出力 サンプル数 bust|eyes 目(0閉-1開) dim|gold 幅 高さ"""
import bpy,sys,math,random
from mathutils import Vector as V, Matrix
OUT,SPP,CAM,OPEN,MOOD,W,H=sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4]),sys.argv[5],int(sys.argv[6]),int(sys.argv[7])
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; r.film_transparent=True
r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.resolution_x,r.resolution_y=W,H; r.threads_mode='FIXED'; r.threads=2
sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.view_settings.view_transform='Standard'
rd=random.Random(3); G=False; KIN=MOOD.startswith('kin'); FACE=MOOD.endswith('face')
lin=lambda h:tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))
def M(col,rough=.5,metal=0,emit=0,coat=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]; c=(*lin(col),1)
    b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=emit
    return m
vs,fs,cs=[],[],[]
mix=lambda a,b,t:tuple(a[i]+(b[i]-a[i])*t for i in range(3))
def feather(p,d,n,L,wd,c0,c1,bend=.12,bars=0):
    d=d.normalized(); n=(n-d*n.dot(d)).normalized(); s=d.cross(n); k=len(vs); N=7; j=rd.uniform(.82,1.15)
    for i in range(N+1):
        t=i/N; w=wd*math.sin(math.pi*min(1,.12+.88*t)**.75)*(1 if t<1 else 0)*.5+(.0 if t<1 else 0); q=p+d*(L*t)+n*(bend*L*(t-t*t*1.5)+.012)
        c=mix(c0,c1,t**1.5); 
        if bars and int(t*bars*2)%2: c=mix(c,(.02,.02,.06),.6)
        for u,h in((-1,0),(0,.16),(1,0)): vs.append(tuple(q+s*(u*w)+n*(h*w))); cs.append(tuple(x*j*(1.25 if u==0 else 1) for x in c))
    for i in range(N):
        a=k+i*3; fs.extend([(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)])
navy,mid,sky,white,goldc=map(lin,('0b0908','241c1a','4a3b36','8d7a6c','7a5a2c'))
E=[V((-.47,-.86,.08)),V((.47,-.86,.08))]; R=V((1.28,1.0,1.04))
def surf(x,z,C=V((0,0,0)),R=R):
    q=1-((x-C.x)/R.x)**2-((z-C.z)/R.z)**2
    if q<=0: return None
    p=V((x,C.y-R.y*math.sqrt(q),z)); n=V(((p.x-C.x)/R.x**2,(p.y-C.y)/R.y**2,(p.z-C.z)/R.z**2)).normalized(); return p,n
# 体
BC,BR=V((0,.25,-2.1)),V((1.75,1.2,1.75))
z=-3.4
while z<-.45:
    x=-1.7
    while x<1.7:
        s=surf(x+rd.uniform(-.04,.04),z+rd.uniform(-.04,.04),BC,BR)
        if s:
            p,n=s; a=abs(x)/1.7; feather(p,V((x*.25,-.05,-1)),n+V((0,0,.25)),.46,.27,mix(white,mid,min(1,a*1.5+.1)),mix(sky,navy,min(1,a*1.6)),.1,3)
        x+=.15
    z+=.13
# 頭のうしろから外側
for i in range(1500):
    t=(i+.5)/1500; ph=i*2.39996; y=1-2*t; q=math.sqrt(1-y*y); n0=V((q*math.cos(ph),y,q*math.sin(ph)))  # y 手前=負
    p=V((n0.x*R.x,n0.y*R.y,n0.z*R.z)); n=V((n0.x/R.x,n0.y/R.y,n0.z/R.z)).normalized()
    if n0.y<-.35 and ((abs(p.x)-.47)/.62)**2+((p.z-.0)/.74)**2<1: continue
    if n0.y>.6: continue
    d=V((n0.x*1.1,.35,n0.z*.9-.25)); feather(p,d,n,.34,.2,mid,navy if n0.z<.2 else mix(navy,mid,.4),.1,2)
# 顔の円盤（目から外へ）
for side,e in zip((-1,1),E):
    for ring in range(9,-1,-1):
        rr=.30+ring*.045
        for k in range(46):
            a=2*math.pi*(k+.5*(ring%2))/46+rd.uniform(-.03,.03); dx,dz=math.cos(a),math.sin(a); x=e.x+dx*rr; zz=e.z+dz*rr*1.12
            if x*side<.03: continue
            s=surf(x,zz)
            if not s: continue
            p,n=s; f=ring/9; c=mix(white,sky,f*.75) if ring<8 else navy
            feather(p+V((0,-.03+.03*f,0)),V((dx,.18,dz)),n,.17+.05*f,.075,c,mix(c,navy,.35 if ring<8 else .1),.18)
    # 眉（鋭い V）と耳の羽
    for row in range(4):
        for k in range(17):
            t=k/16; x=side*(.10+.98*t); zz=.26+.62*t**1.05+row*.06-.02
            s=surf(min(1.2,max(-1.2,x)),min(.95,zz)*(1 if abs(x)<1 else .8)); 
            if not s: s=(V((x,-.25,zz)),V((side*.3,-1,.3)).normalized())
            p,n=s; p=V((x,p.y-.13+.05*t+row*.03,zz)); c=goldc if row==0 else (white if row==1 else mid)
            feather(p,V((side*1.0,.12,.62+.25*t)),n+V((0,-.4,0)),.32+.16*t,.12,c,mix(c,navy,.25 if row<2 else .6),.1)
    for k in range(16):
        t=k/15; p=V((side*(.72+.36*t),-.28+.1*(k%3),.72-.1*t)); feather(p,V((side*(.45+.35*t),.1,1.0-.25*t)),V((side*.2,-1,.2)),.95-.35*abs(t-.45),.2,mid,navy if k%2 else mix(navy,sky,.35),.08,4)
# 額
for i in range(9):
    for k in range(9):
        x=(k-4)*.075; zz=.32+i*.085; s=surf(x,zz)
        if s: p,n=s; feather(p-V((0,.03,0)),V((x*.6,.1,1)),n,.2,.1,mix(white,mid,min(1,i/5)),mix(sky,navy,min(1,i/5)),.1)
for i in range(7):
    for sd in(-1,1): feather(V((sd*.05,-1.02,-.08-i*.03)),V((sd*(.6+.1*i),.0,-.5-.09*i)),V((0,-1,0)),.24,.05,white,sky,.2)
me=bpy.data.meshes.new('f'); me.from_pydata(vs,[],fs); ca=me.color_attributes.new('c','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',[x for c in cs for x in(*c,1)])
fm=M('ffffff',.55); nt=fm.node_tree; b=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'][0]; at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='c'; nt.links.new(at.outputs['Color'],b.inputs['Base Color']); b.inputs['Sheen Weight'].default_value=.25
me.materials.append(fm); 
for p in me.polygons: p.use_smooth=True
sc.collection.objects.link(bpy.data.objects.new('f',me))
def ball(p,s,m,sc3=(1,1,1),rot=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=40,radius=s,location=p); o=bpy.context.object; o.scale=sc3; o.data.materials.append(m); bpy.ops.object.shade_smooth()
    if rot: o.rotation_euler=rot
    return o
ball((0,.05,0),1,M('050404',.9),(R.x*.97,R.y*.97,R.z*.97)); ball(BC,1,M('050404',.9),(BR.x*.96,BR.y*.96,BR.z*.96))
# 目：虹彩は放射もようつき
iris=M('ffb200',.25,0,0,1); nt=iris.node_tree; b=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'][0]
tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sx.inputs[0])
at2=nt.nodes.new('ShaderNodeMath'); at2.operation='ARCTAN2'; nt.links.new(sx.outputs['Z'],at2.inputs[0]); nt.links.new(sx.outputs['X'],at2.inputs[1])
ns=nt.nodes.new('ShaderNodeTexNoise'); ns.noise_dimensions='1D'; ns.inputs['Scale'].default_value=16; ns.inputs['Detail'].default_value=4; nt.links.new(at2.outputs[0],ns.inputs['W'])
x2=nt.nodes.new('ShaderNodeVectorMath'); x2.operation='MULTIPLY'; x2.inputs[1].default_value=(1,0,1); nt.links.new(tc.outputs['Object'],x2.inputs[0]); ln=nt.nodes.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; nt.links.new(x2.outputs[0],ln.inputs[0])
ad=nt.nodes.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.10; nt.links.new(ns.outputs[0],ad.inputs[0]); nt.links.new(ln.outputs['Value'],ad.inputs[2])
cr=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(ad.outputs[0],cr.inputs[0]); el=cr.color_ramp.elements
P=.10
stops=[(0,'020208'),(P+.045,'020208'),*(((P+.06,'fff0b0'),(P+.12,'ffc02a'),(.30,'c87800'),(.345,'4a2600'),(.375,'050302')) if KIN else ((P+.06,'ffb060'),(P+.10,'ff3a10'),(.29,'b00808'),(.345,'3a0202'),(.375,'050202')))]
el[0].position=0; el[0].color=(*lin(stops[0][1]),1); el[1].position=stops[-1][0]; el[1].color=(*lin(stops[-1][1]),1)
for p,c in stops[1:-1]: q=el.new(p); q.color=(*lin(c),1)
nt.links.new(cr.outputs[0],b.inputs['Base Color']); nt.links.new(cr.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.5
lid=M('1c1512',.55); rim=M('05060f',.3,0,0,.6)
for sd,e in zip((-1,1),E):
    c=e+V((0,.10,0)); ball(c,.345,iris); ball(c+V((0,.02,0)),.362,rim,(1.06,.86,1.08))
    # まぶた：上から下りる球のふた。内側ほど低く、にらむ形
    import bmesh
    for up in(1,-1):
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=64,v_segments=40,radius=.366)
        if up==1: ang=math.radians(-6+62*OPEN); tilt=.38 if OPEN<1 else .42
        else: ang=math.radians(7+48*OPEN); tilt=.12
        n=V((0,math.sin(ang),math.cos(ang))) if up==1 else V((0,math.sin(ang),-math.cos(ang)))
        n=Matrix.Rotation(-sd*tilt*(1 if up==1 else -1)*(.35+.65*OPEN),3,'Y')@n
        bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=V((0,0,0)),plane_no=n,clear_inner=True)
        m2=bpy.data.meshes.new('l'); bm.to_mesh(m2); bm.free(); m2.materials.append(lid)
        for p in m2.polygons: p.use_smooth=True
        o=bpy.data.objects.new('l',m2); sc.collection.objects.link(o); o.location=c; o.modifiers.new('s','SOLIDIFY').thickness=.03
# くちばし
bk=M('2b2420',.22,.6,0,1); vb,fb=[],[]; N=20; K=14
for i in range(K+1):
    t=i/K; w=.135*(1-t)**.65; cx=V((0,-1.0-.26*math.sin(t*2.2),.0-.52*t))
    for j in range(N): a=2*math.pi*j/N; vb.append(tuple(cx+V((math.cos(a)*w,math.sin(a)*w*1.1,0))))
for i in range(K):
    for j in range(N): fb.append((i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j))
mb=bpy.data.meshes.new('b'); mb.from_pydata(vb,[],fb); mb.materials.append(bk)
for p in mb.polygons: p.use_smooth=True
sc.collection.objects.link(bpy.data.objects.new('b',mb))
def light(loc,e,size,col,tgt=(0,0,-.2)):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(V(loc)-V(tgt)).to_track_quat('Z','Y').to_euler()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=[n for n in w.node_tree.nodes if n.type=='BACKGROUND'][0]; bg.inputs[0].default_value=(.3,.4,1,1); bg.inputs[1].default_value=.35 if G else .06
rim=(1,.62,.18) if KIN else (1,.10,.03)
if FACE: light((-3.6,-2.4,3.6),230,1.2,(1,.72,.35) if KIN else (1,.42,.24)); light((3.8,-1.2,-1.6),260,1.2,rim); light((3.2,2.6,3),900,1.5,rim); light((-3.2,2.6,2.4),700,1.5,rim); light((0,-7,-3),40,2,rim)
else: light((3.2,2.6,2.8),1500,1.2,rim); light((-3.2,2.6,2.8),1500,1.2,rim); light((0,3,4.5),700,2,rim); light((0,-7,-4),30,3,rim)
bg.inputs[1].default_value=.02
c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; c.lens=70; c.sensor_width=36
if CAM=='bust': o.location=(0,-11.2,-.55); tg=V((0,0,-.62))
else: o.location=(0,-6.2,.0); tg=V((0,0,.13))
o.rotation_euler=(o.location-tg).to_track_quat('Z','Y').to_euler()
r.filepath=OUT; bpy.ops.render.render(write_still=True)
