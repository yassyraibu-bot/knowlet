"""背景。ドットの模様を貼った立体の模型を、ピントの浅いカメラで描く。模様も計算で作る"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import spr
from spr import *
rng=np.random.default_rng(7); random.seed(7)
def img(a,name):
    h,w=a.shape[:2]; im=bpy.data.images.new(name,w,h,alpha=True); b=np.ones((h,w,4),'f4'); b[...,:a.shape[2]]=a; im.pixels.foreach_set(b[::-1].ravel()); im.update(); im.pack(); return im
def hx(*c): return np.array([[int(h[i:i+2],16)/255 for i in(0,2,4)] for h in c])
def noisy(pal,w,h,p=None,cl=2):
    i=rng.choice(len(pal),(h//cl+1,w//cl+1),p=p).repeat(cl,0).repeat(cl,1)[:h,:w]; j=rng.choice(len(pal),(h,w),p=p); return hx(*pal)[np.where(rng.random((h,w))<.55,i,j)]
def bricks(pal,mort,w=64,h=64,bw=16,bh=8,moss=None):
    a=np.zeros((h,w,3)); P=hx(*pal); M=hx(mort)[0]
    for r in range(h//bh):
        o=(r%2)*bw//2
        for c in range(w//bw):
            col=P[rng.integers(len(P))]
            for y in range(bh):
                for x in range(bw):
                    q=(c*bw+x+o)%w; yy=r*bh+y; v=col*(1+.05*rng.normal()); 
                    if y==0: v=v*1.16
                    if y==bh-2 or x==bw-2: v=v*.86
                    if y==bh-1 or x==bw-1: v=M
                    a[yy,q]=v
    if moss is not None:
        for _ in range(moss):
            x,y,r=rng.integers(w),rng.integers(h),rng.integers(2,6)
            for dy in range(-r,r):
                for dx in range(-r,r):
                    if dx*dx+dy*dy*2<r*r*rng.random(): a[(y+dy)%h,(x+dx)%w]=hx('4f7a30','6a9a3c','3f6428')[rng.integers(3)]
    return a.clip(0,1)
def planks(pal,w=64,h=64,pw=8):
    a=np.zeros((h,w,3)); P=hx(*pal)
    for c in range(w//pw):
        col=P[rng.integers(len(P))]; cut=rng.integers(h)
        for x in range(pw):
            s=rng.normal(size=h//8+1).repeat(8)[:h]*.05
            a[:,c*pw+x]=col*(1+s[:,None])*(.5 if x==pw-1 else 1.12 if x==0 else 1)
        a[cut,c*pw:c*pw+pw]*=.5
    return a.clip(0,1)
def tmat(a,name,sc=1.0,alpha=False,em=0,proj='BOX',rough=.9):
    """世界座標で貼る。64ドット=4単位"""
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); N,L=nt.nodes.new,nt.links.new
    t=N('ShaderNodeTexImage'); t.image=img(a,name); t.interpolation='Closest'
    if proj=='BOX':
        t.projection='BOX'; g=N('ShaderNodeNewGeometry'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(sc/4,)*3; L(g.outputs['Position'],mp.inputs[0]); L(mp.outputs[0],t.inputs[0])
    else:
        u=N('ShaderNodeTexCoord'); L(u.outputs['UV'],t.inputs[0]); t.extension='CLIP'
    L(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough
    if alpha: L(t.outputs[1],b.inputs['Alpha'])
    if em: L(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em
    return m
def card(m,c,w,h,yaw=0,tilt=0):
    M=Matrix.Rotation(yaw,3,'Z')@Matrix.Rotation(tilt,3,'X'); v=[Vector(c)+M@Vector(p) for p in((-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h))]; o=add(v,[(0,1,2,3)],m,False); u=o.data.uv_layers.new(); 
    for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))): u.data[i].uv=q
    return o
def tuft(pal,w=16,h=14,n=12,fl=None):
    a=np.zeros((h,w,4)); P=hx(*pal)
    for _ in range(n):
        x=rng.uniform(w*.25,w*.75); dx=(x-w/2)/w*rng.uniform(.4,1.6); c=P[rng.integers(len(P))]; H=int(rng.uniform(.45,1)*h)
        for y in range(H):
            X=int(x+dx*y*.8)
            if 0<=X<w: a[h-1-y,X]=(*(c*(.65+.5*y/h)),1)
        if fl and rng.random()<.3 and 1<=X<w-1: f=hx(*fl)[rng.integers(len(fl))]; a[h-H,X-1:X+2]=(*f,1); a[max(0,h-H-1):h-H+2,X]=(*f,1)
    return a
def tree(pal,w=72,h=96):
    """木の札絵。葉は丸いかたまりの重なり"""
    a=np.zeros((h,w,4)); tr=hx('4a3628','5c4432','38281f')
    for y in range(h//2,h):
        q=3+(y-h/2)/h*6
        for x in range(int(w/2-q),int(w/2+q)): a[y,x]=(*tr[1 if x<w/2-q*.3 else 0 if x<w/2+q*.3 else 2],1)
    P=hx(*pal); B=sorted([(w/2+rng.normal()*w*.2,max(h*.2,h*.38+rng.normal()*h*.12),rng.uniform(9,15)) for _ in range(17)],key=lambda b:-b[1])
    for cx,cy,r in B:
        for y in range(int(cy-r),int(cy+r)):
            for x in range(int(cx-r),int(cx+r)):
                d=math.hypot(x-cx,y-cy)/r
                if 0<=x<w and 0<=y<h and d+rng.random()*.16<1:
                    l=(-(x-cx)*.5-(y-cy))/r+rng.normal()*.18; a[y,x]=(*P[min(len(P)-1,max(0,int((1-l)/2*len(P))))],1)
    return a
def area(c,e,s,d=(0,0,-1),col=(1,1,1),t='AREA'):
    l=bpy.data.lights.new('l',t); l.energy=e; l.color=col
    if t=='AREA': l.size=s
    else: l.shadow_soft_size=s
    o=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(o); o.location=c; o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
def sun(d,e,c,a=.03):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=c; l.angle=a; o=bpy.data.objects.new('s',l); bpy.context.collection.objects.link(o); o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
def cam(loc,at,lens,focus,f,name,w,h,spp,transp=False):
    s=bpy.context.scene; c=bpy.data.cameras.new('c'); c.lens=lens; c.dof.use_dof=True; c.dof.focus_distance=(Vector(focus)-Vector(loc)).length; c.dof.aperture_fstop=f; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); s.camera=o
    s.render.film_transparent=transp; s.render.resolution_x=w; s.render.resolution_y=h; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.max_bounces=5; s.cycles.transparent_max_bounces=24; s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - Medium High Contrast'
    except Exception: pass
    s.render.filepath=f'{OUT}/{name}.png'; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA' if transp else 'RGB'
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update()
    return lambda p:tuple(round(float(x),3) for x in wv(s,o,Vector(p)))[:2]
def world(c,e):
    b=next(n for n in bpy.context.scene.world.node_tree.nodes if n.type=='BACKGROUND'); b.inputs[0].default_value=(*c,1); b.inputs[1].default_value=e
def go(): bpy.ops.render.render(write_still=True)
Q=float(sys.argv[2]) if len(sys.argv)>2 else 1
def mist(c,s,d,col):
    m=bpy.data.materials.new('fog'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); v=nt.nodes.new('ShaderNodeVolumeScatter'); v.inputs['Density'].default_value=d; v.inputs['Color'].default_value=(*col,1); v.inputs['Anisotropy'].default_value=.4; nt.links.new(v.outputs[0],o.inputs['Volume']); box(m,c,s)
def field():
    reset(); G=['4f7f3c','5d9044','436f36','6fa04c','3a6232']; grass=tmat(noisy(G,64,64),'g'); path=tmat(bricks(['8d8a80','9c978a','7b7a74','868a86'],'4f5f3c',64,64,16,16,34),'p'); stone=tmat(bricks(['7e858c','8c9196','6d747c','757f82'],'3c4440',64,64,16,8,26),'s'); dirt=tmat(noisy(['5a4634','66503a','4c3b2d'],64,64),'d')
    # 地面はひと目ずつの段。中央は石畳の輪
    for x in range(-26,27):
        for y in range(-7,26):
            r=math.hypot(x*.78,(y-2.2)*1.0); h=noise.noise(Vector((x*.21,y*.21,3)))*.9+max(0,(y-9)*.28)+max(0,abs(x)-10)*.18; h=round(h*2)/2*.5
            if r<5.6: h=0; m=path if r<4.9+rng.random()*.9 else grass
            elif r<8: h=min(h,.25) if h>0 else 0; m=grass
            else: m=grass
            box(m,(x,y,h-1),(1,1,2))
    # 崩れた門と立石の輪
    for x,y,h,ro in((-7.2,7.6,4.4,.05),(-4.4,9.4,5.2,-.04),(4.6,9.4,5.6,.03),(7.5,7.4,4.2,-.07),(-9.3,4.4,3.2,.1),(9.6,4.2,3.0,-.1)):
        rock(stone,(x,y,h/2-.1),(1.3,.95,h),int(h*10),(0,ro,rng.uniform(-.3,.3)),.09,4)
    rock(stone,(.1,9.5,5.6),(11,1.1,.95),77,(0,.012,0),.05,5)
    for x in range(-3,4): box(stone,(x*1.02,12.5,.55+.3*(3-abs(x))*.4),(1,1,1.5+.5*(3-abs(x))))
    for i in range(26): a=rng.uniform(0,2*pi); r=rng.uniform(5.7,8.5); q=rng.uniform(.25,.7); rock(stone,(r*cos(a)*1.2,2.2+r*sin(a)*.95,q*.3),(q*1.3,q,q),i,(0,0,a),.12,2)
    lf=[tmat(tree(p),f't{i}',alpha=True,proj='UV') for i,p in enumerate((['a8c85a','7fa848','5c8a3e','41693a','2f5034'],['d8c060','b8a048','8a8a3e','5e6c38','40502f'],['8fc07a','649a5e','47784e','335a44','274438']))]
    for i in range(46):
        x=rng.uniform(-24,24); y=rng.uniform(13,24); card(lf[i%3],(x,y,max(0,(y-9)*.14)),7,9.3,rng.uniform(-.2,.2))
    for x,y,k in((-12,7,1),(12.4,7.5,0),(-14,3.5,0),(14.5,3,2)): card(lf[k],(x,y,.1),7.4,9.8)
    tf=[tmat(tuft(['6fa548','86bd55','548a3c','a0cc62'],fl=f),f'f{i}',alpha=True,proj='UV') for i,f in enumerate((None,None,['f4f0e0','ffd86a'],['c9a0e8','f4f0e0']))]
    for i in range(620):
        x=rng.uniform(-15,15); y=rng.uniform(-6,13); 
        if math.hypot(x*.78,y-2.2)<4.9: continue
        h=noise.noise(Vector((round(x)*.21,round(y)*.21,3)))*.9+max(0,(round(y)-9)*.28)+max(0,abs(round(x))-10)*.18; h=round(h*2)/2*.5
        if math.hypot(round(x)*.78,round(y)-2.2)<8: h=min(h,.25) if h>0 else 0
        if math.hypot(round(x)*.78,round(y)-2.2)<5.6: h=0
        card(tf[i%4],(x,y,h-.03),.95,.85,rng.uniform(-.5,.5))
    ru=mat('ffc24a',9)
    for x,y in((-4.4,8.85),(4.6,8.85)): tube(ru,[(x+.3*(1-t*.88)*cos(t*11),y,2.9+.3*(1-t*.88)*sin(t*11)) for t in[i/40 for i in range(41)]],.05,6)
    world((.13,.2,.4),.75); sun((.72,.42,-.5),6.2,(1,.66,.34)); area((0,16,9),1500,9,(0,-.5,-1),(.55,.75,1)); mist((0,17,10),(90,24,40),.012,(.8,.88,1))
    w=cam((0,-15.5,7.6),(0,3.2,2.1),44,(0,1.5,1),.055,'field',int(1280*Q),int(1120*Q),int(70*Q)+8); print('PT',dict(hero=w((-3.1,.6,0)),boss=w((2.9,2.6,0)),hero2=w((-2.1,.6,0)))); go()
def hall():
    reset(); wall=tmat(bricks(['7a746c','8a8378','6c675f','80786a'],'3f3a36',64,64,16,8),'w'); fl=tmat(planks(['6a4a32','7a563a','5c402c','70503a']),'fl'); wd=tmat(planks(['5a3c28','6a4830','4c3222'],pw=16),'wd',1); red=mat('8c2f34'); grn=mat('2f6650'); gd=mat('d9b04a',.3,.4,.5)
    box(fl,(0,2,-.5),(26,18,1)); box(wall,(0,9,7),(26,1,16)); box(wall,(-11,2,4),(1,18,16)); box(wall,(11,2,4),(1,18,16))
    for x in(-8.5,-3.2,3.2,8.5): box(wd,(x,8.3,4),(.55,.55,9)); 
    box(wd,(0,8.2,6.5),(22,.6,.6)); box(wd,(0,5.5,8),(22,.7,.7))
    for x in(-8.5,-3.2,3.2,8.5): box(wd,(x,5,7.3),(.5,8,.5))
    # 炉
    box(wall,(0,8,1.6),(4.6,1.8,3.6)); box(mat('1c1412'),(0,7.15,1.15),(2.7,.3,2.2)); box(wd,(0,7.3,3.5),(5,2.1,.35)); box(wall,(0,8.2,6),(3,1.4,12))
    for i in range(5): tube(mat('4a3020'),[(-.8+i*.3,6.95,.25+.1*(i%2)),(-.3+i*.3,6.9,.4)],.13,8)
    for i in range(9): x=rng.uniform(-.8,.8); h=rng.uniform(.4,1.3)*(1-abs(x)*.6); tube(mat(('ffb040','ff7a2a','ffe08a')[i%3],9),[(x,6.9,.35),(x+.05,6.9,.35+h*.6),(x,6.9,.35+h)],[.17,.12,.01],6)
    # 旗(三つの渦)
    for x in(-5.85,5.85):
        box(grn,(x,8.4,5),(1.5,.06,2.5)); box(gd,(x,8.36,3.72),(1.5,.06,.12)); box(gd,(x,8.36,6.3),(1.7,.1,.12))
        for k in range(3): a=pi/2+k*2*pi/3; tube(gd,[(x+.27*cos(a)+.25*(1-t*.9)*cos(a+pi+t*9),8.33,5+.27*sin(a)+.25*(1-t*.9)*sin(a+pi+t*9)) for t in[i/30 for i in range(31)]],.04,6)
    # 武器屋(左) 台、剣、盾
    box(wd,(-5.9,3.6,.55),(4.6,1.1,1.1)); box(mat('7a3034'),(-5.9,3.6,1.13),(4.7,1.2,.08))
    for i in range(4):
        x=-7.6+i*.95; tube(mat('c4ccd6',.1,.3,.5),[(x,8.25,3.1),(x,8.25,1.5),(x,8.25,1.3)],[.1,.1,.01],8,.4); tube(gd,[(x-.25,8.2,3.12),(x+.25,8.2,3.12)],.06); tube(mat('3a2418'),[(x,8.2,3.1),(x,8.2,3.55)],.05)
    for x,c in((-7.2,'2f5a6a'),(-4.7,'8c2f34')): tube(gd,[(x,3.0,.55),(x,2.94,.55)],[.45,.45],20); tube(mat(c),[(x,2.95,.55),(x,2.88,.55)],[.36,.36],20)
    box(mat('5a6068',0,.5,.5),(-4.6,3.5,1.4),(.9,.4,.35)); tube(mat('c4ccd6',.1,.3,.5),[(-7.9,3.4,1.25),(-6.9,3.3,1.25)],[.08,.03],8)
    # 薬屋(右)
    box(wd,(5.9,3.6,.55),(4.6,1.1,1.1)); box(mat('4a3a68'),(5.9,3.6,1.13),(4.7,1.2,.08))
    for z in(1.5,2.5,3.5):
        box(wd,(6.6,8.1,z),(3.6,.7,.12))
        for i in range(9): x=5+i*.4; c=('57c07a','e0574a','5aa0e0','e8c050','b070d8')[rng.integers(5)]; r=rng.uniform(.11,.17); ell(mat(c,.8,.3),(x,7.95,z+.06+r),r); tube(mat('cfe0e0',.2),[(x,7.95,z+r*2),(x,7.95,z+r*2+.16)],.05,6)
    for x,c in((4.5,'57c07a'),(5.0,'e0574a'),(7.3,'5aa0e0')): ell(mat(c,1,.3),(x,3.4,1.38),.2); tube(mat('cfe0e0',.2),[(x,3.4,1.55),(x,3.4,1.78)],.07,8)
    for i in range(6): card(tmat(tuft(['6fa548','86bd55','548a3c']),f'h{i}',alpha=True,proj='UV'),(5+i*.6,7.7,5.6),.7,-1)
    # 依頼板と受付
    box(wd,(0,4.6,.6),(3.6,1,1.2)); box(mat('2f5d4c'),(0,4.6,1.23),(3.7,1.1,.08)); box(wd,(-2.9+.0,6.9,1.9),(.0,.0,.0))
    box(wd,(3.05,6.6,2.0),(2.1,.15,1.6)); 
    for x,z,t in((2.5,2.3,.1),(3.2,2.4,-.08),(3.65,1.8,.06),(2.6,1.65,-.1),(3.15,1.7,.05)): box(mat(('e8dcb8','f2e8cc')[int(x*10)%2]),(x,6.5,z),(.45,.03,.55),Matrix.Rotation(t,3,'Y'))
    for s in(2.1,4.0): tube(wd,[(s,6.6,0),(s,6.6,2.9)],.08,8)
    # 敷物、卓、樽
    box(red,(0,0,.02),(4.6,7.4,.04)); box(gd,(0,0,.012),(5,7.8,.04)); box(red,(0,0,.03),(4.2,7,.04))
    for x,y in((-8.6,-1.6),(8.7,-1.2)):
        tube(wd,[(x,y,0),(x,y,.95)],.2,10); tube(wd,[(x,y,.95),(x,y,1.1)],[1.25,1.25],20); tube(mat('c98a3a'),[(x-.3,y-.2,1.1),(x-.3,y-.2,1.45)],.15,10); ell(mat('ffd070',14),(x+.35,y+.1,1.5),.09); tube(mat('f0e6cc'),[(x+.35,y+.1,1.1),(x+.35,y+.1,1.42)],.08,8)
        for a in(.6,2.4,4.2): tube(wd,[(x+1.7*cos(a),y+1.5*sin(a),0),(x+1.7*cos(a),y+1.5*sin(a),.6)],[.28,.34],10)
    for x,y in((9.6,6.8),(9.9,5.5),(-9.8,6.9)): tube(wd,[(x,y,0),(x,y,.7),(x,y,1.4)],[.5,.62,.5],14); tube(mat('5a6068',0,.4,.6),[(x,y,.3),(x,y,.42)],.6,14); tube(mat('5a6068',0,.4,.6),[(x,y,1),(x,y,1.12)],.6,14)
    for x,y,z in((-5.9,4.6,4.9),(5.9,4.6,4.9),(0,3.6,5.6),(-3.2,7.9,4),(3.2,7.9,4)):
        ell(mat('ffc870',13),(x,y,z),.2); tube(mat('3a3230'),[(x,y,z+.25),(x,y,z+.35)],[.3,.1],8); tube(mat('3a3230'),[(x,y,z+.3),(x,y,8)],.025,6); area((x,y-.3,z-.2),230,.3,col=(1,.7,.38),t='POINT')
    area((0,5.8,1.4),520,.6,col=(1,.5,.2),t='POINT'); area((-9,-5,9),620,3,(.6,.6,-1),(.45,.62,1)); area((0,-7,7),330,5,(0,.7,-.6),(1,.85,.7)); world((.16,.17,.25),.9)
    w=cam((0,-15.5,7.4),(0,3.6,2.25),40,(0,3.6,1.2),.06,'hall',int(1280*Q),int(1120*Q),int(70*Q)+8); print('PT',dict(guide=w((0,5.4,0)),guidetop=w((0,4.05,1.27)),smith=w((-5.9,4.5,0)),smithtop=w((-5.9,3,1.17)),herb=w((5.9,4.5,0)),herbtop=w((5.9,3,1.17)),hero=w((0,-.6,0)),fire=w((0,6.9,.8)),board=w((3.05,6.5,2))))
    go()
if __name__=='__main__': {'field':field,'hall':hall}[sys.argv[1]]()
