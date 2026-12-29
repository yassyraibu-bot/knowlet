"""時計塔の中。python clock.py -- 素材 出力 room|gear1|gear2|gear3|bell サンプル 高さ"""
import bpy,sys,math,random
from math import pi,sin,cos
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]; TEX,OUT,WHAT,SPP,RES=A[0],A[1],A[2],int(A[3]),int(A[4]); R=random.Random(5)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
lin=lambda h:tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(0,2,4))+(1,)
M={}
def mat(n,c=None,r=.5,m=0,e=None,es=0,tex=None,sc_=1,bump=0,dark=None):
    if n in M: return M[n]
    t=bpy.data.materials.new(n); t.use_nodes=True; nt=t.node_tree; b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); q=b.inputs; L=nt.links.new
    if c: q['Base Color'].default_value=lin(c)
    q['Roughness'].default_value=r; q['Metallic'].default_value=m
    if e: q['Emission Color'].default_value=lin(e); q['Emission Strength'].default_value=es
    tc=nt.nodes.new('ShaderNodeTexCoord')
    if tex:
        mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(sc_,)*3; L(tc.outputs['UV'],mp.inputs[0])
        def im(s,data):
            i=nt.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f'{TEX}/{tex}_{s}_1k.jpg'); i.image.colorspace_settings.name='Non-Color' if data else 'sRGB'; L(mp.outputs[0],i.inputs[0]); return i.outputs[0]
        d=im('diff',False)
        if dark: mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L(d,mx.inputs[6]); mx.inputs[7].default_value=lin(dark); d=mx.outputs[2]
        L(d,q['Base Color']); L(im('rough',True),q['Roughness']); nm=nt.nodes.new('ShaderNodeNormalMap'); nm.inputs[0].default_value=1.2; L(im('nor_gl',True),nm.inputs[1]); L(nm.outputs[0],q['Normal'])
    elif bump:
        no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=bump; no.inputs['Detail'].default_value=9; L(tc.outputs['Object'],no.inputs[0]); cr=nt.nodes.new('ShaderNodeMapRange'); cr.inputs[3].default_value=max(.05,r-.2); cr.inputs[4].default_value=min(1,r+.3); L(no.outputs[0],cr.inputs[0]); L(cr.outputs[0],q['Roughness'])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; L(no.outputs[0],bp.inputs['Height']); L(bp.outputs[0],q['Normal'])
        mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=lin(c); mx.inputs[7].default_value=tuple(v*.45 for v in lin(c)[:3])+(1,); L(no.outputs[0],mx.inputs[0]); L(mx.outputs[2],q['Base Color'])
    M[n]=t; return t
def obj(n,v,f,m,smooth=False,bev=0):
    me=bpy.data.meshes.new(n); me.from_pydata(v,[],f); me.materials.append(m); uv=me.uv_layers.new().data
    for p in me.polygons:
        p.use_smooth=smooth; a=p.normal; t=Vector((1,0,0)) if abs(a.z)>.9 else Vector((0,0,1)).cross(a).normalized(); b=Vector((0,1,0)) if abs(a.z)>.9 else a.cross(t)
        for l in p.loop_indices: c=me.vertices[me.loops[l].vertex_index].co; uv[l].uv=(c.dot(t),c.dot(b))
    o=bpy.data.objects.new(n,me); sc.collection.objects.link(o)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; b.limit_method='ANGLE'; b.angle_limit=.6; [setattr(p,'use_smooth',True) for p in me.polygons]; me.set_sharp_from_angle(angle=.7)
    return o
def box(m,x0,x1,y0,y1,z0,z1,bev=.02): return obj('b',[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,bev=bev)
def prism(m,pts,holes,y0,y1,bev=.02):
    """正面(xz)の輪郭を奥行き方向に押し出す"""
    cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=(y1-y0)/2-bev; cu.bevel_depth=bev; cu.bevel_resolution=2
    for P in [pts]+holes: s=cu.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=True; [setattr(s.points[i],'co',(p[0],p[1],0,1)) for i,p in enumerate(P)]
    cu.materials.append(m); o=bpy.data.objects.new('p',cu); o.rotation_euler=(pi/2,0,0); o.location=(0,(y0+y1)/2,0); sc.collection.objects.link(o)
    if m.name not in('brick','stone'): return o
    bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.transform(o.matrix_world); bpy.data.objects.remove(o); o=bpy.data.objects.new('p',me); sc.collection.objects.link(o)
    uv=(me.uv_layers.active or me.uv_layers.new()).data; k=R.random()*9 if m.name=='stone' else 0
    for p in me.polygons:
        p.use_smooth=False; a=p.normal
        for l in p.loop_indices: c=me.vertices[me.loops[l].vertex_index].co; uv[l].uv=(c.x+k,c.z) if abs(a.y)>.5 else (c.x+k,c.y+k) if abs(a.z)>abs(a.x) else (c.y+k,c.z)
    return o
circ=lambda r,n=96,x=0,z=0:[(x+r*cos(2*pi*i/n),z+r*sin(2*pi*i/n)) for i in range(n)]
def cyl(m,r,y0,y1,x=0,z=0,bev=.015): return prism(m,circ(r,64,x,z),[],y0,y1,bev)
def rod(m,p,q,r=.03,n=12):
    p,q=Vector(p),Vector(q); d=(q-p).normalized(); a=d.orthogonal().normalized(); b=d.cross(a); v=[tuple(c+(a*cos(2*pi*i/n)+b*sin(2*pi*i/n))*r) for c in(p,q) for i in range(n)]
    return obj('r',v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],m,True)
def lathe(m,pr,n=96):
    v=[(r*cos(2*pi*i/n),r*sin(2*pi*i/n),z) for r,z in pr for i in range(n)]; o=obj('l',v,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(pr)-1) for i in range(n)],m,True); return o
def area(p,to,sx,sy,e,c):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=e; l.color=c; o=bpy.data.objects.new('a',l); o.location=p; o.rotation_euler=(Vector(p)-Vector(to)).to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(o); return o
def point(p,e,c,s=.08): l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=c; l.shadow_soft_size=s; o=bpy.data.objects.new('p',l); o.location=p; sc.collection.objects.link(o)
iron=mat('iron','2b2622',.45,.9,bump=9); brass=mat('brass','b98a3e',.32,1,bump=7); bronze=mat('bronze','7a5230',.38,1,bump=6); steel=mat('steel','6d6a66',.3,1,bump=12)
def gear(m,r,teeth,sp,th=.16,rim=.17,hub=.2):
    n=teeth; P=[]; w=2*pi/n; h=2*pi*r/n*.62
    for i in range(n):
        a=i*w
        for da,rr in((-.27,r),(-.15,r+h),(.15,r+h),(.27,r)): P.append((rr*cos(a+da*w),rr*sin(a+da*w)))
    ri=r*(1-rim); hu=r*hub; H=[]; sw=.055*r+.02
    for k in range(sp):
        a0,a1=2*pi*k/sp,2*pi*(k+1)/sp; g=lambda rr,s,sw=sw:math.asin(min(.9,sw*(1.25 if s else 1)/rr))
        out=[(ri*cos(a),ri*sin(a)) for a in [a0+g(ri,0)+(a1-a0-2*g(ri,0))*t/14 for t in range(15)]]; inn=[(hu*1.25*cos(a),hu*1.25*sin(a)) for a in [a1-g(hu*1.25,1)-(a1-a0-2*g(hu*1.25,1))*t/6 for t in range(7)]]; H.append((out+inn)[::-1])
    prism(m,P,H,-th/2,th/2,.012); cyl(m,hu,-th*.85,th*.5); cyl(steel,hu*.45,-th*1.15,th); 
    for i in range(sp): a=2*pi*(i+.5)/sp; cyl(steel,.022*r+.008,-th*.98,0,hu*.76*cos(a),hu*.76*sin(a),.004)
    tr=r*(1-rim*.45); prism(m,circ(tr+.012*r),[circ(tr-.012*r)[::-1]],-th/2-.012,0,.004)
r=sc.render; r.engine='CYCLES'; c=sc.cycles; c.samples=SPP; c.use_denoising=True; c.device='CPU'; c.max_bounces=6; c.sample_clamp_indirect=3
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND').inputs
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
r.resolution_x=r.resolution_y=RES; r.image_settings.file_format='PNG'; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.6
if WHAT.startswith('gear') or WHAT=='bell':
    r.film_transparent=True; r.image_settings.color_mode='RGBA'; bg[0].default_value=(.9,.62,.38,1); bg[1].default_value=.22; cam.type='ORTHO'; co.location=(0,-9,0); co.rotation_euler=(pi/2,0,0)
if WHAT.startswith('gear'):
    k=int(WHAT[4]); a=(('brass',30,6),('bronze',18,5),('steel',44,8))[k-1]; gear({'brass':brass,'bronze':bronze,'steel':iron}[a[0]],1,a[1],a[2],.18); cam.ortho_scale=2.42
    area((0,-3.5,4),(0,0,0),5,2,210,(1,.75,.48)); area((-3.5,-3,-1),(0,0,0),2,4,40,(1,.6,.35)); area((0,-8,0),(0,0,0),6,6,60,(1,.85,.7))
elif WHAT=='bell':
    pr=[(0,1.02),(.2,1.02),(.36,.97),(.46,.86),(.5,.7),(.52,.45),(.55,.2),(.6,-.05),(.68,-.3),(.8,-.52),(.93,-.68),(.97,-.74),(.95,-.8),(.88,-.8),(.8,-.7),(.6,-.4),(.45,.5),(.3,.8),(0,.88)]
    o=lathe(bronze,pr); s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=2
    for z,q in((.62,.512),(.56,.518),(-.36,.715),(-.43,.755),(-.62,.89)): lathe(brass,[(q-.01,z-.018),(q+.022,z-.01),(q+.022,z+.01),(q-.01,z+.018)])
    lathe(iron,[(0,-.62),(.1,-.66),(.15,-.76),(.13,-.88),(.05,-.95),(0,-.96)])
    for x in(-.16,.16): rod(iron,(x,0,.95),(x*.8,0,1.3),.045)
    rod(iron,(-.2,0,1.28),(.2,0,1.28),.05); box(mat('oak',tex='weathered_brown_planks',sc_=.8,dark='8a5a38'),-.95,.95,-.16,.16,1.3,1.6,.03)
    for x in(-.5,.5): box(iron,x-.05,x+.05,-.18,.18,1.28,1.62,.008)
    cam.ortho_scale=2.75; co.location=(0,-9,.32); co.location.z=2.0; co.rotation_euler=(Vector((0,-9,2.0))-Vector((0,0,.32))).to_track_quat('Z','Y').to_euler()
    area((-3,-3,2.5),(0,0,0),1.2,4,260,(1,.74,.45)); area((3.5,-2,.5),(0,0,0),1,4,120,(1,.5,.25)); area((0,-6,-3),(0,0,-.3),3,1,60,(1,.8,.6)); area((1.5,2.5,2),(0,0,0),1,3,160,(.6,.75,1))
else:
    brick=mat('brick',tex='red_brick_03',sc_=.42,dark='b08a76'); oak=mat('oak',tex='weathered_brown_planks',sc_=.5,dark='9a6a45'); stone=mat('stone',tex='concrete_wall_003',sc_=.5,dark='c8b49c')
    RD=2.5  # 文字盤の半径
    W=[(-13,-5),(13,-5),(13,6),(-13,6)]; prism(brick,W,[circ(RD+.32)[::-1]],0,1.0,.01)
    # 丸窓のまわりの石
    for i in range(28):
        a0,a1=2*pi*i/28+.008,2*pi*(i+1)/28-.008; a=lambda q,rr:(rr*cos(q),rr*sin(q)); ks=RD+.86 if i%7==0 else RD+.7
        prism(stone,[a(a0,RD+.28),a((a0+a1)/2,RD+.28),a(a1,RD+.28),a(a1,ks),a((a0+a1)/2,ks),a(a0,ks)],[],-.12,.4,.025)
    # 乳白ガラス。中心ほど明るい
    g=mat('glass','e8c690',.6,0,'ffbd6c',1.0); nt=g.node_tree; b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); tc=nt.nodes.new('ShaderNodeTexCoord'); vl=nt.nodes.new('ShaderNodeVectorMath'); vl.operation='DISTANCE'; vl.inputs[1].default_value=(.5,0,.9); nt.links.new(tc.outputs['Object'],vl.inputs[0]); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=3.6; mr.inputs[3].default_value=1.5; mr.inputs[4].default_value=.36; nt.links.new(vl.outputs['Value'],mr.inputs[0]); nt.links.new(mr.outputs[0],b.inputs['Emission Strength'])
    n=96; obj('gl',[(0,.34,0)]+[(RD*1.05*cos(2*pi*i/n),.34,RD*1.05*sin(2*pi*i/n)) for i in range(n)],[(0,1+i,1+(i+1)%n) for i in range(n)],g)
    ring=lambda a,b,y0,y1,m=iron:prism(m,circ(a),[circ(b)[::-1]],y0,y1,.012)
    ring(RD+.33,RD-.06,.05,.3); ring(RD-.13,RD-.16,.2,.3); ring(RD*.6,RD*.6-.035,.2,.3); ring(.34,.27,.2,.3)
    for i in range(48): a=2*pi*i/48; cyl(brass,.032,0,.1,(RD+.14)*cos(a),(RD+.14)*sin(a),.008)
    for i in range(60):
        a=2*pi*i/60; big=i%5==0; q,u=(RD-.05,RD-.3 if big else RD-.17); t=.045 if big else .016; d=(cos(a),sin(a)); p=(-sin(a),cos(a))
        prism(iron,[(q*d[0]-t*p[0],q*d[1]-t*p[1]),(q*d[0]+t*p[0],q*d[1]+t*p[1]),(u*d[0]+t*p[0],u*d[1]+t*p[1]),(u*d[0]-t*p[0],u*d[1]-t*p[1])],[],.2,.3,.003)
    for i in range(12):
        a=2*pi*i/12+pi/12; d=(cos(a),sin(a)); p=(-sin(a),cos(a)); t=.012; prism(iron,[(.3*d[0]-t*p[0],.3*d[1]-t*p[1]),(.3*d[0]+t*p[0],.3*d[1]+t*p[1]),(RD*.59*d[0]+t*p[0],RD*.59*d[1]+t*p[1]),(RD*.59*d[0]-t*p[0],RD*.59*d[1]-t*p[1])],[],.22,.3,.003)
    f=bpy.data.fonts.load(TEX+'/ShipporiMinchoB1-ExtraBold.ttf')
    for i,s in enumerate('XII I II III IV V VI VII VIII IX X XI'.split()):
        a=pi/2-2*pi*i/12; cu=bpy.data.curves.new('t','FONT'); cu.body=s; cu.font=f; cu.size=.46; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.03; cu.offset=.006; cu.materials.append(iron); o=bpy.data.objects.new('t',cu); q=RD*.755; o.location=(q*cos(a),.24,q*sin(a)); o.rotation_euler=(pi/2,0,0); o.rotation_mode='XYZ'
        o.rotation_euler=(pi/2,-(a-pi/2),0) if 0 else (pi/2,0,0); o.scale=(.78 if len(s)>2 else 1,1,1); sc.collection.objects.link(o)
    # 梁、柱、床
    for z in(3.55,): box(oak,-13,13,-1.5,-1.1,z,z+.42)
    for x in(-3.75,3.4,-8.9,8.5): box(oak,x,x+.38,-1.5,-1.12,-5,6)
    for s in(-1,1): o=box(oak,-.17,.17,-1.45,-1.15,0,2.2); o.rotation_euler=(0,-s*.8,0); o.location=(s*3.55,0,2.15)
    for i in range(29): box(oak,-13+i*.9,-12.12+i*.9,-7,0,-3.62-R.random()*.01,-3.5-R.random()*.02,.012)
    # 重り、鎖、軸
    for x,z,l in((-3.05,-1.2,1.3),(-2.72,-2.0,1.0)):
        rod(iron,(x,-.9,z),(x,-.9,3.6),.018); lathe(bronze,[(0,l*0+.02),(.13,.0),(.14,-.02),(.14,-l),(.12,-l-.03),(0,-l-.03)]).location=(x,-.9,z)
    rod(steel,(-3.4,-.55,3.05),(3.3,-.55,3.05),.045); rod(iron,(2.9,-.7,-3.5),(2.9,-.7,3.2),.05)
    # 手すりと灯り
    for i in range(23): rod(iron,(-12.05+i*1.1,-2.3,-3.5),(-12.05+i*1.1,-2.3,-2.72),.028)
    rod(brass,(-13,-2.3,-2.7),(13,-2.3,-2.7),.045)
    for x in(-3.55,3.6,-8.7,8.7):
        box(iron,x-.11,x+.11,-1.9,-1.68,-1.42,-1.36,.006); box(mat('lamp','ffce8a',.5,0,'ffb055',9),x-.06,x+.06,-1.85,-1.73,-1.36,-1.12,.03); box(iron,x-.12,x+.12,-1.91,-1.67,-1.1,-1.03,.01); [box(iron,x+a-.01,x+a+.01,-1.79+b-.01,-1.79+b+.01,-1.36,-1.1,0) for a in(-.09,.09) for b in(-.09,.09)]; point((x,-2.05,-1.2),26,(1,.6,.28),.1)
    area((0,.0,0),(0,-6,-1.5),4.2,4.2,300,(1,.74,.42)); area((-3,-7,5),(-1,0,0),8,3,900,(.45,.58,.9)); area((2,-6,-2.6),(0,0,1.5),14,2,620,(1,.62,.36))
    bg[0].default_value=(.3,.35,.5,1); bg[1].default_value=.08; cam.lens=50; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; r.resolution_x=int(RES*2.6); cam.sensor_width=36; co.location=(0,-11.2,0); co.rotation_euler=(pi/2,0,0); sc.view_settings.exposure=.35
r.filepath=f'{OUT}/{WHAT}.png'; bpy.ops.render.render(write_still=True)
