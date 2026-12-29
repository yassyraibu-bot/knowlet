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
# ---- 名所（M番号）。見下ろした絵(仰角50)だけを使う。1 噴水 2 時計塔 3 橋 4 図書館 5 観覧車 6 城 7 灯台 ----
water=P('4db4ea',.12); deep=P('2f93d4',.2); foam=P('f4fbff',.5,0,.25); stone=P('e9e2d6',.85); stone2=P('cfc6b8',.9); red=P('e4483f',.6); blue=P('2f6bff',.5); teal=P('1fa39a',.5); rock=P('9aa0a8',.95); violet=P('7d52f0',.5)
def tree(x,y,s=1): cyl(x,y,0,.022*s,.1*s,wood); cyl(x,y,.08*s,.12*s,.24*s,green,.0); cyl(x,y,.2*s,.09*s,.2*s,green,.0)
def plot(m=None): box(0,0,-.07,1.8,1.8,.07,m or grass)
def post(x,y,h=.3):
    cyl(x,y,0,.014,h,conc); ball(x,y,h+.02,.035,bulb)
    if LIGHT: lamp((x,y,h+.1),1.6)
def cone(x,y,z,s,h,m): cyl(x,y,z,s,h,m,0,24); ball(x,y,z+h,.03,gold)
def mark(n):
    glow(1.5)
    if n==1:
        plot(); box(0,0,0,1.5,1.5,.02,path); cyl(0,0,.02,.62,.13,stone,n=40); cyl(0,0,.151,.54,.004,water,n=40); cyl(0,0,.15,.09,.34,stone,.06,20); lathe(.42,[(.06,0),(.30,.10),(.33,.13)],stone); cyl(0,0,.552,.29,.004,water,n=40)
        cyl(0,0,.55,.05,.22,stone,.035,16); lathe(.74,[(.03,0),(.15,.06),(.17,.085)],stone); cyl(0,0,.826,.14,.004,water,n=30); cyl(0,0,.82,.05,.42,foam,.012,12); ball(0,0,1.25,.035,foam)
        for i in range(8):   # 水の弧
            a=2*math.pi*i/8
            for R0,R1,z0,z1,hh in((.05,.24,1.15,.56,.10),(.28,.47,.55,.16,.12)):
                for k in range(9): q=k/8; R=R0+(R1-R0)*q; ball(R*math.cos(a),R*math.sin(a),z0+(z1-z0)*q*q+hh*4*q*(1-q)*.5,.020,foam)
        for x,y in((.76,-.76),(-.76,-.76),(.76,.76),(-.76,.76)): tree(x,y,.75)
        for x,y in((.70,0),(0,-.70)): post(x,y,.26)
        if LIGHT: lamp((.35,-.35,.35),5); lamp((0,0,1.0),3)
    elif n==2:
        plot(); box(0,0,0,1.1,1.1,.06,stone2); box(0,0,.06,.74,.74,.30,stone); box(0,0,.36,.82,.82,.05,trim); g=.28; box(0,0,.41,2*g,2*g,.92,wall)
        for s2 in(0,1):
            F=(lambda u,v,t:(g+t,u,v)) if s2 else (lambda u,v,t:(u,-g-t,v)); G=(lambda u,v,t:(.37+t,u,v)) if s2 else (lambda u,v,t:(u,-.37-t,v))
            pane(G,0,.06,.20,.25,-.02,.012,wood,True)
            for v in(.47,.70): 
                for u in(-.11,.11): pane(F,u,v,.09,.17,-.02,.008,lit,True)
        g2=.34; box(0,0,1.0,2*g2,2*g2,.05,trim); box(0,0,1.05,2*g2-.05,2*g2-.05,.50,wall5); box(0,0,1.55,2*g2+.06,2*g2+.06,.05,trim); frus(1.60,.50,g2+.01,.015,P('2fb4e6',.4)); finial(2.08,.10)
        for s2 in(0,1):
            F=(lambda u,v,t:(g2-.025+t,u,v)) if s2 else (lambda u,v,t:(u,-g2+.025-t,v)); c0=1.30
            for rad,t0,t1,mm in((.225,-.02,.012,gold),(.19,-.02,.02,lit if LIGHT else P('fffdf4',.5))):
                p=[(rad*math.cos(2*math.pi*i/32),c0+rad*math.sin(2*math.pi*i/32)) for i in range(32)]
                add([F(u,v,t0) for u,v in p]+[F(u,v,t1) for u,v in p],[tuple(range(32)),tuple(range(32,64))]+[(i,(i+1)%32,32+(i+1)%32,32+i) for i in range(32)],mm)
            bar(F(0,c0,.03),F(0,c0+.14,.03),.028,glass); bar(F(0,c0,.03),F(.10,c0+.05,.03),.032,glass)
        for x,y in((.76,-.76),(-.76,-.76),(.76,.76)): tree(x,y,.9)
        for x,y in((.64,-.3),(.3,-.64)): post(x,y)
        if LIGHT: lamp((.6,-.6,.5),4); lamp((.6,-.6,1.4),3)
    elif n==3:
        box(0,0,-.07,1.48,1.8,.07,water); box(-.82,0,-.07,.16,1.8,.12,grass); box(.82,0,-.07,.16,1.8,.12,grass)
        N=24; W=.21; zt=lambda x:.13+.30*(1-(x/.86)**2)   # 太鼓橋
        def zb(x):
            for c0 in(-.38,.38):
                if abs(x-c0)<.29: return max(0,.30*math.sqrt(1-((x-c0)/.29)**2)*.86)
            return -.06
        xs=sorted(set([-.86+1.72*i/64 for i in range(65)]))
        for i in range(64):
            a,b=xs[i],xs[i+1]; z1,z2,q1,q2=zt(a),zt(b),min(zb(a),zt(a)-.05),min(zb(b),zt(b)-.05)
            add([(a,-W,q1),(b,-W,q2),(b,W,q2),(a,W,q1),(a,-W,z1),(b,-W,z2),(b,W,z2),(a,W,z1)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(0,1,2,3)],stone)
            for sy in(-1,1): add([(a,sy*W-.02,z1),(b,sy*W-.02,z2),(b,sy*W+.02,z2),(a,sy*W+.02,z1),(a,sy*W-.02,z1+.10),(b,sy*W-.02,z2+.10),(b,sy*W+.02,z2+.10),(a,sy*W+.02,z1+.10)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],red)
            add([(a,-W+.03,z1+.004),(b,-W+.03,z2+.004),(b,W-.03,z2+.004),(a,W-.03,z1+.004)],[(0,1,2,3)],path)
        for x in(-.8,-.4,0,.4,.8):
            for y in(-W,W):
                z=zt(x); box(x,y,z,.07,.07,.16,trim); cyl(x,y,z+.16,.012,.12,conc); ball(x,y,z+.30,.036,bulb)
                if LIGHT: lamp((x,y,z+.38),1.1)
        for x,y in((-.8,-.6),(-.8,.62),(.8,.6),(.8,-.62)): cyl(x,y,.05,.02,.08,wood); cyl(x,y,.1,.10,.26,green,0)
        box(.18,-.62,.01,.30,.13,.05,wood); add([(.10,-.62,.06),(.27,-.62,.06),(.27,-.62,.34)],[(0,1,2)],foam)   # 小舟
    elif n==4:
        plot(); box(0,0,0,1.56,1.56,.04,path)
        for i in range(3): box(0,-.02+.02*i,.04+.05*i,1.40-.06*i,1.30-.10*i,.05,stone2)
        box(0,.10,.19,1.16,.86,.62,wall); box(0,.0,.81,1.30,1.12,.06,trim)
        F=lambda u,v,t:(.58+t,u+.10,v)
        for i in range(4): pane(F,-.30+.2*i,.30,.13,.40,-.02,.006,lit,True); 
        G=lambda u,v,t:(u,-.33-t,v)
        pane(G,0,.19,.22,.46,-.02,.01,wood,True)
        for u in(-.40,-.21,.21,.40): pane(G,u,.30,.10,.36,-.02,.006,lit,True)
        for i in range(6): x=-.52+1.04*i/5; cyl(x,-.47,.19,.045,.62,trim,n=16); box(x,-.47,.19,.12,.12,.04,trim); box(x,-.47,.77,.12,.12,.04,trim)
        add([(-.65,-.56,.87),(.65,-.56,.87),(0,-.56,1.10),(-.65,.56,.87),(.65,.56,.87),(0,.56,1.10)],[(0,1,2),(3,4,5),(1,4,5,2),(0,2,5,3),(0,1,4,3)],teal)
        cyl(0,-.575,.965,.0,.0,gold); cyl(0,.12,.92,.30,.24,wall,n=32); cyl(0,.12,1.15,.33,.035,trim,n=32); 
        for i in range(10): a=2*math.pi*(i+.5)/10; cyl(.295*math.cos(a),.12+.295*math.sin(a),1.0,.04,.12,lit,n=10)
        k=len(OBJ); lathe(1.185,[(.31*math.cos(x),.30*math.sin(x)) for x in[math.pi/2*i/12*.95 for i in range(13)]],teal); finial(1.48,.16)
        for q in OBJ[k:]: q.location.y+=.12
        for x in(-.3,.3): tree(x*2.5,-.78,.7)
        for x in(-.3,.3): post(x,-.78,.24)
        if LIGHT: lamp((0,-.62,.5),5); lamp((.85,.1,.6),4); lamp((.4,-.4,1.35),3)
    elif n==5:
        plot(); cyl(0,0,0,.72,.02,path,n=40); box(0,0,.02,.62,.5,.08,stone2)
        e1=Vector((1,1,0)).normalized(); n1=Vector((1,-1,0)).normalized(); R=.78; C=Vector((0,0,1.12))
        pt=lambda a,rr,o=0: tuple(C+e1*(rr*math.cos(a))+Vector((0,0,rr*math.sin(a)))+n1*o)
        for o in(-.10,.10):
            M=48
            for i in range(M): bar(pt(2*math.pi*i/M,R,o),pt(2*math.pi*(i+1.05)/M,R,o),.035,frame)
            for i in range(M): bar(pt(2*math.pi*i/M,R*.62,o),pt(2*math.pi*(i+1.05)/M,R*.62,o),.018,frame)
            for i in range(12): bar(pt(2*math.pi*i/12,.05,o),pt(2*math.pi*i/12,R,o),.018,frame)
        for o in(-.20,.20):
            for s in(-1,1): bar(tuple(Vector(pt(0,0,o))),tuple(e1*(s*.42)+n1*(o*1.6)+Vector((0,0,.05))),.055,blue)
        bar(pt(0,0,-.24),pt(0,0,.24),.12,gold)
        cs=[red,yel,teal,blue,pink,violet]
        for i in range(12):
            a=2*math.pi*(i+.5)/12; p=pt(a,R); bar(pt(a,R,-.11),pt(a,R,.11),.02,conc); cyl(p[0],p[1],p[2]-.17,.085,.10,cs[i%6],n=14); cyl(p[0],p[1],p[2]-.07,.078,.05,lit if LIGHT else foam,n=14); cyl(p[0],p[1],p[2]-.02,.09,.05,cs[i%6],.02,14)
        if LIGHT:
            for i in range(24): ball(*pt(2*math.pi*i/24,R,.13),.024,bulb)
            for i in range(6): lamp(pt(2*math.pi*i/6,R*.7,.4),1.6)
        for x,y in((.78,-.2),(.2,-.78),(-.78,-.62),(.62,.78)): tree(x,y,.75)
        post(.55,-.55,.26)
    elif n==6:
        plot(); box(0,0,0,1.56,1.56,.03,path); rf=P('ffb51f',.3,.5 if not LIGHT else 0)
        for x,y,sx,sy in((0,-.56,1.12,.12),(.56,0,.12,1.12),(0,.56,1.12,.12),(-.56,0,.12,1.12)):
            box(x,y,.03,sx,sy,.40,wall)
            for i in range(7): q=-.48+.16*i; box(x+(q if sx>sy else 0),y+(q if sy>sx else 0),.43,.08 if sx>sy else .12,.08 if sy>sx else .12,.07,wall)
        for x,y in((-.56,.56),(.56,.56),(-.56,-.56),(.56,-.56)):
            cyl(x,y,.03,.17,.62,wall5,n=24); cyl(x,y,.65,.20,.05,trim,n=24); cone(x,y,.70,.21,.36,rf); 
            for a in(-math.pi/2,0): cyl(x+.155*math.cos(a),y+.155*math.sin(a),.36,.035,.13,lit,n=8)
        box(0,0,.03,.66,.66,.90,wall5); box(0,0,.93,.74,.74,.05,trim)
        for s2 in(0,1):
            F=(lambda u,v,t:(.33+t,u,v)) if s2 else (lambda u,v,t:(u,-.33-t,v)); G=(lambda u,v,t:(.62+t,u,v)) if s2 else (lambda u,v,t:(u,-.62-t,v))
            for u in(-.18,0,.18): pane(F,u,.62,.10,.22,-.02,.008,lit,True)
            pane(G,0,.03,.24,.32,-.02,.012,wood,True)
        for x,y in((-.28,.28),(.28,.28),(-.28,-.28),(.28,-.28)): cyl(x,y,.98,.10,.22,wall5,n=18); cone(x,y,1.20,.13,.30,rf)
        cyl(0,0,.98,.22,.56,wall5,n=28); cyl(0,0,1.54,.26,.05,trim,n=28); cyl(0,0,1.59,.27,.50,rf,0,28)
        for i in range(8): a=2*math.pi*(i+.5)/8; cyl(.205*math.cos(a),.205*math.sin(a),1.26,.04,.16,lit,n=10)
        ball(0,0,2.10,.045,bulb if LIGHT else gold)
        for x,y in((.82,-.82),(-.82,-.82),(.82,.82)): tree(x,y,.7)
        if LIGHT: lamp((.9,-.9,.4),8); lamp((.5,-.5,1.3),6); lamp((.2,-.75,.5),2); lamp((.75,-.2,.5),2)
    else:
        plot(water); import random; rd=random.Random(5)
        cyl(0,0,-.05,.66,.13,rock,.54,14); cyl(0,0,.08,.50,.05,grass,.46,20)
        for i in range(16): a=2*math.pi*i/16+rd.random()*.2; q=.62+rd.random()*.08; ball(q*math.cos(a),q*math.sin(a),.0,.07+rd.random()*.06,rock)
        z=.13; hs=.27; rr=lambda t:.27-.11*t
        for i in range(5): cyl(0,0,z+hs*i,rr(i/5),hs,red if i%2==0 else foam,rr((i+1)/5),32)
        t=z+hs*5; cyl(0,0,t,.24,.05,trim,n=32)
        for i in range(14): a=2*math.pi*i/14; bar((.225*math.cos(a),.225*math.sin(a),t+.05),(.225*math.cos(a),.225*math.sin(a),t+.15),.012,conc)
        cyl(0,0,t+.05,.125,.20,bulb if LIGHT else yel,n=20)
        for i in range(8): a=2*math.pi*i/8; bar((.13*math.cos(a),.13*math.sin(a),t+.05),(.13*math.cos(a),.13*math.sin(a),t+.25),.018,frame)
        cyl(0,0,t+.25,.18,.18,red,.02,28); ball(0,0,t+.46,.035,gold)
        for a in(-math.pi/2,0): cyl(.215*math.cos(a),.215*math.sin(a),.62,.035,.12,lit,n=8)
        box(.34,-.10,.12,.24,.22,.18,wall); add([(.20,-.23,.30),(.48,-.23,.30),(.48,.03,.30),(.20,.03,.30),(.34,-.23,.42),(.34,.03,.42)],[(0,1,4),(2,3,5),(1,2,5,4),(3,0,4,5),(0,1,2,3)],blue); box(.461,-.10,.17,.01,.09,.08,lit)
        if LIGHT: lamp((.4,-.4,t+.2),8); lamp((.55,-.4,.45),3)

J={f'F{l}{k}':(floor_,l,k) for l in range(1,6) for k in(1,2,3)}; J.update({f'R{l}{s}':(roof,l,s) for l in range(1,6) for s in(1,2,3,4)}); J['B']=(base,); J['K']=(crane,)
if ELEV==50: J.update({f'M{i}':(mark,i) for i in range(1,8)})
for n,(f,*a) in J.items():
    if LIGHT and (n[:2] in('F1','F2') or n=='K'): continue
    if ONLY and not n.startswith(tuple(ONLY.split(','))): continue
    f(*a); r.filepath=f'{OUT}/{n}.png'; bpy.ops.render.render(write_still=True)
    for o in OBJ: bpy.data.objects.remove(o)
    OBJ.clear()
    for o in LMP: bpy.data.objects.remove(o)
    LMP.clear()
