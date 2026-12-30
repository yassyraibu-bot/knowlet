import bpy,math,random,os
HERE=os.path.dirname(os.path.abspath(__file__))
from mathutils import Vector as V
lin=lambda h:tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))
def start(w,h,samples,threads=2):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; r.film_transparent=True; r.image_settings.color_mode='RGBA'; r.resolution_x=w; r.resolution_y=h; r.threads_mode='FIXED'; r.threads=threads
    sc.cycles.samples=samples; sc.cycles.use_denoising=True; sc.view_settings.view_transform='Standard'; sc.view_settings.look='Medium High Contrast' if 0 else 'None'; return sc
def M(col,rough=.4,metal=0,emit=0,coat=.3,bump=0,bs=8,wear=0,dark='100a06'):
    m=bpy.data.materials.new('m'); m.use_nodes=True; t=m.node_tree; b=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0]; c=(*lin(col),1); b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.08
    if emit: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=emit
    if bump or wear:
        g=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bs; n.inputs['Detail'].default_value=8; t.links.new(g.outputs['Object'],n.inputs['Vector'])
        if bump: u=t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=.3; t.links.new(n.outputs[0],u.inputs['Height']); t.links.new(u.outputs[0],b.inputs['Normal'])
        if wear:   # くぼみに古びた暗さを残す
            a=t.nodes.new('ShaderNodeAmbientOcclusion'); a.inputs['Distance'].default_value=wear; q=t.nodes.new('ShaderNodeValToRGB'); e=q.color_ramp.elements; e[0].position=.35; e[0].color=(*lin(dark),1); e[1].position=.85; e[1].color=c; t.links.new(a.outputs['AO'],q.inputs[0]); t.links.new(q.outputs[0],b.inputs['Base Color'])
    return m
def shape(loops,y,ext,bev,m,seg=3,cyc=True):
    """正面(xz)の形。2つ目以降の輪は穴になる。y=奥行きの中心 ext=厚みの半分"""
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=seg; c.offset=-bev
    for l in loops:
        s=c.splines.new('POLY'); s.points.add(len(l)-1); s.use_cyclic_u=True
        for p,(x,z) in zip(s.points,l): p.co=(x,z,0,1)
    o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o); o.rotation_euler=(math.pi/2,0,0); o.location=(0,y,0); c.materials.append(m); return o
def rr(x0,z0,x1,z1,r,n=8):
    o=[]
    for cx,cz,a in((x1-r,z1-r,0),(x0+r,z1-r,90),(x0+r,z0+r,180),(x1-r,z0+r,270)): o+=[(cx+r*math.cos(math.radians(a+90*i/n)),cz+r*math.sin(math.radians(a+90*i/n))) for i in range(n+1)]
    return o
def tube(pts,rad,m,y=0,taper=None,cyc=False,res=6):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=rad; c.bevel_resolution=res; c.use_fill_caps=True; s=c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=cyc
    for i,(p,q) in enumerate(zip(s.points,pts)): p.co=(q[0],y if len(q)<3 else q[2],q[1],1); p.radius=taper(i/(len(pts)-1)) if taper else 1
    s.use_smooth=True; o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); c.materials.append(m); return o
def leaf(x,z,ang,L,W,m,y=0,h=.5,curl=.25,n=14):
    """羽根1枚。真ん中の筋が手前へ盛り上がる。ang=伸びる向き(度)"""
    a=math.radians(ang); d=(math.cos(a),math.sin(a)); p=(-d[1],d[0]); v=[];f=[]
    for i in range(n+1):
        t=i/n; w=W*math.sin(math.pi*min(1,.08+.92*t)**.75)**.8*(1-.12*(i%3==2)); q=curl*L*t*t; c=(x+d[0]*L*t+p[0]*q,z+d[1]*L*t+p[1]*q); u=h*(1-.5*t)
        v+=[(c[0]+p[0]*w,y,c[1]+p[1]*w),(c[0]+p[0]*w*.5,y-u*.75,c[1]+p[1]*w*.5),(c[0],y-u,c[1]),(c[0]-p[0]*w*.5,y-u*.75,c[1]-p[1]*w*.5),(c[0]-p[0]*w,y,c[1]-p[1]*w)]
        if i: k=5*i; f+=[(k-5+j,k-4+j,k+1+j,k+j) for j in range(4)]
    me=bpy.data.meshes.new('l'); me.from_pydata(v,[],f); me.materials.append(m); [setattr(q,'use_smooth',True) for q in me.polygons]; o=bpy.data.objects.new('l',me); bpy.context.scene.collection.objects.link(o); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=h*.2; return o
def ball(p,s,m,k=(1,1,1),seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=s,location=p); o=bpy.context.object; o.scale=k; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def lathe(pr,p,m,N=64,front=True):
    """(半径,手前への高さ) を回した形。front=正面を向く"""
    v=[(q*math.cos(2*math.pi*i/N),-h,q*math.sin(2*math.pi*i/N)) for q,h in pr for i in range(N)]; f=[(a*N+i,a*N+(i+1)%N,(a+1)*N+(i+1)%N,(a+1)*N+i) for a in range(len(pr)-1) for i in range(N)]+[tuple(range(len(v)-N,len(v)))]
    me=bpy.data.meshes.new('b'); me.from_pydata(v,[],f); me.materials.append(m); o=bpy.data.objects.new('b',me); bpy.context.scene.collection.objects.link(o); o.location=p
    for q in me.polygons: q.use_smooth=len(q.vertices)==4
    e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=.7; return o
def text(s,x,z,size,y,ext,bev,m,font=HERE+'/boku.ttf'):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.font=bpy.data.fonts.load(font,check_existing=True); c.size=size; c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=2; c.align_x='CENTER'; c.align_y='CENTER'; o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); o.rotation_euler=(math.pi/2,0,0); o.location=(x,y,z); c.materials.append(m); return o
def light(loc,e,size,col,to=(0,0,0)):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new('l',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(V(loc)-V(to)).to_track_quat('Z','Y').to_euler(); return o
def world(top=(1,.95,.88),k=.25,bands=((.22,.05),(.33,.9),(.40,.10),(.47,.03),(.56,.03),(.63,1.0),(.70,1.3),(.76,.12),(.88,1.3))):
    """金属に映り込む、明るい所と暗い所の帯"""
    sc=bpy.context.scene; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; b=[n for n in t.nodes if n.type=='BACKGROUND'][0]; g=t.nodes.new('ShaderNodeTexCoord'); v=t.nodes.new('ShaderNodeSeparateXYZ'); a=t.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.5; a.inputs[2].default_value=.5; q=t.nodes.new('ShaderNodeValToRGB'); e=q.color_ramp.elements; e[0].position=0; e[0].color=(.02,.01,.008,1); e[1].position=1; e[1].color=(*top,1)
    for p,j in bands: n=e.new(p); n.color=(j*top[0],j*top[1],j*top[2],1)
    t.links.new(g.outputs['Generated'],v.inputs[0]); t.links.new(v.outputs[2],a.inputs[0]); t.links.new(a.outputs[0],q.inputs[0]); t.links.new(q.outputs[0],b.inputs[0]); b.inputs[1].default_value=k; return b
def cam(w,at=(0,0,0),off=(0,-300,0)):
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.clip_end=1000; c.sensor_fit='HORIZONTAL'; c.ortho_scale=w; o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o; o.location=V(at)+V(off); o.rotation_euler=V(off).to_track_quat('Z','Y').to_euler(); return o
def render(f): bpy.context.scene.render.filepath=f; bpy.ops.render.render(write_still=True)
