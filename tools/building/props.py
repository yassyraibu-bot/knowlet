"""受け取りの演出で使う小物（コイン、鍵、判子）。python props.py 出力先"""
import bpy,sys,math,bmesh
from mathutils import Vector as V
OUT=sys.argv[1]; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; r.film_transparent=True; r.image_settings.color_mode='RGBA'; r.resolution_x=r.resolution_y=400
sc.cycles.samples=64; sc.cycles.use_denoising=True; sc.view_settings.view_transform='Standard'
lin=lambda h:tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
def M(c,rough=.3,metal=0,coat=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]; b.inputs['Base Color'].default_value=lin(c); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat; return m
gold=M('ffb52e',.2,1); gold2=M('e08a12',.35,1); brass=M('d9a441',.22,1); tagm=M('2f6bff',.45,0,.4); wood=M('6b2f14',.35,0,.8); red=M('c81e1e',.6); white=M('f6f1e6',.6); ring=M('c8ccd6',.2,1)
O=[]
def add(o,m,b=0,smooth=False):
    o.data.materials.append(m); O.append(o)
    if smooth:
        for p in o.data.polygons: p.use_smooth=True
    if b: q=o.modifiers.new('b','BEVEL'); q.width=b; q.segments=4; q.limit_method='ANGLE'; q.angle_limit=.6
    return o
def poly(pts,y0,y1,m,b=.02):
    n=len(pts); me=bpy.data.meshes.new('p'); me.from_pydata([(x,y0,z) for x,z in pts]+[(x,y1,z) for x,z in pts],[],[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
    k=bmesh.new(); k.from_mesh(me); bmesh.ops.recalc_face_normals(k,faces=k.faces); k.to_mesh(me); k.free(); o=bpy.data.objects.new('p',me); sc.collection.objects.link(o); return add(o,m,b)
circ=lambda x,z,q,n=72:[(x+q*math.cos(2*math.pi*i/n),z+q*math.sin(2*math.pi*i/n)) for i in range(n)]
def torus(p,R,q,m,rot=(math.pi/2,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=q,location=p,rotation=rot,major_segments=80,minor_segments=20); return add(bpy.context.object,m,0,True)
def cyl(p,R,h,m,rot=(math.pi/2,0,0),b=.02):
    bpy.ops.mesh.primitive_cylinder_add(radius=R,depth=h,location=p,rotation=rot,vertices=72); return add(bpy.context.object,m,b)
def coin():
    cyl((0,0,0),.92,.16,gold,b=.03); torus((0,-.08,0),.84,.055,gold); cyl((0,-.075,0),.78,.03,gold2,b=.005)
    # 街の建物の印: 高さの違う3棟
    for x0,x1,h in((-.46,-.18,.12),(-.14,.16,.50),(.20,.46,.28)): poly([(x0,-.40),(x1,-.40),(x1,h),(x0,h)],-.07,-.15,gold,.025)
    poly([(-.14,.50),(.16,.50),(.01,.66)],-.07,-.15,gold,.02)
    for x,z in((.01,.30),(.01,.05),(.01,-.20),(.33,.08),(.33,-.17),(-.32,-.06),(-.32,-.25)): poly([(x-.05,z-.05),(x+.05,z-.05),(x+.05,z+.05),(x-.05,z+.05)],-.14,-.155,gold2,0)
def key():
    torus((0,0,.52),.27,.075,brass); torus((0,0,.52),.13,.03,brass)
    for a in(0,90,180,270): cyl((.2*math.cos(math.radians(a)),0,.52+.2*math.sin(math.radians(a))),.03,.12,brass,(0,math.radians(90-a),0),.005)
    cyl((0,0,-.22),.065,.98,brass,(0,0,0)); 
    for z in(.20,.12,-.62): torus((0,0,z),.075,.03,brass,(0,0,0))
    poly([(.04,-.36),(.30,-.36),(.30,-.44),(.20,-.44),(.20,-.50),(.32,-.50),(.32,-.60),(.04,-.60)],.035,-.035,brass,.012)
    torus((-.18,-.02,.82),.13,.018,ring,(math.pi/2,0,.3))
    poly([(-.62,.62),(-.50,.74),(-.24,.74),(-.24,.18),(-.62,.18)],.02,-.03,tagm,.03); poly([(-.56,.52),(-.30,.52),(-.30,.26),(-.56,.26)],-.025,-.036,white,.01); cyl((-.36,-.03,.64),.035,.03,ring,b=.005)
def hanko():
    pr=[(.30,-.80),(.31,-.60),(.31,-.42),(.25,-.30),(.19,-.05),(.20,.25),(.27,.52),(.30,.68),(.24,.80),(.10,.86)]; N=72; v=[(q*math.cos(2*math.pi*i/N),q*math.sin(2*math.pi*i/N),z) for q,z in pr for i in range(N)]; f=[(a*N+i,a*N+(i+1)%N,(a+1)*N+(i+1)%N,(a+1)*N+i) for a in range(len(pr)-1) for i in range(N)]
    me=bpy.data.meshes.new('h'); me.from_pydata(v,[],f+[tuple(range(N)),tuple(range(len(v)-N,len(v)))]); o=bpy.data.objects.new('h',me); sc.collection.objects.link(o); add(o,wood,0,True)
    torus((0,0,-.50),.312,.022,brass,(0,0,0)); torus((0,0,-.40),.300,.014,brass,(0,0,0)); cyl((0,0,-.84),.30,.09,red,(0,0,0),.01)
def light(loc,e,size,col):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=V(loc).to_track_quat('Z','Y').to_euler()
light((-3,-4,5),420,2,(1,.96,.88)); light((4,-3,1),140,2,(.8,.9,1))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; b=[n for n in t.nodes if n.type=='BACKGROUND'][0]
g=t.nodes.new('ShaderNodeTexCoord'); s=t.nodes.new('ShaderNodeSeparateXYZ'); a=t.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.5; a.inputs[2].default_value=.5; q=t.nodes.new('ShaderNodeValToRGB'); e=q.color_ramp.elements
e[0].color=(.10,.09,.08,1); e[1].color=(.75,.87,1,1)
for p,k in((.40,.22),(.50,.95),(.56,.35),(.72,1.1)): e.new(p).color=(k,k*.97,k*.93,1)
t.links.new(g.outputs['Generated'],s.inputs[0]); t.links.new(s.outputs[2],a.inputs[0]); t.links.new(a.outputs[0],q.inputs[0]); t.links.new(q.outputs[0],b.inputs[0]); b.inputs[1].default_value=.9
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=2.1; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o
for f,loc in((coin,(-1.4,-9,1.2)),(key,(-1.5,-9,1.5)),(hanko,(-1,-9,3.6))):
    o.location=loc; o.rotation_euler=V(loc).to_track_quat('Z','Y').to_euler(); f(); r.filepath=f'{OUT}/{f.__name__}.png'; bpy.ops.render.render(write_still=True)
    for z in O: bpy.data.objects.remove(z)
    O.clear()
