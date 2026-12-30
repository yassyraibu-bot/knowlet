"""橋の中。python bridge.py -- 素材 出力 名前 サンプル 1mの画素数
名前: girB girF towB towF clfL clfR barge truck car1 car2 bus bg"""
src=open('clock.py',encoding='utf8').read().split("if WHAT.startswith('gear') or")[0]; exec(compile(src,'clock.py','exec'))
from mathutils import noise
TH=math.radians(13); K=RES
red=mat('red','b3200f',.36,.15,bump=.6); red2=mat('red2','8d170b',.45,.15,bump=.6); conc=mat('conc','a39d92',.8,0,bump=.5); asp=mat('asp',tex='asphalt_02',sc_=.25,dark='8b8f98'); white=mat('white','e9e6da',.6); yel=mat('yel','e8a712',.5); cab=mat('cab','8f1a0d',.4,.2); gal=mat('gal','8f979c',.35,.9); blk=mat('blk','141414',.6); glass=mat('glass','0d1a26',.06,.2); tail=mat('tail','c01010',.3,0,'ff2010',1.5); head=mat('head','fff3d8',.2,0,'ffe2a8',2.5); navy=mat('navy','1b2c46',.5,.2,bump=.5); wood=mat('wood',tex='weathered_brown_planks',sc_=.3); chrome=mat('chrome','c8ccd0',.15,1)
AZ=math.radians(24)
def sprite(w,h,cz,cx=0,cy=0):
    """正投影。右へ行くほど遠い。w,h は m。画面の中心に (cx,cy,cz) が来る"""
    r.film_transparent=True; r.image_settings.color_mode='RGBA'; cam.type='ORTHO'; cam.ortho_scale=max(w,h); cam.clip_end=900; r.resolution_x=round(w*K); r.resolution_y=round(h*K); co.rotation_euler=(pi/2-TH,0,-AZ); d=300; co.location=(cx-d*cos(TH)*sin(AZ),cy-d*cos(TH)*cos(AZ),cz+d*sin(TH))
def light(sun=4.2,sky=.85,dirz=(-.62,-.62,.42),col=(1,.72,.45)):
    nt=w.node_tree; e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(TEX+'/kloofendal_48d_partly_cloudy_puresky_2k.hdr'); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(.9,.82,.95,1); b=next(n for n in nt.nodes if n.type=='BACKGROUND'); nt.links.new(e.outputs[0],mx.inputs[6]); nt.links.new(mx.outputs[2],b.inputs[0]); b.inputs[1].default_value=sky*.5
    l=bpy.data.lights.new('s','SUN'); l.energy=sun; l.color=col; l.angle=.02; o=bpy.data.objects.new('s',l); o.rotation_euler=Vector(dirz).to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(o)
def beam(m,p,q,wd=.35,dp=.35,bev=.03):
    p,q=Vector(p),Vector(q); L=(q-p).length; o=box(m,-L/2,L/2,-wd/2,wd/2,-dp/2,dp/2,bev); o.location=(p+q)/2; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(q-p).normalized().to_track_quat('X','Z'); return o
def bolts(m,x,y,z,nx,nz,s=.3): [box(m,x+(i-(nx-1)/2)*s-.06,x+(i-(nx-1)/2)*s+.06,y-.07,y,z+(j-(nz-1)/2)*s-.06,z+(j-(nz-1)/2)*s+.06,.03) for i in range(nx) for j in range(nz)]
def girder(front):
    if front:
        box(red,-6,6,-7.3,-7.05,1.15,1.35,.03); box(red,-6,6,-7.28,-7.1,.62,.74,.02)
        for i in range(8): box(red,-6+i*1.5+.65,-6+i*1.5+.85,-7.3,-7.05,-.1,1.2,.02)
        for i in range(40): box(red2,-6+i*.3+.13,-6+i*.3+.17,-7.2,-7.14,.1,1.15,0)
        return
    box(asp,-6,6,-6.2,6.2,-.35,0,0); 
    for s in(-1,1): box(conc,-6,6,min(s*6.2,s*7.1),max(s*6.2,s*7.1),-.4,.22,.03); box(white,-6,6,s*5.8-.08,s*5.8+.08,0,.012,0)
    for x in(-3,3): box(yel,x-1.5,x+1.5,-.09,.09,0,.012,0)
    box(red,-6,6,7.05,7.3,1.15,1.35,.03); [box(red,-6+i*1.5+.65,-6+i*1.5+.85,7.05,7.3,-.1,1.2,.02) for i in range(8)]
    for y in(-7,7):
        for z in(-.75,-4.6): box(red,-6,6,y-.32,y+.32,z-.36,z+.36,.05); box(red2,-6,6,y-.42,y+.42,z+.3,z+.38,.01); box(red2,-6,6,y-.42,y+.42,z-.38,z-.3,.01)
        for i in range(5): x=-6+i*3; e=.0 if 0<i<4 else (.17 if i==0 else -.17); box(red,x+e-.17,x+e+.17,y-.24,y+.24,-4.3,-1.0,.03)
        for i in range(4): a,b=-6+i*3,-3+i*3; beam(red,(a if i%2 else b,y,-4.4),(b if i%2 else a,y,-1),.3,.3)
        for i in range(5):
            x=max(-5.45,min(5.45,-6+i*3))
            for z in(-.75,-4.6): box(red2,x-.55,x+.55,y-.4,y-.3,z-.3,z+.3,.02); bolts(red,x,y-.4,z,4,2,.27)
    for i in range(4): box(red2,-4.5+i*3-.2,-4.5+i*3+.2,-7,7,-1.5,-.4,.02)
    for i in range(3): beam(red2,(-6+i*4,-7,-4.6),(-2+i*4,7,-4.6),.3,.3); 
    [box(red2,x-.2,x+.2,-7,7,-4.9,-4.4,.02) for x in(-5.7,0,5.7)]
    [box(gal,x-.5,x+.5,-7.6,-7.3,-.2,.35,.05) for x in(-5.4,5.4)]
def tower(front):
    T_,B=42,-26
    def leg(y):
        for z0,z1,q,d in((B,-6,2.9,2.3),(-6,15,2.55,2.05),(15,29,2.2,1.8),(29,T_,1.9,1.55)):
            box(red,-q,q,y-d,y+d,z0,z1,.1); [box(red2,-q-.12,q+.12,y-d-.12,y+d+.12,z-.35,z+.35,.05) for z in(z1,)]
            for u in(-.62,0,.62): box(red2,u*q-.26,u*q+.26,y-d-.16,y-d+.05,z0+1,z1-1,.05)
            n=int((z1-z0)/3.2); [bolts(red,s*q*.9,y-d,z0+1.6+k*3.2,1,3,.4) for k in range(n) for s in(-1,1)]
        box(red2,-2.5,2.5,y-2,y+2,T_,T_+1,.12); box(red,-1.6,1.6,y-1.3,y+1.3,T_+1,T_+2.2,.15); lathe(head,[(0,0),(.75,.05),(.95,.5),(.75,1.1),(0,1.35)],32).location=(0,y,T_+2.2)
    if front:
        leg(-9.2); box(conc,-7.5,7.5,-15,-5,-40,B,.6); box(conc,-6,6,-13,-6,B,B+1.6,.3); [box(blk,-6+i*3-.4,-6+i*3+.4,-15.3,-15,-36,-28,.1) for i in range(5)]; box(yel,-7.6,7.6,-15.1,-14.9,-27.2,-26.6,.05)
        return
    leg(9.2); box(conc,-7.5,7.5,-5,15,-40,B,.6)
    for z,h in((13,3.2),(26.5,2.8),(38,3.4)):
        box(red,-1.5,1.5,-7.5,7.5,z,z+h,.1); [box(red2,-1.7,1.7,-7.4,7.4,q-.25,q+.25,.05) for q in(z,z+h)]
    for a,b in((-24,-8),): beam(red2,(0,-8,a),(0,8,b),1.1,1.1); beam(red2,(.6,8,a),(.6,-8,b),1.1,1.1)
def rock(side):
    """岸の崖。side=1 で海が右"""
    N,Mz=420,240; v=[]; f=[]
    def P(u,t):
        x=-34+68*u; z=.0-44*t; y=-13-16*t**1.3
        return x,y,z
    ex=lambda t:14+9*t**1.2
    # 前の面と海側の面を1枚で: s は輪郭に沿った長さ
    for j in range(Mz+1):
        t=j/Mz
        for i in range(N+1):
            s=i/N*110; X=ex(t)
            if s<58: x=-58+X+s; y=-13-15*t**1.2; nx,ny=0,-1
            else: q=(s-58); a=min(q/9,1)*pi/2; x=X+9*sin(a)*.6; y=-13-15*t**1.2+9*(1-cos(a))+max(0,q-9); nx,ny=sin(a),-cos(a)
            p=Vector((x*.09,y*.09,-t*3.2)); vd=noise.voronoi(Vector((x*.085,y*.085,-t*1.7))+noise.noise_vector(p*2)*.22)[0]; d=noise.fractal(p,1,2.2,8)*2.6-(1-min(1,(vd[1]-vd[0])*4))*1.3+noise.fractal(Vector((x*.05,y*.05,-t*7)),1,2,4)*1.6+noise.fractal(p*6,1,2.1,5)*.5
            d*=min(1,t*14+.05); v.append((side*(x+nx*d),y+ny*d,-.35-44*t+noise.noise(p*3)*.6*min(1,t*14)))
    f=[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i)[::side] for j in range(Mz) for i in range(N)]
    m=mat('rock','8a7867',.9,0,bump=.55); nt=m.node_tree; b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); L=nt.links.new
    geo=nt.nodes.new('ShaderNodeNewGeometry'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); L(geo.outputs['Normal'],sp.inputs[0]); cr=nt.nodes.new('ShaderNodeMapRange'); cr.inputs[1].default_value=.6; cr.inputs[2].default_value=.85; L(sp.outputs[2],cr.inputs[0]); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; old=b.inputs['Base Color'].links[0].from_socket; L(cr.outputs[0],mx.inputs[0]); L(old,mx.inputs[6]); mx.inputs[7].default_value=lin('5a6a2c'); L(mx.outputs[2],b.inputs['Base Color'])
    for n in nt.nodes:
        if n.type=='BUMP': n.inputs['Strength'].default_value=1; n.inputs['Distance'].default_value=1.2
    obj('rock',v,f,m,True)
    grass=mat('grass',tex='sparse_grass',sc_=.12,dark='ffffd0'); G=[]; n=44
    for j in range(n+1):
        for i in range(n+1): x=-58+ (58+ex(0)+4)*i/n; y=-14+46*j/n; G.append((side*x,y,-.5+max(0,(abs(y)-9)*.1)+noise.noise(Vector((x*.12,y*.12,3)))*.8*(1 if abs(y)>9 else .1)))
    obj('g',G,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i)[::side] for j in range(n) for i in range(n)],grass,True)
    # 道と、ケーブルを留める台
    x0,x1=sorted((-60*side,12.2*side)); box(asp,x0,x1,-6.2,6.2,-.6,0,0); [box(white,x0,x1,s*5.8-.08,s*5.8+.08,0,.012,0) for s in(-1,1)]; [box(yel,-60*side+i*6*side-1.5,-60*side+i*6*side+1.5,-.09,.09,0,.012,0) for i in range(1,12)]
    for y in(-9.6,9.6):
        o=prism(conc,[(side*a,b) for a,b in((-16,-1),(4,-1),(4,1.5),(-3,7),(-16,7))][::side],[],y-2.2,y+2.2,.15)
        box(conc,*sorted((-16.4*side,-2.6*side)),y-2.5,y+2.5,6.8,7.4,.08)
    [box(conc,*sorted((4*side,12*side)),min(s*6.4,s*7.2),max(s*6.4,s*7.2),-1,.9,.05) for s in(-1,1)]
    leaf=mat('leaf','4a6426',.7); leaf2=mat('leaf2','6a7a30',.7); tr=mat('tr','4a3524',.9)
    for k in range(70):
        x=-58+R.random()*66; y=R.choice([R.uniform(14,31),R.uniform(14,31),R.uniform(-13.4,-12.4)]); h=R.uniform(2.6,6) if y>0 else R.uniform(.7,1.4); X=side*x; z=(y-9)*.1 if y>0 else 0
        if y>0: rod(tr,(X,y,z-1),(X,y,z+h*.6),.22,8)
        V=[];F_=[]
        for q in range(12 if y>0 else 5):
            a=R.random()*6.28; rr=h*.3*R.uniform(.6,1.1); c0=Vector((X+cos(a)*h*.26,y+sin(a)*h*.26,z+h*R.uniform(.5,1)))
            for j in range(420 if y>0 else 160):
                u=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized(); p=c0+Vector((u.x*rr,u.y*rr,u.z*rr*.8))*R.uniform(.72,1.05); t=(u+Vector((R.uniform(-.7,.7),R.uniform(-.7,.7),R.uniform(-.3,.9)))).normalized(); e=t.orthogonal().normalized()*(.2 if y>0 else .13); g=t.cross(e); i=len(V); V+=[tuple(p-e),tuple(p+g*.55),tuple(p+e),tuple(p-g*.55)]; F_.append((i,i+1,i+2,i+3))
        obj('lv',V,F_,R.choice([leaf,leaf2]))
def wheel(x,y,rr=.5,wd=.32): cyl(blk,rr,y-wd/2,y+wd/2,x,rr,.05); cyl(chrome,rr*.58,y-wd/2-.015,y,x,rr,.02); cyl(blk,rr*.2,y-wd/2-.03,y,x,rr,.01)
def body(m,pts,y0,y1,b=.09): return prism(m,pts,[],y0,y1,b)
def truck():
    or_=mat('or','e0860f',.3,.1); gr=mat('gr','4b4f55',.5,.5)
    [wheel(x,y,.62,.42) for x in(3.2,-1.7,-3.2) for y in(-1.15,1.15)]
    box(gr,-4.4,4.4,-.6,.6,.65,1.05,.05); box(blk,1.2,2.3,-1.25,-.6,.55,1.1,.08)
    body(or_,[(2.2,.95),(4.5,.95),(4.5,2.0),(4.2,3.15),(2.2,3.25)],-1.25,1.25,.12); body(glass,[(2.75,2.05),(3.95,2.05),(3.85,2.95),(2.75,2.98)],-1.28,1.28,.02); box(chrome,4.45,4.65,-1.2,1.2,.75,1.1,.05); [box(head,4.5,4.62,s*1-.2,s*1+.2,1.25,1.5,.04) for s in(-1,1)]
    body(or_,[(-4.6,1.55),(-4.3,1.2),(1.6,1.2),(1.9,3.1),(-4.75,3.0)][::1],-1.3,1.3,.05); [box(mat('or2','b5680a',.4,.1),x-.08,x+.08,-1.42,-1.25,1.25,3.0,.03) for x in(-3.9,-2.8,-1.7,-.6,.5)]; box(or_,-4.8,1.95,-1.42,-1.2,2.92,3.12,.03); box(or_,1.6,2.5,-1.2,1.2,3.0,3.15,.03)
    st=mat('st','7a6f62',.95,0,bump=2)
    for k in range(150):
        x=R.uniform(-4.2,1.5); rr=R.uniform(.18,.42); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=rr,location=(x,R.uniform(-1,1),2.85+.55*(1-((x+1.3)/3.2)**2)+R.uniform(-.25,.1))); o=bpy.context.object; o.data.materials.append(st); o.rotation_euler=(R.random()*6,R.random()*6,0)
    box(tail,-4.72,-4.6,-1.2,-.9,1.0,1.2,.02); box(blk,-4.5,-2.4,-1.3,-1.2,.95,1.15,.02)
def car(c,kind):
    p=mat('paint'+c,c,.18,.25); q=next(x for x in p.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs; q['Coat Weight'].default_value=1
    if kind=='bus':
        [wheel(x,y,.5,.35) for x in(3.4,-2.9) for y in(-1.1,1.1)]; body(p,[(-5.2,.45),(5.2,.45),(5.3,1.2),(5.1,3.0),(4.8,3.15),(-5,3.15),(-5.2,2.9)],-1.25,1.25,.12); box(white,-5.25,5.25,-1.28,1.28,1.25,1.45,.02)
        [box(glass,-4.8+i*1.35,-3.65+i*1.35,-1.28,1.28,1.65,2.65,.05) for i in range(7)]; box(glass,4.95,5.28,-1.1,1.1,1.5,2.7,.05); [box(head,5.2,5.34,s*.9-.18,s*.9+.18,.8,1.02,.03) for s in(-1,1)]; box(tail,-5.28,-5.1,-1.2,-.9,.9,1.3,.02); return
    [wheel(x,y,.36,.24) for x in(1.35,-1.35) for y in(-.78,.78)]
    if kind=='van': pts=[(-2.2,.35),(2.2,.35),(2.25,.95),(1.6,1.15),(.95,1.85),(-2.05,1.9),(-2.25,1.0)]; gl=[(1.35,1.18),(.85,1.7),(-1.85,1.74),(-1.95,1.15)]
    else: pts=[(-2.2,.35),(2.2,.35),(2.25,.75),(1.1,.95),(.45,1.42),(-1.0,1.44),(-1.75,1.0),(-2.25,.9)]; gl=[(.95,.96),(.38,1.33),(-.95,1.35),(-1.5,.98)]
    body(p,pts,-.88,.88,.1); body(glass,gl[::-1],-.9,.9,.01); box(p,-.35,-.25,-.92,.92,.95,1.4 if kind!='van' else 1.8,.01); [box(head,2.12,2.27,s*.62-.16,s*.62+.16,.62,.78,.03) for s in(-1,1)]; [box(tail,-2.28,-2.1,s*.62-.16,s*.62+.16,.68,.84,.03) for s in(-1,1)]
def barge():
    H_=[(-15,0),(-14,-2.6),(13,-2.6),(16,0)]; prism(navy,H_,[],-6,6,.25); box(red2,-14.4,14.6,-6.1,6.1,-2.7,-1.7,.2); box(wood,-14.5,15,-5.6,5.6,0,.12,0); [box(blk,-13+i*3.4-.5,-13+i*3.4+.5,-6.5,-6.1,-1.2,-.2,.2) for i in range(9)]
    [box(yel,x-.5,x+.5,-5,5,.1,1.5,.08) for x in(-4.5,4.5)]; box(white,-14,-9.4,-3,3,.1,3.2,.12); box(glass,-13.6,-9.8,-3.05,3.05,1.9,2.8,.03); box(red,-14.2,-9.2,-3.3,3.3,3.2,3.5,.05); rod(gal,(-12.5,0,3.4),(-12.5,0,7.5),.1); rod(red2,(-11,1.5,3.4),(-11,1.5,5),.45,24); [rod(gal,(a,-5.8,0),(a,-5.8,1.1),.05) for a in[-8+i*2 for i in range(12)]]; rod(gal,(-8,-5.8,1.1),(14,-5.8,1.1),.05)
c.samples=SPP; sc.view_settings.exposure=.15
B_=WHAT; WHAT=WHAT[:-1] if WHAT in('car1r','car2r','busr') else WHAT
SP={'girB':(18,12,-1.6),'girF':(18,12,-1.6),'towB':(30,96,3),'towF':(30,96,3),'clfL':(84,72,-14,-14),'clfR':(84,72,-14,14),'barge':(38,20,2),'truck':(12,7,1.7),'car1':(6.4,4,.8),'car2':(6.4,4.2,.9),'bus':(12.4,7.4,1.6)}
{'girB':lambda:girder(0),'girF':lambda:girder(1),'towB':lambda:tower(0),'towF':lambda:tower(1),'clfL':lambda:rock(1),'clfR':lambda:rock(-1),'barge':barge,'truck':truck,'car1':lambda:car('b8281e','sedan'),'car2':lambda:car('dfe3e6','van'),'bus':lambda:car('1d5c8a','bus'),'bg':lambda:0}[WHAT]()
if B_!=WHAT:
    e=bpy.data.objects.new('e',None); sc.collection.objects.link(e); [setattr(o,'parent',e) for o in list(sc.objects) if o.parent is None and o!=e and o.type in('MESH','CURVE')]; e.rotation_euler=(0,0,pi)
if WHAT in('towB','towF','clfL','clfR','barge'): o=box(blk,-900,900,-900,900,-33 if WHAT!='barge' else -3,-32 if WHAT!='barge' else -1.7,0); o.is_holdout=True
if WHAT!='bg': sprite(*SP[WHAT])
if WHAT!='bg': light()
r.filepath=f'{OUT}/{B_}.png'
if WHAT!='bg': bpy.ops.render.render(write_still=True)

if WHAT=='bg':
    # 海と空と遠くの島。遠近のある1枚絵。海面だけは2枚(昼の光)
    r.film_transparent=False; r.resolution_x=RES; r.resolution_y=RES*5//8; cam.lens=32; cam.clip_end=60000; co.location=(0,0,26); co.rotation_euler=(pi/2,0,0); cam.shift_y=-.02
    sea=mat('sea','06222c',.09); nt=sea.node_tree; b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); L=nt.links.new; tc=nt.nodes.new('ShaderNodeTexCoord'); hs=[]
    for sc_,de,st_,di in((.012,3,.5,14),(.09,6,.55,1.6),(.6,4,.35,.3)):
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc_; n.inputs['Detail'].default_value=de; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.45,1,1); L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],n.inputs[0]); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=st_; bp.inputs['Distance'].default_value=di; L(n.outputs[0],bp.inputs['Height']); 
        if hs: L(hs[-1].outputs[0],bp.inputs['Normal'])
        hs.append(bp)
    L(hs[-1].outputs[0],b.inputs['Normal']); obj('sea',[(-40000,-50,0),(40000,-50,0),(40000,50000,0),(-40000,50000,0)],[(0,1,2,3)],sea)
    def isle(cx,cy,wx,h,sd,c,n=160):
        m=mat('is'+str(sd),c,.95,0); V=[]; 
        for j in range(n//3+1):
            for i in range(n+1):
                u,v=i/n*2-1,j/(n//3)*2-1; f=max(0,1-u*u)**.8*max(0,1-v*v); z=f*(noise.fractal(Vector((u*2.6+sd,v*1.2,sd)),1,2.1,8)*.42+.62)*h; V.append((cx+u*wx,cy+v*wx*.35,z-2+noise.noise(Vector((u*60,v*20,sd)))*h*.03*f))
        obj('i',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n//3) for i in range(n)],m,True)
    isle(-5200,9500,4200,900,1,'5b6675',420); isle(5200,12000,6500,1250,2.3,'747e8c',420); isle(900,15000,7000,800,4.7,'9398a0',300); isle(2600,4700,700,150,7.1,'46524c',260)
    # 向こう岸の街
    for k in range(260):
        x=R.gauss(-2300,900); y=6300+R.uniform(0,500); q=R.uniform(18,45); h=R.choice([20,30,40,60,90])*R.uniform(.7,1.3)*(1.5 if abs(x+2300)<500 else 1); box(mat('ct'+str(k%3),('8c8f95','a39a90','6f7a88')[k%3],.7),x-q,x+q,y-q,y+q,0,h,0)
    nt=w.node_tree; b=next(n for n in nt.nodes if n.type=='BACKGROUND'); e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(TEX+'/kloofendal_48d_partly_cloudy_puresky_2k.hdr'); tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.radians(float(A[5]) if len(A)>5 else 200)); L=nt.links.new; L(tc.outputs['Generated'],mp.inputs[0]); L(mp.outputs[0],e.inputs[0])
    sp=nt.nodes.new('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'],sp.inputs[0]); rp=nt.nodes.new('ShaderNodeValToRGB'); L(sp.outputs[2],rp.inputs[0]); E_=rp.color_ramp.elements; E_[0].position=0; E_[0].color=(1.0,.42,.16,1); E_[1].position=.62; E_[1].color=(.2,.27,.5,1); 
    for p_,c_ in((.07,(1.0,.55,.28,1)),(.2,(.74,.5,.45,1)),(.36,(.4,.4,.55,1))): x=E_.new(p_); x.color=c_
    bw=nt.nodes.new('ShaderNodeRGBToBW'); L(e.outputs[0],bw.inputs[0]); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.15; mr.inputs[2].default_value=1.3; mr.inputs[3].default_value=.62; mr.inputs[4].default_value=1.75; L(bw.outputs[0],mr.inputs[0]); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L(rp.outputs[0],mx.inputs[6]); L(mr.outputs[0],mx.inputs[7]); L(mx.outputs[2],b.inputs[0]); b.inputs[1].default_value=1.05
    l=bpy.data.lights.new('s','SUN'); l.energy=2.6; l.color=(1,.6,.3); l.angle=.03; o=bpy.data.objects.new('s',l); o.rotation_euler=Vector((-.55,.75,.13)).to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(o)
    # もや
    sc.view_layers[0].use_pass_mist=True; w.mist_settings.start=1500; w.mist_settings.depth=16000
    vol=mat('haze'); 
    sc.view_settings.exposure=0; bpy.ops.render.render(write_still=True)
