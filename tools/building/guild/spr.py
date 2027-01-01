"""冒険者ギルドの人と番人のドット絵。bpyで形を作り、小さく描いて色数を絞り、縁を付ける。外の素材は使わない"""
import bpy,sys,os,math,random
import numpy as np
from mathutils import Vector,Matrix,noise
from math import sin,cos,pi,radians as rd
from PIL import Image
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','out')
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=24; s.cycles.use_denoising=False; s.render.film_transparent=True
    s.view_settings.view_transform='Standard'; s.cycles.max_bounces=3; s.render.threads_mode='AUTO'
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True
    bg=next((n for n in w.node_tree.nodes if n.type=='BACKGROUND'),None) or w.node_tree.nodes.new('ShaderNodeBackground')
    bg.inputs[0].default_value=(.35,.45,.62,1); bg.inputs[1].default_value=.75
    out=next((n for n in w.node_tree.nodes if n.type=='OUTPUT_WORLD'),None) or w.node_tree.nodes.new('ShaderNodeOutputWorld')
    w.node_tree.links.new(bg.outputs[0],out.inputs[0])
    MT.clear()
def lin(h): return tuple((lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
MT={}
def mat(c,em=0,rough=.8,metal=0,moss=None):
    k=(c,em,rough,metal,moss)
    if k in MT: return MT[k]
    m=bpy.data.materials.new('m'); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=lin(c); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if em: b.inputs['Emission Color'].default_value=lin(c); b.inputs['Emission Strength'].default_value=em
    N,L=nt.nodes.new,nt.links.new
    if moss:
        g=N('ShaderNodeNewGeometry'); s=N('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'],s.inputs[0]); no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.6; L(g.outputs['Position'],no.inputs['Vector'])
        a=N('ShaderNodeMath'); a.operation='ADD'; L(s.outputs[2],a.inputs[0]); L(no.outputs[0],a.inputs[1]); r=N('ShaderNodeMapRange'); r.inputs[1].default_value=1.02; r.inputs[2].default_value=1.14; L(a.outputs[0],r.inputs[0])
        x=N('ShaderNodeMix'); x.data_type='RGBA'; L(r.outputs[0],x.inputs[0]); x.inputs[6].default_value=lin(c); x.inputs[7].default_value=lin(moss); L(x.outputs[2],b.inputs['Base Color'])
    MT[k]=m; return m
def add(v,f,m,smooth=True):
    me=bpy.data.meshes.new('o'); me.from_pydata([tuple(p) for p in v],[],f); me.update(); o=bpy.data.objects.new('o',me); bpy.context.collection.objects.link(o); me.materials.append(m)
    if smooth:
        for p in me.polygons: p.use_smooth=True
    return o
def ell(m,c,r,M=None,n=18):
    r=(r,r,r) if not hasattr(r,'__len__') else r; v=[];f=[];h=n//2
    for i in range(h+1):
        for j in range(n): a=pi*i/h;b=2*pi*j/n; p=Vector((r[0]*sin(a)*cos(b),r[1]*sin(a)*sin(b),r[2]*cos(a))); v.append(Vector(c)+((M@p) if M else p))
    for i in range(h):
        for j in range(n): f.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n))
    return add(v,f,m)
def tube(m,P,R,n=12,flat=1):
    P=[Vector(p) for p in P]; R=R if hasattr(R,'__len__') else [R]*len(P); v=[];k=len(P)
    for i,p in enumerate(P):
        d=(P[min(i+1,k-1)]-P[max(i-1,0)]).normalized(); a=d.cross(Vector((0,1,0))); a=(a if a.length>.05 else Vector((1,0,0))).normalized(); b=d.cross(a)
        v+=[p+a*R[i]*cos(2*pi*j/n)+b*R[i]*flat*sin(2*pi*j/n) for j in range(n)]
    f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]+[tuple(range(n))[::-1],tuple(range((k-1)*n,k*n))]
    return add(v,f,m)
def box(m,c,s,M=None):
    v=[Vector((x*s[0]/2,y*s[1]/2,z*s[2]/2)) for x in(-1,1) for y in(-1,1) for z in(-1,1)]; v=[Vector(c)+((M@p) if M else p) for p in v]
    return add(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,False)
def rock(m,c,s,seed=0,rot=(0,0,0),k=.16,sub=3):
    """面の立った石"""
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; me=o.data
    import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=sub,use_grid_fill=True)
    M=Matrix.Rotation(rot[2],3,'Z')@Matrix.Rotation(rot[1],3,'Y')@Matrix.Rotation(rot[0],3,'X')
    for v in bm.verts:
        p=v.co.copy(); q=p.normalized()*.62; p=p.lerp(q,.38); n=noise.noise_vector(p*2.1+Vector((seed*7.3,seed*3.1,0))); p+=n*k; p=Vector((p.x*s[0],p.y*s[1],p.z*s[2])); v.co=Vector(c)+M@p
    bm.to_mesh(me); bm.free(); me.materials.append(m); return o
def lights(key=3.4,rim=3,kc=(1,.86,.66),rc=(.5,.7,1),side=-1):
    def sun(d,e,c):
        l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=c; l.angle=.05; o=bpy.data.objects.new('s',l); bpy.context.collection.objects.link(o); o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
    sun((-side*.7,.75,-.9),key,kc); sun((side*.9,-.9,-.5),rim,rc)
def shoot(name,w,h,ppu,cz,cols=28,tilt=12,cx=0,outl=(24,20,30),ss=6):
    """w×h ドット。ppu は1単位あたりのドット数"""
    s=bpy.context.scene; c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=max(w,h)/ppu; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o)
    t=rd(tilt); o.location=(cx,-20*cos(t),cz+20*sin(t)); o.rotation_euler=(pi/2-t,0,0); s.camera=o
    s.render.resolution_x=w*ss; s.render.resolution_y=h*ss; s.cycles.pixel_filter_type='BOX'; s.cycles.filter_width=1
    p=f'/tmp/{name}.png'; s.render.filepath=p; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; bpy.ops.render.render(write_still=True)
    a=np.asarray(Image.open(p).convert('RGBA')).astype(float).reshape(h,ss,w,ss,4).transpose(0,2,1,3,4).reshape(h,w,ss*ss,4)
    al=a[...,3].mean(-1)/255; wt=a[...,3:]/255
    mean=(a[...,:3]*wt).sum(2)/np.maximum(wt.sum(2),1e-6)
    # 一番平均に近い実際の色を拾うと、境目がにじまない
    d=((a[...,:3]-mean[:,:,None])**2).sum(-1)+(1-wt[...,0])*1e9; i=d.argmin(-1); rgb=np.take_along_axis(a[...,:3],i[...,None,None],2)[:,:,0]
    rgb=rgb*.6+mean*.4; on=al>.5
    return rgb,on
def finish(L,names,cols=32,outl=(26,20,30),post=None):
    """同じ人の絵をまとめて同じ色に絞る"""
    px=np.concatenate([r[o] for r,o in L]); px=np.clip((px-128)*1.08+132,0,255).astype('uint8')
    q=Image.fromarray(px[None]).quantize(cols,method=Image.Quantize.MEDIANCUT,kmeans=4); pal=np.array(q.getpalette()[:cols*3]).reshape(-1,3)
    for (r,o),n in zip(L,names):
        r=np.clip((r-128)*1.08+132,0,255); idx=((r[:,:,None]-pal[None,None])**2).sum(-1).argmin(-1); im=np.zeros(r.shape[:2]+(4,),'uint8'); im[...,:3]=pal[idx]; im[...,3]=o*255
        e=np.pad(o,1); nb=(e[:-2,1:-1]|e[2:,1:-1]|e[1:-1,:-2]|e[1:-1,2:])&~o; im[nb]=(*outl,255)
        g=Image.fromarray(im)
        if post: post(n,g)
        g.save(f'{OUT}/{n}.png')
