"""リールの図柄。すべて手づくり。python symd.py 出力先 [描く図柄の名前...]"""
import bpy,sys,math,bmesh
from mathutils import Vector as V
OUT=sys.argv[1]; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; r.film_transparent=True; r.image_settings.color_mode='RGBA'; r.resolution_x=r.resolution_y=320; r.threads_mode='FIXED'; r.threads=2
sc.cycles.samples=40; sc.cycles.use_denoising=True; sc.view_settings.view_transform='Standard'
lin=lambda h:tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))
def M(col,rough=.4,metal=0,emit=0,coat=.5):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]; c=(*lin(col),1); b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=emit
    return m
gold=M('ffb91f',.22,1); gold2=M('ffd766',.3,.8); ink=M('1a1240',.35); blue=M('2f6bff'); page=M('fff8e8',.7); red=M('ff3d6e'); teal=M('12b8a0'); amber=M('ffb000',.15,0,.6); white=M('ffffff',.4); steel=M('c9d3ea',.25,.9); bulbm=M('ffe88a',.15,0,.7); beak=M('ff7a1a')
crim=M('c80c14',.2,.5,.16,1); crim2=M('ff2a18',.35,.2,.35); dgold=M('c98a2c',.25,1); bronze=M('8a5a24',.32,1); iron=M('5a5e68',.3,1); silver=M('c8ccd8',.22,1); blk=M('0a0707',.3,.4); red=M('ff2200',.2,0,2.5); leather=M('3a1512',.55); paper=M('b59a6a',.8); eyeg=M('ffb520',.15,.1,1.1,1)
O=[]
def poly(pts,y0,y1,m,bev=.03):   # 正面(xz)の形を手前(-y)へ押し出す
    n=len(pts); me=bpy.data.meshes.new('p'); me.from_pydata([(x,y0,z) for x,z in pts]+[(x,y1,z) for x,z in pts],[],[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
    b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free(); me.materials.append(m); o=bpy.data.objects.new('p',me); sc.collection.objects.link(o); O.append(o)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=4; q.limit_method='ANGLE'; q.angle_limit=.6
    return o
circ=lambda x,z,q,n=64,s=1:[(x+q*math.cos(2*math.pi*i/n),z+q*s*math.sin(2*math.pi*i/n)) for i in range(n)]
def ball(p,s,m,sc3=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,radius=s,location=p); o=bpy.context.object; o.scale=sc3; o.data.materials.append(m); bpy.ops.object.shade_smooth(); O.append(o)
def torus(p,R,q,m):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=q,location=p,rotation=(math.pi/2,0,0),major_segments=64,minor_segments=20); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); O.append(o)

S7=[(-.72,.84),(.76,.84),(.76,.52),(.10,-.92),(-.40,-.92),(.24,.40),(-.42,.40),(-.42,.20),(-.72,.20)]
def scale(p,k,cx=.06,cz=.05): return [(cx+(x-cx)*k,cz+(z-cz)*k) for x,z in p]
def seven():
    poly(S7,.20,-.16,dgold,.05); inn=[(-.62,.74),(.65,.74),(.65,.50),(.01,-.82),(-.26,-.82),(.40,.50),(.40,.50),(-.52,.50),(-.52,.30),(-.62,.30)]
    poly([(-.63,.75),(.67,.75),(.67,.50),(.03,-.83),(-.25,-.83),(.40,.49),(-.51,.49),(-.51,.29),(-.63,.29)],-.14,-.30,crim,.04)
def gold7():   # 梟ノ刻 極の間に揃う7。磨いた金に、赤い石
    rich=M('ffa91c',.13,1); pale=M('ffc93f',.17,1); deep=M('6a0208',.3,.4); ruby=M('e0061c',.04,.1,.35,1)
    poly(S7,.24,-.12,rich,.07); poly([(-.63,.75),(.67,.75),(.67,.50),(.03,-.83),(-.25,-.83),(.40,.49),(-.51,.49),(-.51,.29),(-.63,.29)],-.10,-.18,deep,.02)
    poly([(-.59,.71),(.63,.71),(.63,.51),(.00,-.79),(-.18,-.79),(.45,.525),(-.55,.525),(-.55,.33),(-.59,.33)],-.15,-.34,pale,.05)
    poly([(.50,.735),(.625,.61),(.50,.485),(.375,.61)],-.36,-.47,ruby,.035)
    for i in range(2): x,z=.255-i*.215,-.02-i*.44; poly([(x,z+.085),(x+.085,z),(x,z-.085),(x-.085,z)],-.36,-.44,ruby,.025)
    # 金に映る、明るい所と暗い所の帯
    t=w.node_tree; g=t.nodes.new('ShaderNodeTexCoord'); v=t.nodes.new('ShaderNodeSeparateXYZ'); a=t.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.5; a.inputs[2].default_value=.5; q=t.nodes.new('ShaderNodeValToRGB')
    e=q.color_ramp.elements; e[0].position=0; e[0].color=(.02,.01,.005,1); e[1].position=1; e[1].color=(1,.95,.85,1)
    for p,k in((.30,.05),(.42,.9),(.50,1.3),(.56,.12),(.68,.35),(.80,1.5)): n=e.new(p); n.color=(k,k*.93,k*.8,1)
    t.links.new(g.outputs['Generated'],v.inputs[0]); t.links.new(v.outputs[2],a.inputs[0]); t.links.new(a.outputs[0],q.inputs[0]); t.links.new(q.outputs[0],b.inputs[0]); b.inputs[1].default_value=1.1
def eye():
    n=28; up=[(-.95+1.9*i/n,.62*math.sin(math.pi*i/n)**.8+.10*(1-abs(1-2*i/n))) for i in range(n+1)]; dn=[(.95-1.9*i/n,-.50*math.sin(math.pi*i/n)**.8) for i in range(1,n)]
    poly(up+dn,.16,-.14,dgold,.05); poly([(x*.84,z*.80+.01) for x,z in up+dn],-.10,-.18,blk,.02); ball((0,-.12,.04),.40,eyeg,(1,.35,1)); ball((0,-.24,.04),.17,blk,(.75,.25,1.25))
    for a in range(5): x=(a-2)*.30; h=.30-.04*abs(a-2); poly([(x-.07,.62-.10*abs(a-2)),(x+.07,.62-.10*abs(a-2)),(x*1.18,.62-.10*abs(a-2)+h)],.05,-.08,dgold,.02)
def bell():
    pr=[(.10,.86),(.20,.80),(.27,.60),(.33,.20),(.42,-.22),(.60,-.50),(.62,-.60)]; N=56; v=[(q*math.cos(2*math.pi*i/N),q*math.sin(2*math.pi*i/N),z) for q,z in pr for i in range(N)]; f=[(a*N+i,a*N+(i+1)%N,(a+1)*N+(i+1)%N,(a+1)*N+i) for a in range(len(pr)-1) for i in range(N)]
    me=bpy.data.meshes.new('b'); me.from_pydata([(x*1.12,y*.8,z) for x,y,z in v],[],f+[tuple(range(N)),tuple(range(len(v)-N,len(v)))]); me.materials.append(bronze)
    for p in me.polygons: p.use_smooth=len(p.vertices)==4
    o=bpy.data.objects.new('b',me); sc.collection.objects.link(o); O.append(o); torus((0,0,.86),.12,.045,bronze); ball((0,-.05,-.68),.15,iron)
    for z,w in((-.30,.50),(.10,.40)): poly([(-w*1.02,z),(w*1.02,z),(w*1.02,z+.05),(-w*1.02,z+.05)],-.30,-.44,dgold,.01)
def moon():
    n=40; a=[(.80*math.cos(t),.80*math.sin(t)) for t in[math.radians(55+250*i/n) for i in range(n+1)]]; b=[(.30+.63*math.cos(t),.63*math.sin(t)) for t in[math.radians(285-210*i/n) for i in range(n+1)]]
    poly(a+b,.12,-.14,silver,.05); ball((.36,-.05,.05),.13,red)
def feather():
    c,s=math.cos(-.5),math.sin(-.5); R=lambda q:[(x*c-z*s,x*s+z*c) for x,z in q]; n=20
    L=[(-.30*math.sin(math.pi*min(1,.06+.94*i/n))**.7*(1-.1*(i%4==3)),-.55+1.45*i/n) for i in range(n+1)]; poly(R(L+[(-x*.9,z) for x,z in L[::-1]]),.05,-.07,iron,.02); poly(R([(-.025,-.98),(.025,-.98),(.012,.86),(-.012,.86)]),-.06,-.13,silver,.008)
def tome():
    poly([(-.66,-.80),(.62,-.80),(.62,.80),(-.66,.80)],.2,-.2,leather,.05); poly([(-.56,-.72),(.70,-.72),(.70,.72),(-.56,.72)],.12,-.12,paper,.01)
    for x in(-.56,.40): 
        for z in(-.70,.50): poly([(x,z),(x+.2,z),(x+.2,z+.2),(x,z+.2)],-.18,-.25,bronze,.02)
    poly(circ(0,.0,.30),-.18,-.26,bronze,.03); ball((0,-.24,0),.15,red,(1,.4,1))
def light(loc,e,size,col):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=V(loc).to_track_quat('Z','Y').to_euler()
light((-2.5,-4,4.5),380,1.4,(1,.86,.68)); light((4,-2,.5),200,1.2,(1,.45,.25)); light((0,-3,-4),40,2,(1,.3,.1))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=[n for n in w.node_tree.nodes if n.type=='BACKGROUND'][0]; b.inputs[0].default_value=(.8,.87,1,1); b.inputs[1].default_value=.28
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=2.15; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; o.location=(-1.2,-9,1.1); o.rotation_euler=o.location.to_track_quat('Z','Y').to_euler()
for f in(seven,eye,bell,moon,feather,tome,gold7):   # gold7 は周りの光を変えるので最後
    if len(sys.argv)>2 and f.__name__ not in sys.argv[2:]: continue
    f(); r.filepath=f'{OUT}/y{f.__name__}.png'; bpy.ops.render.render(write_still=True)
    for q in O: bpy.data.objects.remove(q)
    O.clear()
