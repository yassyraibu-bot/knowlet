"""図書館の中（読書室）。python interior.py -- 素材 出力 day サンプル x"""
src=open('city.py',encoding='utf8').read().split('for nm in NAMES:')[0]; globals().__setitem__("__file__","/tmp/r/town/city.py"); exec(compile(src,'city.py','exec'))
bpy.ops.wm.read_factory_settings(use_empty=True); LV=0; R=random.Random(11)
W,D,Hh=4.6,9.,6.4   # 半幅、奥行き、高さ
CS=('bk0','bk1','bk2','bk3','bk4','bk5','wood','woodg')
def books(P,W_,z,h,n1=-.06):
    u=.03
    while u<W_-.06:
        if R.random()<.05: u+=R.uniform(.06,.2); continue
        w=R.uniform(.035,.085); hh=h*R.uniform(.68,.93); d=R.uniform(.0,.05); m=R.choice(CS)
        if u+w>W_-.02: break
        hexa(m,P,u,u+w-.004,z,z+hh,-.34,n1-d)
        for e in(.12,.8): hexa('goldm',P,u,u+w-.004,z+hh*e,z+hh*e+.012,n1-d,n1-d+.002)
        u+=w
def case(P,W_,z0,z1,n,bays):
    bw=W_/bays; hexa('wd',P,0,W_,z0,z1,-.42,-.36)
    for b in range(bays+1): u=min(W_-.07,max(0,b*bw-.035)); hexa('wd',P,u,u+.07,z0,z1,-.4,.03)
    hexa('wd',P,-.03,W_+.03,z1,z1+.14,-.42,.09); hexa('wd',P,-.02,W_+.02,z0,z0+.12,-.4,.06); s=(z1-z0-.12)/n
    for i in range(n):
        z=z0+.12+i*s; hexa('wd',P,0,W_,z-.02,z+.02,-.4,.0)
        for b in range(bays): bb=lambda u,q,k,b=b:P(b*bw+.04+u,q,k); books(bb,bw-.08,z+.02,s-.06)
L_=lambda u,z,n:(-W+n,u,z); Rr=lambda u,z,n:(W-n,D-u,z)
def B_(x0): return lambda u,z,n:(x0+u,D-n,z)
ST=2.9
for P in(L_,Rr):
    case(P,D,0,ST,6,6)
    U=lambda u,z,n,P=P:P(u,z,n-.0); case(U,D,ST+.3,Hh-.2,6,6)
    hexa('wd',P,0,D,ST+.14,ST+.3,-.4,.95); hexa('goldm',P,0,D,ST+1.18,ST+1.23,.86,.91)
    for k in range(int(D/.16)): hexa('goldm',P,k*.16,k*.16+.022,ST+.3,ST+1.18,.875,.897)
for x0 in(-W,1.55):
    case(B_(x0),W-1.55,0,ST,6,2); case(B_(x0),W-1.55,ST+.3,Hh-.2,6,2); hexa('wd',B_(x0),0,W-1.55,ST+.14,ST+.3,-.4,.6)
# 奥の大きな窓
box('wd',-1.6,1.6,D-.05,D+.3,0,.9); face('night',[(-1.45,D+.1,.9),(1.45,D+.1,.9),(1.45,D+.1,Hh),(-1.45,D+.1,Hh)])
face('moon',[(.55+.26*cos(i*pi/20),D+.08,4.75+.26*sin(i*pi/20)) for i in range(40)])
for x in(-1.55,-.5,.44,1.45): box('wd',x,x+.1,D-.08,D+.05,.9,Hh-.2)
for z in(.9,1.9,2.9,3.9,4.9,5.9): box('wd',-1.5,1.5,D-.06,D+.03,z,z+.06)
box('planks',-W,W,-3,D,-.05,0); box('rug',-1.7,1.7,-2,D-1,0,.015); box('rugb',-1.55,1.55,-2,D-1.15,.012,.02); box('wd',-W-.5,W+.5,-3,D+.4,Hh,Hh+.2)
for y in range(0,9,2): box('wd',-W,W,y,y+.22,Hh-.3,Hh)
# はしご
for s in(0,.5): bar('wd',(W-1.55,4.6+s,0),(W-.5,4.6+s,ST+.1),.035)
for i in range(8): t=(i+.7)/8.2; bar('wd',(W-1.55+1.05*t,4.6,ST*t),(W-1.55+1.05*t,5.1,ST*t),.025)
# 机と灯り
def lampg(x,y,z):
    lathe('goldm',x,y,[(.14,z),(.14,z+.03),(.03,z+.05),(.02,z+.42)],16); bar('goldm',(x-.02,y,z+.42),(x+.02,y,z+.42),.03)
    n=10
    for i in range(n): a,b=pi*i/n,pi*(i+1)/n; face('shade',[(x-.3,y-.12*cos(a),z+.4+.13*sin(a)),(x+.3,y-.12*cos(a),z+.4+.13*sin(a)),(x+.3,y-.12*cos(b),z+.4+.13*sin(b)),(x-.3,y-.12*cos(b),z+.4+.13*sin(b))],True)
    LG.append((x,y,z+.38,26,(1,.68,.34),.06))
LG=[]
for y in(1.2,4.2):
    box('wd',-1.25,1.25,y,y+1.1,.74,.8); box('wd',-1.15,1.15,y+.1,y+1,.62,.74)
    for x in(-1.1,1.02):
        for q in(y+.1,y+.92): box('wd',x,x+.09,q,q+.09,0,.66)
lampg(-.72,1.75,.8); lampg(.7,4.8,.8)
for s in(-1,1): # 開いた本
    n=8; pr=[(.33*i/n,.815+.05*sin(pi*(i/n)**.6)) for i in range(n+1)]
    for (a,za),(b,zb) in zip(pr,pr[1:]): face('page',[(.12+s*a,1.4,za),(.12+s*b,1.4,zb),(.12+s*b,1.86,zb),(.12+s*a,1.86,za)],True); face('page',[(.12+s*a,1.4,.8),(.12+s*b,1.4,.8),(.12+s*b,1.4,zb),(.12+s*a,1.4,za)])
    for k in range(9):
        for (a,za),(b,zb) in list(zip(pr,pr[1:]))[1:7]: v=1.45+k*.043; face('ink',[(.12+s*a,v,za+.002),(.12+s*b,v,zb+.002),(.12+s*b,v+.011,zb+.002),(.12+s*a,v+.011,za+.002)])
    box('bk0',.12+s*.17-.18,.12+s*.17+.18,1.38,1.88,.8,.806)
z=.8
for i,(w,m) in enumerate(((.34,'bk1'),(.3,'bk2'),(.32,'bk0'),(.26,'bk3'))): box(m,.72,.72+w,1.42,1.42+w*.72,z,z+.06); box('page',.725,.725+w,1.415,1.415+w*.72,z+.008,z+.052); z+=.06
for s in(-1,1):
    for y in(2.2,5,7.6): lathe('bulb',s*(W-.62),y,[(.0,ST-.18),(.055,ST-.165),(.085,ST-.1),(.07,ST-.03),(.03,ST+.02),(0,ST+.03)],20); LG.append((s*(W-.75),y,ST-.25,13,(1,.6,.28),.07))
    for y in(1,4,7): LG.append((s*(W-1.3),y,Hh-.6,20,(1,.62,.3),.1))
sc=bpy.context.scene
EX={'wd':('3a2114',.38,.0),'rug':('8a6a3a',.9,0),'rugb':('4a1216',.95,0),'shade':('0d5a3a',.18,0),'ink':('55504a',.8,0),'bk0':('6e1a1c',.5,0),'bk1':('1c3454',.5,0),'bk2':('1f4634',.5,0),'bk3':('8a5a22',.5,0),'bk4':('3a2748',.5,0),'bk5':('b7a684',.6,0),'moon':('fff4d8',1,0),'night':('0a1428',1,0)}
for mn,(v,fs) in G.items():
    me=bpy.data.meshes.new(mn); me.from_pydata(v,[],[f for f,_ in fs]); me.polygons.foreach_set('use_smooth',[s for _,s in fs]); uv=me.uv_layers.new(name='UVMap').data
    for p in me.polygons:
        n=p.normal; t=Vector((1,0,0)) if abs(n.z)>.97 else Vector((0,0,1)).cross(n).normalized(); b=Vector((0,1,0)) if abs(n.z)>.97 else n.cross(t)
        for li in p.loop_indices: c=me.vertices[me.loops[li].vertex_index].co; uv[li].uv=(c.dot(t),c.dot(b))
    if mn in EX:
        m=bpy.data.materials.new(mn); m.use_nodes=True; q=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs; c,r_,me_=EX[mn]; q['Base Color'].default_value=lin(c); q['Roughness'].default_value=r_
        if mn=='night': q['Emission Color'].default_value=lin('20406f'); q['Emission Strength'].default_value=.55
        if mn=='moon': q['Emission Color'].default_value=lin('fff0cc'); q['Emission Strength'].default_value=2.2
        if mn=='shade': q['Emission Color'].default_value=lin('1f9a63'); q['Emission Strength'].default_value=.13
        if mn=='wd':
            nt=m.node_tree; no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=3; no.inputs['Detail'].default_value=8; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(6,6,.6); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],no.inputs[0]); cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=lin('24130b'); cr.color_ramp.elements[1].color=lin('5e3820'); cr.color_ramp.elements[0].position=.3; cr.color_ramp.elements[1].position=.75; nt.links.new(no.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],q['Base Color'])
    else:
        m=mk(mn,False)
        if mn=='bulb': q=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs; q['Emission Color'].default_value=lin('ffb45a'); q['Emission Strength'].default_value=1.5
    me.materials.append(m); sc.collection.objects.link(bpy.data.objects.new(mn,me))
for x,y,z,p,c,s in LG: l=bpy.data.lights.new('l','POINT'); l.energy=p; l.color=c; l.shadow_soft_size=s; q=bpy.data.objects.new('l',l); q.location=(x,y,z); sc.collection.objects.link(q)
l=bpy.data.lights.new('m','AREA'); l.energy=170; l.color=(.45,.65,1); l.shape='RECTANGLE'; l.size=2.8; l.size_y=5; q=bpy.data.objects.new('m',l); q.location=(0,D-.15,3.4); q.rotation_euler=Vector((0,1,.35)).to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(q)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; next(n for n in w.node_tree.nodes if n.type=='BACKGROUND').inputs[1].default_value=0
cam=bpy.data.cameras.new('c'); cam.lens=24; cam.sensor_width=36; o=bpy.data.objects.new('c',cam); o.location=(.12,-1.55,1.95); o.rotation_euler=(Vector((.12,-1.55,1.95))-Vector((.05,6,1.95))).to_track_quat('Z','Y').to_euler(); cam.dof.use_dof=True; cam.dof.focus_distance=3.4; cam.dof.aperture_fstop=4; sc.collection.objects.link(o); sc.camera=o
r=sc.render; r.resolution_x=1280; r.resolution_y=1100; r.engine='CYCLES'; c=sc.cycles; c.samples=SPP; c.use_denoising=True; c.device='CPU'; c.max_bounces=6; c.sample_clamp_indirect=4
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=1.1
r.image_settings.file_format='PNG'; r.filepath=f'{OUT}/lib.png'; bpy.ops.render.render(write_still=True)
