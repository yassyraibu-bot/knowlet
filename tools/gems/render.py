"""宝石ブロックの画像を作る（Blender の bpy、Cycles）。形も照明もすべてこのファイルで組み立て、外部の素材は使わない。
使い方: python render.py 出力先 幅px サンプル数 高さの比 [段階,.. カット,..]"""
import bpy,sys,math,os
from mathutils import Vector
out,W,SPP,Z=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4])
DEN=float(os.environ.get('DEN','3'))
LV=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [1,2,3,4,5]
CT=[int(x) for x in sys.argv[6].split(',')] if len(sys.argv)>6 else [1,2,3]
os.makedirs(out,exist_ok=True)
# 屈折率と、1単位進むあいだに残る光の色（RGB）
GEM={1:((.86,.97,1.0),.35,1.77,.035),2:((.10,.86,1.0),.95,1.77,.012),3:((.52,.12,1.0),1.0,1.77,.012),4:((1.0,.02,.20),1.15,1.77,.010),5:((1.0,.80,.03),1.05,1.77,.022)}
S=math.sqrt(2)/2; H=Z/math.cos(math.radians(30))
def mesh(cut):
    """上面のテーブル、斜めのクラウン、側面、内側へ彫り込んだ底面でできた四角い石"""
    v=[];f=[]
    def V(x,y,z): v.append((x,y,z)); return len(v)-1
    def ring(r,z,n):  # 一辺を n 等分した四角い輪
        p=[(-r+2*r*i/n,-r) for i in range(n)]+[(r,-r+2*r*i/n) for i in range(n)]+[(r-2*r*i/n,r) for i in range(n)]+[(-r,r-2*r*i/n) for i in range(n)]
        return [V(x,y,z) for x,y in p]
    def band(a,b,flip=0):
        n=len(a)
        for i in range(n):
            j=(i+1)%n
            if cut==1: f.append((a[i],a[j],b[j],b[i]))
            elif (i+flip)%2: f.extend([(a[i],a[j],b[j]),(a[i],b[j],b[i])])
            else: f.extend([(a[i],a[j],b[i]),(a[j],b[j],b[i])])
    n={1:2,2:4,3:6}[cut]; e=S*.985
    r0=ring(e-.008,0,n); r1=ring(e,.016,n); r2=ring(e,H*.60,n)
    band(r0,r1); band(r1,r2)
    if cut==1: r3=ring(e*.90,H*.86,n); r4=ring(e*.72,H,n); band(r2,r3); band(r3,r4); f.append(tuple(r4))
    elif cut==2: r3=ring(e*.86,H*.88,n); r4=ring(e*.66,H,n); band(r2,r3); band(r3,r4,1); f.append(tuple(r4))
    else:
        r3=ring(e*.89,H*.84,n); r4=ring(e*.60,H,n//2); band(r2,r3)
        m=len(r3)
        for i in range(0,m,2):
            a,b,c=r3[i],r3[i+1],r3[(i+2)%m]; p,q=r4[i//2],r4[(i//2+1)%len(r4)]
            f.extend([(a,b,p),(b,q,p),(b,c,q)])
        f.append(tuple(r4))
    # 底: 小さな四角すいを内側へ彫り、入った光を上へ返す
    k=n; d=H*{1:.52,2:.42,3:.34}[cut]; q=e-.008
    if k:
        g=[[None]*(k+1) for _ in range(k+1)]
        for i in range(k+1):
            for j in range(k+1): g[i][j]=V(-q+2*q*i/k,-q+2*q*j/k,0)
        for i in range(k):
            for j in range(k):
                c=V(-q+2*q*(i+.5)/k,-q+2*q*(j+.5)/k,d)
                a=[g[i][j],g[i+1][j],g[i+1][j+1],g[i][j+1]]
                for t in range(4): f.append((a[(t+1)%4],a[t],c))
    me=bpy.data.meshes.new('g'); me.materials.append(None); me.materials.append(FO); me.from_pydata(v,[],f)
    import bmesh
    b=bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5)
    assert all(len(x.link_faces)==2 for x in b.edges),'すき間のある形になっている'
    bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free()
    for p in me.polygons:
        p.use_smooth=False
        if p.center.z<H*.45 and p.normal.z<-.2: p.material_index=1  # 底の面は鏡（宝飾の裏箔と同じ。光が下へ抜けて灰色になるのを防ぐ）
    return me
def mat(l):
    c,dn,ior,disp=GEM[l]; m=bpy.data.materials.new('m'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new; L=t.links.new
    o=N('ShaderNodeOutputMaterial'); prev=None
    for k,(col,di) in enumerate([((1,0,0,1),-disp),((0,1,0,1),0),((0,0,1,1),disp)]):  # 色ごとに屈折率を変えて虹色のきらめきを出す
        g=N('ShaderNodeBsdfGlass'); g.inputs['Color'].default_value=col; g.inputs['IOR'].default_value=ior+di; g.inputs['Roughness'].default_value=0
        if prev is None: prev=g.outputs[0]
        else:
            a=N('ShaderNodeAddShader'); L(prev,a.inputs[0]); L(g.outputs[0],a.inputs[1]); prev=a.outputs[0]
    L(prev,o.inputs['Surface'])
    v=N('ShaderNodeVolumeAbsorption'); v.inputs['Color'].default_value=(*c,1); v.inputs['Density'].default_value=dn*DEN; L(v.outputs[0],o.inputs['Volume'])
    return m
def foil():
    m=bpy.data.materials.new('f'); m.use_nodes=True; t=m.node_tree; t.nodes.clear()
    g=t.nodes.new('ShaderNodeBsdfAnisotropic'); g.inputs['Color'].default_value=(.97,.97,.97,1); g.inputs['Roughness'].default_value=.02
    t.links.new(g.outputs[0],t.nodes.new('ShaderNodeOutputMaterial').inputs['Surface']); return m
def world():
    """暗い部屋に四角い照明を並べた撮影スタジオ。明暗の差が宝石のきらめきになる"""
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree
    import numpy as np
    X,Y=1024,512; a=np.zeros((Y,X,4),np.float32); a[...,3]=1
    el=(np.arange(Y)+.5)/Y*180-90; az=(np.arange(X)+.5)/X*360-180
    base=.30+1.2*np.clip((el+25)/115,0,1)**1.3; a[...,:3]=base[:,None,None]*np.array([.95,.98,1.05])
    def soft(az0,el0,dw,dh,p,col=(1,1,1)):
        da=(az-az0+180)%360-180; m=np.clip((dw/2-abs(da))/2+.5,0,1)[None,:]*np.clip((dh/2-abs(el-el0))/2+.5,0,1)[:,None]
        a[...,:3]=a[...,:3]*(1-m[...,None])+m[...,None]*np.array(col)*p
    for i in range(12): soft(-180+i*30+9,48,13,26,4.2 if i%2 else 1.6)
    for i in range(8): soft(-180+i*45+20,16,12,18,3.0 if i%2 else .7)
    for i in range(6): soft(-180+i*60,76,26,10,7)
    for i in range(6): soft(-180+i*60+25,-25,18,20,1.6)
    im=bpy.data.images.new('env',X,Y,float_buffer=True); im.pixels.foreach_set(a.ravel()); im.update()
    e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=im; b=[n for n in t.nodes if n.type=='BACKGROUND'][0]; t.links.new(e.outputs[0],b.inputs[0]); b.inputs[1].default_value=1.0
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; world()
cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
el=math.radians(30); d=Vector((math.cos(el)*math.cos(math.radians(-45)),math.cos(el)*math.sin(math.radians(-45)),math.sin(el)))
PAD=1.02; HT=(1+Z)*PAD  # 画像は横 2、縦 1+Z（ブロックの外形ぴったり）
co.location=Vector((0,0,H/2))+d*10; co.rotation_euler=d.to_track_quat('Z','Y').to_euler(); cam.ortho_scale=2*PAD
r=sc.render; r.engine='CYCLES'; r.resolution_x=W; r.resolution_y=round(W*(1+Z)/2); r.film_transparent=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'
cy=sc.cycles; cy.samples=SPP; cy.use_denoising=True; cy.max_bounces=24; cy.transmission_bounces=24; cy.glossy_bounces=24; cy.caustics_refractive=cy.caustics_reflective=True; cy.sample_clamp_indirect=12; cy.film_transparent_glass=False
sc.view_settings.view_transform='Standard'; sc.view_settings.exposure=.12
FO=foil()
for c in CT:
    o=bpy.data.objects.new('g',mesh(c)); sc.collection.objects.link(o)
    for l in LV:
        o.data.materials[0]=mat(l); r.filepath=f'{out}/{l}_{c}.png'; bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(o)
