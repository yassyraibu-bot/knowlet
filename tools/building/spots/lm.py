"""観覧車・灯台・噴水の絵。python lm.py -- 素材 出力 名前 サンプル 倍率
水平に構えたカメラで、y=0 の面の 1m がどこでも同じ画素数になる(遠近はつく)。"""
import sys
src=open('../clock.py',encoding='utf8').read().split("def gear(")[0].replace('int(A[4])','float(A[4])'); exec(compile(src,'clock.py','exec'))
from mathutils import noise
r=sc.render; r.engine='CYCLES'; c=sc.cycles; c.samples=SPP; c.use_denoising=True; c.device='CPU'; c.max_bounces=5; c.transparent_max_bounces=24; c.sample_clamp_indirect=3
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bgn=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND')
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
r.image_settings.file_format='PNG'; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
SC=float(A[4])
# ---- 材質
def nodes(m): nt=m.node_tree; return nt,next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'),nt.links.new
def stone(n,c,scale=1.6,moss=.5,mossc='4d5a24',str_=.9):
    """苔むした野面積みの石"""
    if n in M: return M[n]
    m=mat(n,c,.9); nt,b,L=nodes(m); N=nt.nodes.new
    tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scale,scale,scale*1.75); L(tc.outputs['Object'],mp.inputs[0])
    no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.3; no.inputs['Detail'].default_value=8; L(tc.outputs['Object'],no.inputs[0])
    ad=N('ShaderNodeMix'); ad.data_type='VECTOR'; ad.inputs[0].default_value=.16; L(mp.outputs[0],ad.inputs[4]); L(no.outputs['Color'],ad.inputs[5])
    v=N('ShaderNodeTexVoronoi'); v.inputs['Randomness'].default_value=.75; L(ad.outputs[1],v.inputs[0]); e=N('ShaderNodeTexVoronoi'); e.feature='DISTANCE_TO_EDGE'; e.inputs['Randomness'].default_value=.75; L(ad.outputs[1],e.inputs[0])
    sp=N('ShaderNodeSeparateColor'); L(v.outputs['Color'],sp.inputs[0]); mr=N('ShaderNodeMapRange'); mr.inputs[3].default_value=.45; mr.inputs[4].default_value=1.25; L(sp.outputs[0],mr.inputs[0])
    ml=N('ShaderNodeMix'); ml.data_type='RGBA'; ml.blend_type='MULTIPLY'; ml.inputs[0].default_value=1; ml.inputs[6].default_value=lin(c); L(mr.outputs[0],ml.inputs[7])
    n2=N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=9*scale; n2.inputs['Detail'].default_value=10; L(tc.outputs['Object'],n2.inputs[0]); m2=N('ShaderNodeMapRange'); m2.inputs[1].default_value=.3; m2.inputs[2].default_value=.7; m2.inputs[3].default_value=.55; m2.inputs[4].default_value=1.2; L(n2.outputs[0],m2.inputs[0]); mu=N('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; L(ml.outputs[2],mu.inputs[6]); L(m2.outputs[0],mu.inputs[7])
    er=N('ShaderNodeMapRange'); er.inputs[1].default_value=.0; er.inputs[2].default_value=.07; L(e.outputs[0],er.inputs[0]); jo=N('ShaderNodeMix'); jo.data_type='RGBA'; L(er.outputs[0],jo.inputs[0]); jo.inputs[6].default_value=tuple(q*.16 for q in lin(c)[:3])+(1,); L(mu.outputs[2],jo.inputs[7])
    # 苔: 上を向いた面とむら
    ge=N('ShaderNodeNewGeometry'); sn=N('ShaderNodeSeparateXYZ'); L(ge.outputs['Normal'],sn.inputs[0]); n3=N('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value=.55; n3.inputs['Detail'].default_value=9; L(tc.outputs['Object'],n3.inputs[0])
    a1=N('ShaderNodeMath'); a1.operation='MULTIPLY_ADD'; L(sn.outputs[2],a1.inputs[0]); a1.inputs[1].default_value=.42; L(n3.outputs[0],a1.inputs[2]); mm=N('ShaderNodeMapRange'); mm.inputs[1].default_value=1.02-moss; mm.inputs[2].default_value=1.2-moss; L(a1.outputs[0],mm.inputs[0])
    mo=N('ShaderNodeMix'); mo.data_type='RGBA'; L(mm.outputs[0],mo.inputs[0]); L(jo.outputs[2],mo.inputs[6]); mo.inputs[7].default_value=lin(mossc); L(mo.outputs[2],b.inputs['Base Color'])
    b1=N('ShaderNodeBump'); b1.inputs['Strength'].default_value=str_; b1.inputs['Distance'].default_value=.12/scale; L(er.outputs[0],b1.inputs['Height']); b2=N('ShaderNodeBump'); b2.inputs['Strength'].default_value=.6; b2.inputs['Distance'].default_value=.05/scale; L(n2.outputs[0],b2.inputs['Height']); L(b1.outputs[0],b2.inputs['Normal']); L(b2.outputs[0],b.inputs['Normal'])
    return m
def carved(n,c,moss=.35):
    """彫った一枚石。目地なし"""
    if n in M: return M[n]
    m=mat(n,c,.85,0,bump=1.1); nt,b,L=nodes(m); N=nt.nodes.new
    old=b.inputs['Base Color'].links[0].from_socket; ge=N('ShaderNodeNewGeometry'); sn=N('ShaderNodeSeparateXYZ'); L(ge.outputs['Normal'],sn.inputs[0]); tc=N('ShaderNodeTexCoord'); n3=N('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value=1.6; n3.inputs['Detail'].default_value=9; L(tc.outputs['Object'],n3.inputs[0])
    a1=N('ShaderNodeMath'); a1.operation='MULTIPLY_ADD'; L(sn.outputs[2],a1.inputs[0]); a1.inputs[1].default_value=.35; L(n3.outputs[0],a1.inputs[2]); mm=N('ShaderNodeMapRange'); mm.inputs[1].default_value=1.02-moss; mm.inputs[2].default_value=1.25-moss; L(a1.outputs[0],mm.inputs[0]); mo=N('ShaderNodeMix'); mo.data_type='RGBA'; L(mm.outputs[0],mo.inputs[0]); L(old,mo.inputs[6]); mo.inputs[7].default_value=lin('56612c'); L(mo.outputs[2],b.inputs['Base Color'])
    for q in nt.nodes:
        if q.type=='BUMP': q.inputs['Strength'].default_value=.8; q.inputs['Distance'].default_value=.06
    return m
def grassm(n='grass',c1='4c5a22',c2='2c3a16',hea='5a3a55',amt=.35):
    if n in M: return M[n]
    m=mat(n,c1,.95); nt,b,L=nodes(m); N=nt.nodes.new; tc=N('ShaderNodeTexCoord'); a=N('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=.09; a.inputs['Detail'].default_value=12; a.inputs['Roughness'].default_value=.65; L(tc.outputs['Object'],a.inputs[0]); rp=N('ShaderNodeValToRGB'); L(a.outputs[0],rp.inputs[0]); E=rp.color_ramp.elements; E[0].position=.34; E[0].color=lin(c2); E[1].position=.56; E[1].color=lin(c1); x=E.new(.56+amt*.2); x.color=lin(hea); x=E.new(.75); x.color=lin(c2)
    L(rp.outputs[0],b.inputs['Base Color']); f=N('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=2.4; f.inputs['Detail'].default_value=12; L(tc.outputs['Object'],f.inputs[0]); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=1; bp.inputs['Distance'].default_value=.5; L(f.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
rockc=lambda:stone('rock','77736a',.18,.5,str_=1)
oak=mat('oak',tex='weathered_brown_planks',sc_=.45,dark='a8896a'); slate=mat('slate',tex='roof_slates_03',sc_=.32,dark='8b93a0'); winl=mat('winl','ffd08a',.5,0,'ffa845',6); wind=mat('wind','10161c',.2,.1); copper=mat('copper','5f8f7e',.6,.35,bump=3); thatch=mat('thatch','8a7448',.95,0,bump=5)
def tube(m,P,rad=.05,cyc=False,res=4):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=rad; cu.bevel_resolution=res; s=cu.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=cyc
    for i,p in enumerate(P): s.points[i].co=(*p,1)
    cu.materials.append(m); o=bpy.data.objects.new('t',cu); sc.collection.objects.link(o); s.use_smooth=True; return o
def braid(m,f,k,rad,n=None):
    """組みひも。f(角度, 横のずれ-1..1, 手前/奥-1..1) -> 点。3本のひもを編む"""
    n=n or k*24
    for j in range(3):
        ph=2*pi*j/3; tube(m,[f(2*pi*i/n,sin(k*2*pi*i/n/1+ph) if k%3==0 else sin(k*2*pi*i/n+ph),cos(2*(k*2*pi*i/n+ph))) for i in range(n)],rad,True)
def spiral3(m,cx,cy,cz,R0,rad,y=None):
    for j in range(3):
        P=[]
        a0=2*pi*j/3+pi/2; c0=(cx+R0*.5*cos(a0),cz+R0*.5*sin(a0))
        for i in range(90):
            t=i/89; a=a0+pi+t*4.6*pi; q=R0*.47*(1-t*.88); P.append((c0[0]+q*cos(a),cy,c0[1]+q*sin(a)))
        tube(m,P,rad)
def loft(m,rings,close=True,smooth=True,cap=False):
    n=len(rings[0]); v=[p for q in rings for p in q]; f=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(rings)-1) for i in range(n if close else n-1)]
    if cap: f+=[tuple(range(n))[::-1],tuple(range((len(rings)-1)*n,len(rings)*n))]
    return obj('lo',v,f,m,smooth)
def lath(m,pr,x=0,y=0,z=0,n=96): o=lathe(m,pr,n); o.location=(x,y,z); return o
def tree(x,y,z,h,seed=0,cols=('3c4a1c','4a5722','2f3d1a'),n=300):
    RR=random.Random(seed); leaf=mat('leaf'+cols[seed%len(cols)],cols[seed%len(cols)],.75); tr=mat('trk','3a2d22',.95,0,bump=3)
    for k in range(5):
        a=RR.random()*6.28; tube(tr,[(x,y,z-1),(x+.03*h*cos(a),y,z+h*.3),(x+h*.2*cos(a),y+h*.2*sin(a),z+h*(.55+.25*RR.random()))],h*.022)
    V=[];F=[]
    for q in range(16):
        a=RR.random()*6.28; d=RR.random()**.5*h*.34; rr=h*.17*RR.uniform(.7,1.2); c0=Vector((x+cos(a)*d,y+sin(a)*d,z+h*RR.uniform(.5,1)-d*.35))
        for j in range(n):
            u=Vector((RR.gauss(0,1),RR.gauss(0,1),RR.gauss(0,1))).normalized(); p=c0+u*rr*RR.uniform(.7,1.05); t=(u+Vector((RR.uniform(-.8,.8),RR.uniform(-.8,.8),RR.uniform(-.3,.9)))).normalized(); e=t.orthogonal().normalized()*h*.017; g=t.cross(e); i=len(V); V+=[tuple(p-e),tuple(p+g*.6),tuple(p+e),tuple(p-g*.6)]; F.append((i,i+1,i+2,i+3))
    obj('lv',V,F,leaf)
def hillf(x,y,amp=1,sd=0): return amp*(noise.fractal(Vector((x*.012+sd,y*.012,sd)),1,2.1,5)*9+noise.noise(Vector((x*.004+sd,y*.004,3+sd)))*16)
def ground(m,x0,x1,y0,y1,f,n=160,nn=None):
    nn=nn or n; V=[(x0+(x1-x0)*i/n,y0+(y1-y0)*(j/nn)**1.6,0) for j in range(nn+1) for i in range(n+1)]; V=[(x,y,f(x,y)) for x,y,_ in V]; return obj('g',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(nn) for i in range(n)],m,True)
def parent(objs,loc,rz=0,s=1):
    e=bpy.data.objects.new('e',None); sc.collection.objects.link(e)
    for o in objs: o.parent=e
    e.location=loc; e.rotation_euler=(0,0,rz); e.scale=(s,)*3; return e
def house(x,y,z,wd=6,dp=8,h=3.4,rz=0,lit=.8,seed=0,roof=None):
    """石壁の家。急な切妻、煙突、灯りのともる窓"""
    a=set(sc.objects); RR=random.Random(seed); st=stone('wall','a39c8c',1.5,.42); rh=wd*.72; rf=roof or slate
    prism(st,[(-wd/2,-1.5),(wd/2,-1.5),(wd/2,h),(0,h+rh),(-wd/2,h)],[],-dp/2,dp/2,.03)
    for s in(-1,1):
        L=math.hypot(wd/2+.35,rh*(wd/2+.35)/(wd/2)); o=box(rf,-L,0.05,-dp/2-.3,dp/2+.3,0,.2,.04) if s<0 else box(rf,-.05,L,-dp/2-.3,dp/2+.3,0,.2,.04); o.rotation_euler=(0,(-1 if s<0 else 1)*math.atan2(rh,wd/2),0); o.location=(0,0,h+rh)
    for s in(-1,1): box(st,wd*.12-.45,wd*.12+.45,s*(dp/2-.6)-.45,s*(dp/2-.6)+.45,h+rh*.6,h+rh+1.3,.05); box(st,wd*.12-.55,wd*.12+.55,s*(dp/2-.6)-.55,s*(dp/2-.6)+.55,h+rh+1.2,h+rh+1.4,.04)
    def win(px,pz,ww,hh,side=None):
        g=winl if RR.random()<lit else wind; pts=[(px-ww/2,pz),(px+ww/2,pz),(px+ww/2,pz+hh*.62)]+[(px+ww/2*cos(t),pz+hh*.62+hh*.38*sin(t)) for t in(pi/6,pi/3,pi/2,2*pi/3,5*pi/6)]+[(px-ww/2,pz+hh*.62)]
        if side is None: prism(g,pts,[],-dp/2-.03,-dp/2+.1,.01); prism(oak,[(px-.03,pz),(px+.03,pz),(px+.03,pz+hh*.98),(px-.03,pz+hh*.98)],[],-dp/2-.08,-dp/2,.005); box(oak,px-ww/2,px+ww/2,-dp/2-.08,-dp/2,pz+hh*.5-.03,pz+hh*.5+.03,.005); box(carved('cut','aaa595',.2),px-ww/2-.12,px+ww/2+.12,-dp/2-.16,-dp/2,pz-.14,pz,.02)
        else: box(g,side*wd/2-.05,side*wd/2+.05,px-ww/2,px+ww/2,pz,pz+hh,.01)
    win(-wd*.24,1.1,.8,1.25); win(wd*.28,1.1,.8,1.25); win(0,h+.6,.7,1.15); prism(oak,[(-.1,-.2),(.85,-.2),(.85,1.6),(.6,2.05),(.15,2.05),(-.1,1.6)],[],-dp/2-.06,-dp/2+.1,.02)
    for s in(-1,1): [win(q,1.1,.8,1.1,s) for q in(-dp*.28,0,dp*.28)]
    return parent([o for o in sc.objects if o not in a],(x,y,z),rz)
def rtower(x,y,z,h=26,rad=2.4,lit=True):
    """アイルランドの円塔"""
    st=stone('wall','a39c8c',1.5,.42); lath(st,[(rad*1.12,-3),(rad*1.08,0),(rad*.86,h),(rad*.95,h+.05),(rad*.95,h+.4)],x,y,z); lath(slate,[(rad*1.05,h+.35),(rad*.5,h+rad*1.4),(0,h+rad*2.7)],x,y,z,32)
    for k in range(4): q=rad*(1.08-.22*(k+1)/5)+.01; box(winl if lit else wind,x-.25,x+.25,y-q-.02,y-q+.4,z+h*(k+1)/5,z+h*(k+1)/5+1.2,.02)
    for a in(-1,0,1): box(winl if lit else wind,x+sin(a*.75)*rad*.88-.25,x+sin(a*.75)*rad*.88+.25,y-cos(a*.75)*rad*.88-.05,y-cos(a*.75)*rad*.88+.3,z+h-2,z+h-.6,.02)
def hcross(x,y,z,h=5,m=None):
    """高十字。輪のついた石の十字"""
    m=m or carved('cross','8f8b7e',.42); s=h/5; a=set(sc.objects); box(m,-.95*s,.95*s,-.6*s,.6*s,-.5,.55*s,.06); prism(m,[(-.42*s,.4*s),(.42*s,.4*s),(.3*s,5*s),(-.3*s,5*s)],[],-.22*s,.22*s,.05*s); prism(m,[(-1.3*s,3.3*s),(1.3*s,3.3*s),(1.3*s,3.95*s),(-1.3*s,3.95*s)],[],-.22*s,.22*s,.05*s); prism(m,circ(1.05*s,64,0,3.62*s),[circ(.78*s,64,0,3.62*s)[::-1]],-.14*s,.14*s,.03*s); lathe(m,[(0,.3*s),(.2*s,.2*s),(.3*s,0),(.2*s,-.2*s),(0,-.3*s)],24).location=(0,-.18*s,3.62*s)
    for k in range(4): P=[]; [P.append((.13*s*sin(t*pi*2*1.5+pi*(k%2)),-.23*s-.02*s*cos(t*pi*4*1.5),(.8+(k//2)*1.15+t*1.1)*s)) for t in[i/30 for i in range(31)]]; tube(m,P,.045*s)
    return parent([o for o in sc.objects if o not in a],(x,y,z),R.uniform(-.2,.2))
def menhir(x,y,z,h): 
    m=carved('men','85837a',.5); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1); o=bpy.context.object; o.data.materials.append(m)
    for v in o.data.vertices: p=v.co; d=1+noise.fractal(p*1.4+Vector((x,y,0)),1,2,5)*.35; v.co=Vector((p.x*d*h*.2*(1-.25*p.z),p.y*d*h*.13,p.z*h*.62*(1+.1*noise.noise(p*3+Vector((x,0,0))))+h*.4))
    [setattr(p,'use_smooth',True) for p in o.data.polygons]; o.location=(x,y,z); o.rotation_euler=(R.uniform(-.08,.08),R.uniform(-.1,.1),R.uniform(-.5,.5))
def fog(y,z0,z1,al,col='8fa6bb',x=900,sd=0,sc_=.02,es=.5):
    """霧の幕。下ほど濃い"""
    m=bpy.data.materials.new('fog'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new; o=N('ShaderNodeOutputMaterial'); mx=N('ShaderNodeMixShader'); t=N('ShaderNodeBsdfTransparent'); e=N('ShaderNodeEmission'); e.inputs[0].default_value=lin(col); e.inputs[1].default_value=es
    g=N('ShaderNodeNewGeometry'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(sc_,1,sc_*2.6); mp.inputs['Location'].default_value=(sd,sd,0); L(g.outputs['Position'],mp.inputs[0]); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=6; L(mp.outputs[0],n.inputs[0]); nr=N('ShaderNodeMapRange'); nr.inputs[1].default_value=.3; nr.inputs[2].default_value=.7; nr.inputs[3].default_value=.25; L(n.outputs[0],nr.inputs[0])
    s=N('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],s.inputs[0]); mr=N('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=z1; mr.inputs[2].default_value=z0; mr.inputs[4].default_value=al; L(s.outputs[2],mr.inputs[0]); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; L(nr.outputs[0],mu.inputs[0]); L(mr.outputs[0],mu.inputs[1])
    L(mu.outputs[0],mx.inputs[0]); L(t.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); q=obj('f',[(-x,y,z0-30),(x,y,z0-30),(x,y,z1),(-x,y,z1)],[(0,1,2,3)],m); q.visible_diffuse=q.visible_glossy=q.visible_shadow=False
# ---- カメラと光
def frame(x0,x1,z0,z1,px,camz,dist,transp=True):
    cam.type='PERSP'; W_,H_=x1-x0,z1-z0; r.resolution_x=round(W_*px*SC); r.resolution_y=round(H_*px*SC); cam.sensor_fit='HORIZONTAL'; cam.sensor_width=36; cam.lens=36*dist/W_; co.location=(0,-dist,camz); co.rotation_euler=(pi/2,0,0); cam.shift_x=((x0+x1)/2)/W_; cam.shift_y=((z0+z1)/2-camz)/W_; cam.clip_end=30000; cam.clip_start=.5; r.film_transparent=transp; r.image_settings.color_mode='RGBA' if transp else 'RGB'
def sun(d,e,col,ang=.03): l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=col; l.angle=ang; o=bpy.data.objects.new('s',l); o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(o)
def amb(col,e): bgn.inputs[0].default_value=(*col,1); bgn.inputs[1].default_value=e
def night(): amb((.22,.36,.55),.42); sun((-.5,-.6,.75),1.0,(.55,.75,1),.05); sc.view_settings.exposure=.35
def done(): r.filepath=f'{OUT}/{WHAT}.png'; bpy.ops.render.render(write_still=True)
exec(open(WHAT.split('_')[0]+'.py',encoding='utf8').read())
