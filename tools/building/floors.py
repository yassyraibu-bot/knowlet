"""建物の1階分を描く。使い方: python floors.py 出力先 サンプル数 仰角 day|light [名前の頭文字]
light は明かりだけの絵（昼の絵を暗くした上に足して夜景にする）。階の高さは造り(むずかしさ)で変わる
F段階造り=1階分  R色形=屋根  B=土台  K=クレーン。どれも同じ枠(横2.6)で、床の中心が枠の真ん中・下から30%（仰角50は40%）の位置に来る"""
import bpy,sys,os,math
from mathutils import Vector
OUT,SPP=sys.argv[1],int(sys.argv[2]); ELEV,LIGHT=float(sys.argv[3]),sys.argv[4]=='light'; ONLY=sys.argv[5] if len(sys.argv)>5 else ''
os.makedirs(OUT,exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; r.film_transparent=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.resolution_x=r.resolution_y=620 if ELEV==30 else 420; r.threads_mode='FIXED'; r.threads=1
cy=sc.cycles; cy.samples=SPP; cy.use_denoising=True; sc.view_settings.view_transform='Standard'
lin=lambda h:tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))
def P(col,rough=.6,metal=0,emit=0):
    m=bpy.data.materials.new('p'); m.use_nodes=True; b=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]; c=(*lin(col),1)
    b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=emit
    return m
OBJ=[]
def add(v,f,m,smooth=False):
    import bmesh
    me=bpy.data.meshes.new('m'); me.from_pydata(v,[],f); b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free(); me.materials.append(m)
    for p in me.polygons: p.use_smooth=smooth
    o=bpy.data.objects.new('o',me); sc.collection.objects.link(o); OBJ.append(o); return o
def box(x,y,z,sx,sy,sz,m):
    v=[(x+i*sx/2,y+j*sy/2,z+k*sz) for k in(0,1) for j in(-1,1) for i in(-1,1)]; return add(v,[(0,1,3,2),(4,5,7,6),(0,1,5,4),(2,3,7,6),(0,2,6,4),(1,3,7,5)],m)
def cyl(x,y,z,s,h,m,s2=None,n=16):
    s2=s if s2 is None else s2; v=[(x+q*math.cos(2*math.pi*i/n),y+q*math.sin(2*math.pi*i/n),zz) for q,zz in((s,z),(max(s2,1e-4),z+h)) for i in range(n)]
    return add(v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n)),tuple(range(n,2*n))],m)
def bar(a,b,w,m):
    a,b=Vector(a),Vector(b); d=b-a; q=d.to_track_quat('Z','Y'); v=[a+q@Vector((i*w/2,j*w/2,k*d.length)) for k in(0,1) for j in(-1,1) for i in(-1,1)]; return add([tuple(p) for p in v],[(0,1,3,2),(4,5,7,6),(0,1,5,4),(2,3,7,6),(0,2,6,4),(1,3,7,5)],m)
def ball(x,y,z,s,m):
    import bmesh
    b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=2,radius=s); me=bpy.data.meshes.new('s'); b.to_mesh(me); b.free(); me.materials.append(m); o=bpy.data.objects.new('o',me); o.location=(x,y,z); sc.collection.objects.link(o); OBJ.append(o)
def light(loc,e,size,col): 
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=Vector(loc).to_track_quat('Z','Y').to_euler()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=[n for n in w.node_tree.nodes if n.type=='BACKGROUND'][0]; b.inputs[0].default_value=(.80,.88,1,1); b.inputs[1].default_value=0 if LIGHT else .5
if not LIGHT: light((7,-6,9),760,3,(1,.93,.82)); light((-3,-10,5),190,5,(.8,.88,1))
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=2.6; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o
e,a=math.radians(ELEV),math.radians(-45); d=Vector((math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e))); up=Vector((-math.sin(e)*math.cos(a),-math.sin(e)*math.sin(a),math.cos(e)))
o.location=d*20+up*((.2 if ELEV==30 else .1)*2.6); o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
S=.68; H0=.338/math.cos(math.radians(30)); HK={1:1,2:1.35,3:1.7}; H=H0   # S=一辺の半分、H=1階の高さ
wall=P('f0d9b5',.8); wall5=P('fbeccb',.7); trim=P('fdf6ea',.6); conc=P('b9c0cc',.9); steel=P('e08a3c',.6); glass=P('43577f',.15); lit=P('ffa02c',.5,0,.8); bulb=P('ffe2a0',.4,0,6 if LIGHT else 1); frame=P('ffffff',.6); gold=P('ffbe3a',.6,.2) if LIGHT else P('ffbe3a',.25,1); green=P('35a04f',.9); pink=P('ff6b93',.7); yel=P('ffd23e',.7); rail=P('ffffff',.5); awn=P('3fa7d6',.7); wood=P('8d5b3a',.7); floor=P('e4d2b4',.8); grass=P('8fcf7a',1); path=P('e9e2d2',.9)
def face(side):  # 面に貼る座標。u=横 v=高さ t=手前への出
    return (lambda u,v,t:(S+t,u,v)) if side else (lambda u,v,t:(u,-S-t,v))
def pane(F,u,v,wd,h,t0,t1,m,arch):
    pts=[(u-wd/2,v),(u+wd/2,v)]
    if arch: pts+=[(u+wd/2*math.cos(q),v+h-wd/2+wd/2*math.sin(q)) for q in[math.pi*i/10 for i in range(11)]]
    else: pts+=[(u+wd/2,v+h),(u-wd/2,v+h)]
    n=len(pts); add([F(p,q,t0) for p,q in pts]+[F(p,q,t1) for p,q in pts],[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m)
def lamp(p,e,col=(1,.72,.32)):
    l=bpy.data.lights.new('l','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=.05; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=p; LMP.append(o)
LMP=[]
def glow(s): [n for n in lit.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0].inputs['Emission Strength'].default_value=s if LIGHT else .8
def floor_(l,k):
    global H
    H=H0*HK[k]; glow({3:.8,4:1.25,5:1.7}.get(l,0))
    if LIGHT and l>=4:   # よく覚えた階ほど壁まで照らす
        for F in(face(0),face(1)):
            for u in(-.4,0,.4): lamp(F(u,.03,.22),{4:.6,5:2.4}[l]*HK[k])
    tr=gold if l==5 else trim
    if l==1:
        box(0,0,0,2*S,2*S,.045,conc); box(0,0,H-.045,2*S,2*S,.045,conc); g=[-S+.05,0,S-.05] if k==1 else [-S+.05,-S/3,S/3,S-.05]
        for x in g:
            for y in g:
                if max(abs(x),abs(y))>S-.1: box(x,y,.045,.07,.07,H-.09,steel)
        for F in(face(0),face(1)): 
            pa,pb=F(g[0],.06,-.05),F(g[1],H-.06,-.05); bar(pa,pb,.028,steel); bar(F(g[-1],.06,-.05),F(g[-2],H-.06,-.05),.028,steel)
            if k==3: bar(F(g[1],H-.06,-.05),F(g[2],.06,-.05),.028,steel)
        return
    box(0,0,.03,2*S-.04,2*S-.04,H-.06,wall5 if l==5 else wall); box(0,0,0,2*S+.03,2*S+.03,.035,tr); box(0,0,H-.05,2*S+.07,2*S+.07,.05,tr); box(0,0,H-.004,2*S-.03,2*S-.03,.008,floor)
    n={1:3,2:4,3:5}[k]; W={1:.25,2:.19,3:.15}[k]; arch=k>1
    for F in(face(0),face(1)):
        for i in range(n):
            u=-S+2*S*(i+.5)/n; pane(F,u,.075,W+.045,H-.145,-.03,.012-.02,gold if l==5 else frame,arch); pane(F,u,.09,W,H-.18,-.03,.002,lit if l>=3 else glass,arch)
            if k==1: 
                q=F(u,.09,.0); a1,a2=F(u,.09,.006),F(u,H-.09,.006); bar(a1,a2,.014,frame)
        if k==3:
            for i in range(n+1): u=-S+2*S*i/n; u=max(-S+.03,min(S-.03,u)); p=F(u,.035,.012); cyl(*p,.028,H-.085,tr,n=10)
        if l==4:
            for i in range(n):
                u=-S+2*S*(i+.5)/n
                p=F(u,.035,.055); sz=(.11,W+.05) if p[0]>S else (W+.05,.11); box(p[0],p[1],.03,*sz,.025,rail)
                for q in range(4): z=u-W/2+W*q/3; g=F(z,.085,.085); ball(*g,.046,green)
                for q in range(3): z=u-W/2+W*(q+.5)/3; g=F(z,.115,.10); ball(*g,.030,[pink,yel,pink][q])
        if l==5:
            for i in range(n): u=-S+2*S*(i+.5)/n; ball(*F(u,H-.09,.03),.022,gold)
ROOF={1:'c9d8e6',2:'2fb4e6',3:'7d52f0',4:'ee3a5e',5:'ffb51f'}
def frus(z,h,q,q2,m):
    return add([(-q,-q,z),(q,-q,z),(q,q,z),(-q,q,z),(-q2,-q2,z+h),(q2,-q2,z+h),(q2,q2,z+h),(-q2,q2,z+h)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(0,1,2,3)],m)
def finial(z,h=.3): cyl(0,0,z,.014,h,gold,.008); ball(0,0,z+h+.03,.04,bulb if LIGHT else gold)
def lathe(z,pts,m,n=40):   # (半径,高さ) の並びを回して作る
    v=[(q*math.cos(2*math.pi*i/n),q*math.sin(2*math.pi*i/n),z+h) for q,h in pts for i in range(n)]; k=len(pts)
    add(v,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)]+[tuple(range(n)),tuple(range((k-1)*n,k*n))],m,True)
def roof(l,s):
    """l=色(段階) s=形(ジャンル) 1 寄棟 2 時計台 3 ドーム 4 とんがり"""
    glow(1.4)
    if LIGHT: lamp((.62,-.62,.95),6 if l==5 else 3); lamp((0,0,.62) if s==1 else (.45,-.45,1.1),.8)
    m=P(ROOF[l],.4,.6 if l==5 and not LIGHT else 0); q=S+.07; box(0,0,0,2*q,2*q,.05,trim); z0=.05
    if s==1:
        h=.42; frus(z0,h,q,.24,m); box(0,0,z0+h,.52,.52,.03,trim)
        for F,sx in((face(0),0),(face(1),1)):  # 屋根窓
            p=(q-.23,0) if sx else (0,-q+.23); box(p[0],p[1],z0+.06,.2,.2,.2,wall)
            if sx: box(p[0]+.1,0,z0+.1,.01,.12,.12,lit); add([(p[0]-.13,-.13,z0+.26),(p[0]+.13,-.13,z0+.26),(p[0]+.13,.13,z0+.26),(p[0]-.13,.13,z0+.26),(p[0]-.13,0,z0+.38),(p[0]+.13,0,z0+.38)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(0,1,2,3)],m)
            else: box(0,p[1]-.1,z0+.1,.12,.01,.12,lit); add([(-.13,p[1]-.13,z0+.26),(.13,p[1]-.13,z0+.26),(.13,p[1]+.13,z0+.26),(-.13,p[1]+.13,z0+.26),(0,p[1]-.13,z0+.38),(0,p[1]+.13,z0+.38)],[(0,4,5,3),(1,2,5,4),(0,1,4),(2,3,5),(0,1,2,3)],m)
        finial(z0+h+.03)
    elif s==2:
        frus(z0,.14,q,.36,m); g=.31; box(0,0,z0+.14,2*g,2*g,.56,wall); box(0,0,z0+.70,2*g+.1,2*g+.1,.045,trim); frus(z0+.745,.36,g+.07,.01,m); finial(z0+1.08,.12)
        for sd in(0,1):   # 文字盤と針
            F=(lambda u,v,t:(g+t,u,v)) if sd else (lambda u,v,t:(u,-g-t,v)); c=z0+.44
            for rad,t0,t1,mm in((.235,-.02,.012,trim),(.195,-.02,.02,lit if LIGHT else P('fffdf4',.5))):
                p=[(rad*math.cos(2*math.pi*i/32),c+rad*math.sin(2*math.pi*i/32)) for i in range(32)]
                add([F(u,v,t0) for u,v in p]+[F(u,v,t1) for u,v in p],[tuple(range(32)),tuple(range(32,64))]+[(i,(i+1)%32,32+(i+1)%32,32+i) for i in range(32)],mm)
            bar(F(0,c,.03),F(0,c+.15,.03),.028,glass); bar(F(0,c,.03),F(.10,c+.05,.03),.032,glass)
    elif s==3:
        cyl(0,0,z0,.60,.05,trim,n=40); cyl(0,0,z0+.05,.52,.17,wall,n=40); cyl(0,0,z0+.21,.57,.035,trim,n=40)
        for i in range(12): a=2*math.pi*(i+.5)/12; cyl(.515*math.cos(a),.515*math.sin(a),z0+.07,.055,.12,lit,n=10)
        lathe(z0+.245,[(.545*math.cos(x),.50*math.sin(x)) for x in[math.pi/2*i/14*.93 for i in range(15)]],m); cyl(0,0,z0+.735,.10,.10,trim,n=20); finial(z0+.83,.16)
    else:
        frus(z0,.10,q,.52,trim); frus(z0+.10,.95,.56,.012,m); finial(z0+1.03,.10)
        for x,y in((q-.1,-q+.1),(-q+.1,-q+.1),(q-.1,q-.1)): box(x,y,z0,.16,.16,.16,wall); frus_at(x,y,z0+.16,.26,.11,m)
def frus_at(x,y,z,h,q,m): add([(x-q,y-q,z),(x+q,y-q,z),(x+q,y+q,z),(x-q,y+q,z),(x,y,z+h)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(0,1,2,3)],m)
def base():
    for x,y in((.3,-.84),(.84,-.3)):
        cyl(x,y,0,.012,.2,conc); ball(x,y,.22,.03,bulb)
        if LIGHT: lamp((x,y,.3),1.2)
    box(0,0,-.07,1.8,1.8,.07,grass); box(0,-.79,-.06,.34,.2,.066,path); box(.79,0,-.06,.2,.34,.066,path)
    for x,y,s in((.8,-.8,1),(-.8,-.8,.8),(.8,.8,.8)): cyl(x,y,0,.02*s,.08*s,wood); cyl(x,y,.06*s,.1*s,.2*s,green,.0); cyl(x,y,.17*s,.075*s,.17*s,green,.0)
def crane():
    m=yel; box(-.2,.2,0,.09,.09,.62,m); box(.12,.2-.0,.6,1.1,.06,.06,m); box(-.36,.2,.52,.16,.12,.1,conc); bar((.5,.2,.6),(.5,.2,.32),.012,conc); box(.5,.2,.26,.12,.12,.07,steel); bar((-.2,.2,.86),(.6,.2,.65),.014,m); bar((-.2,.2,.86),(-.42,.2,.65),.014,m); box(-.2,.2,.62,.05,.05,.26,m)
J={f'F{l}{k}':(floor_,l,k) for l in range(1,6) for k in(1,2,3)}; J.update({f'R{l}{s}':(roof,l,s) for l in range(1,6) for s in(1,2,3,4)}); J['B']=(base,); J['K']=(crane,)
for n,(f,*a) in J.items():
    if LIGHT and (n[:2] in('F1','F2') or n=='K'): continue
    if ONLY and not n.startswith(tuple(ONLY.split(','))): continue
    f(*a); r.filepath=f'{OUT}/{n}.png'; bpy.ops.render.render(write_still=True)
    for o in OBJ: bpy.data.objects.remove(o)
    OBJ.clear()
    for o in LMP: bpy.data.objects.remove(o)
    LMP.clear()
