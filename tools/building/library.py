"""図書館の中の絵。blender -b --factory-startup --python library.py -- 素材 出力 名前 サンプル 幅
名前: hallp(縦) hallw(横) shelf0〜shelf3(本棚の正面) cov0〜cov4(本の表紙)"""
import bpy,sys,os,math,json,random
from mathutils import Vector,Matrix
from bpy_extras.object_utils import world_to_camera_view as wcv
A=sys.argv[sys.argv.index('--')+1:]; TEX,OUT,NM,SPP,WID=A[0],os.path.abspath(A[1]),A[2],int(A[3]),int(A[4]); os.makedirs(OUT,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; R=random.Random(7)
sin,cos,pi=math.sin,math.cos,math.pi
def lin(h): return tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
G={}
def face(m,p,s=False):
    v,f=G.setdefault(m,([],[])); n=len(v); v.extend(p); f.append((tuple(range(n,n+len(p))),s))
XYZ=lambda x,y,z:(x,y,z)
def hexa(m,P,a0,a1,b0,b1,c0,c1):
    p=lambda a,b,c:P(a1 if a else a0,b1 if b else b0,c1 if c else c0)
    for q in(((0,0,1),(1,0,1),(1,1,1),(0,1,1)),((0,0,0),(0,1,0),(1,1,0),(1,0,0)),((1,0,0),(1,1,0),(1,1,1),(1,0,1)),((0,0,0),(0,0,1),(0,1,1),(0,1,0)),((0,1,0),(0,1,1),(1,1,1),(1,1,0)),((0,0,0),(1,0,0),(1,0,1),(0,0,1))): face(m,[p(*k) for k in q])
def box(m,x0,x1,y0,y1,z0,z1): hexa(m,XYZ,x0,x1,y0,y1,z0,z1)
def lathe(m,x,y,pr,n=20,P=XYZ):
    for i in range(n):
        a,b=2*pi*i/n,2*pi*(i+1)/n
        for (r0,z0),(r1,z1) in zip(pr,pr[1:]): face(m,[P(x+r0*cos(a),y+r0*sin(a),z0),P(x+r0*cos(b),y+r0*sin(b),z0),P(x+r1*cos(b),y+r1*sin(b),z1),P(x+r1*cos(a),y+r1*sin(a),z1)],True)
def tube(m,pts,r,n=8):
    for a,b in zip(pts,pts[1:]):
        a,b=Vector(a),Vector(b); d=(b-a).normalized(); u=d.orthogonal().normalized(); v=d.cross(u)
        for i in range(n):
            s,t=2*pi*i/n,2*pi*(i+1)/n; q=lambda c,k:tuple(c+r*(u*cos(k)+v*sin(k))); face(m,[q(a,s),q(a,t),q(b,t),q(b,s)],True)
# ---- 棚ごとの本の色 ----
PAL=[('b_navy','b_navy','b_teal','b_cream','b_sky'),('b_green','b_green','b_olive','b_cream','b_tan'),('b_wine','b_wine','b_red','b_cream','b_tan'),('b_plum','b_plum','b_lilac','b_cream','b_tan')]
MIX=('b_wine','b_tan','b_green','b_navy','b_cream','b_brown','b_brown','b_olive')
def book(P,u,z,w,h,n1,m,lean=0,hi=False):
    """背表紙。丸みのある背、金の帯、題箋"""
    k=6 if hi else 4; dp=.2
    q=[(u+w*i/k, n1-(.35*w)*(1-sin(pi*i/k)**.8)) for i in range(k+1)]
    s=lambda uu,zz,nn:P(uu+lean*(zz-z),zz,nn)
    for (a,na),(b,nb) in zip(q,q[1:]):
        face(m,[s(a,z,na),s(b,z,nb),s(b,z+h,nb),s(a,z+h,na)],True); face(m,[s(a,z+h,na),s(b,z+h,nb),s(b,z+h,n1-.35*w-.01),s(a,z+h,n1-.35*w-.01)])
    n0=n1-.35*w; t=.004
    for a in(u,u+w-t): hexa(m,s,a,a+t,z,z+h,n0-dp,n0)
    hexa('page',s,u+t,u+w-t,z+.004,z+h-.008,n0-dp,n0-.004)
    st=R.random(); bands=((.1,.012),(.88,.012)) if st<.4 else ((.08,.008),(.11,.004),(.3,.006),(.7,.006),(.86,.004),(.9,.008)) if st<.8 else ((.18,.02),)
    if not hi and R.random()<.72: bands=()
    for zz,hh in bands:
        z0=z+h*zz; z1=z0+hh*(1.3 if hi else 1.6)
        for (a,na),(b,nb) in zip(q[(1 if hi else 0):],q[1:]): face('gilt',[s(a,z0,na+.0015),s(b,z0,nb+.0015),s(b,z1,nb+.0015),s(a,z1,na+.0015)],True)
    if w>.03 and R.random()<.55:
        z0,z1=z+h*.62,z+h*.8; mm=R.choice(('b_cream','b_wine','b_black','b_tan'))
        for (a,na),(b,nb) in list(zip(q,q[1:]))[1:-1]: face(mm,[s(a,z0,na+.002),s(b,z0,nb+.002),s(b,z1,nb+.002),s(a,z1,na+.002)],True)
def row(P,u0,u1,z,h,n1,pal,hi=False,gap=.05,sc_=1.):
    u=u0+R.uniform(0,.02)
    while u<u1-.03:
        g=R.random()
        if g<gap:
            # 横に積んだ本
            w=min(R.uniform(.17,.23),u1-u-.01)
            if w<.15: break
            zz=z
            for _ in range(R.randint(2,4)):
                t=R.uniform(.025,.045)
                if zz+t>z+h*.8: break
                hexa(R.choice(pal),P,u,u+w-R.uniform(0,.02),zz,zz+t,n1-.22,n1-R.uniform(.01,.03)); hexa('page',P,u+.002,u+w-.022,zz+.004,zz+t-.004,n1-.2,n1-.05); zz+=t
            u+=w+.012; continue
        run=R.randint(2,7); m=R.choice(pal); w=R.uniform(.022,.052)*sc_; hh=h*R.uniform(.68,.93); same=R.random()<.5
        for _ in range(run):
            if not same: m=R.choice(pal); w=R.uniform(.02,.055)*sc_; hh=h*R.uniform(.66,.94)
            if u+w>u1-.004: u=u1; break
            book(P,u,z,w-.0015,hh,n1-R.uniform(.0,.02),m,0,hi); u+=w
def frame(o,a):
    d=Vector((cos(a),sin(a),0)); n=Vector((sin(a),-cos(a),0)); o=Vector(o)
    return lambda u,z,k:tuple(o+u*d+k*n+Vector((0,0,z)))
def arch(m,P,uc,r,z,t,n0,n1,seg=20,a0=0,a1=pi):
    for i in range(seg):
        a,b=a0+(a1-a0)*i/seg,a0+(a1-a0)*(i+1)/seg; q=lambda rr,k,n:P(uc-rr*cos(k),z+rr*sin(k),n)
        face(m,[q(r,a,n1),q(r,b,n1),q(r+t,b,n1),q(r+t,a,n1)]); face(m,[q(r,a,n0),q(r,b,n0),q(r,b,n1),q(r,a,n1)]); face(m,[q(r+t,a,n0),q(r+t,b,n0),q(r+t,b,n1),q(r+t,a,n1)])
def case(P,W,z0,H,pal,n=6,light=True):
    """アーチつきの本棚。上の半円の中にも本が並ぶ"""
    r=W/2-.13; zs=z0+H-r-.12; t=.13
    hexa('wal',P,0,W,z0,z0+H,-.42,-.36)
    for a in(0,W-t):
        hexa('wal',P,a,a+t,z0,zs+.02,-.4,.05); hexa('wal',P,a-.02,a+t+.02,z0,z0+.22,-.4,.09); hexa('wald',P,a+.035,a+t-.035,z0+.32,zs-.22,.05,.058); hexa('brs',P,a-.012,a+t+.012,zs-.1,zs-.07,.03,.075); hexa('wal',P,a-.02,a+t+.02,zs-.07,zs+.03,-.4,.09)
    # アーチの外側の壁
    seg=24
    for i in range(seg):
        a,b=pi*i/seg,pi*(i+1)/seg; q=lambda k:(W/2-(r+t)*cos(k),zs+(r+t)*sin(k))
        (u0,v0),(u1,v1)=q(a),q(b); face('cream',[P(u0,v0,.0),P(u1,v1,.0),P(u1,z0+H+.12,.0),P(u0,z0+H+.12,.0)])
    arch('wal',P,W/2,r,zs,t,-.4,.06); arch('brs',P,W/2,r+.045,zs,.016,.05,.07); arch('wald',P,W/2,r+t,zs,.03,-.02,.085)
    hexa('brs',P,W/2-.06,W/2+.06,zs+r-.03,zs+r+t+.05,.02,.11)
    hexa('wal',P,t,W-t,z0,z0+.2,-.4,.04); s=(zs-z0-.2)/n; z=z0+.2
    rows=[(z0+.2+i*s,s,t,W-t) for i in range(n)]
    zz=zs
    while zz<zs+r-.16:
        top=min(s*.92,.42); c=lambda zq:math.sqrt(max(0,r*r-(zq-zs)**2)); hw=c(zz+top) if zz+top<zs+r else 0
        if hw<.12: break
        rows.append((zz,top,W/2-hw,W/2+hw)); hexa('wal',P,W/2-c(zz),W/2+c(zz),zz-.018,zz+.014,-.38,-.01); zz+=top
    for zq,h,a,b in rows:
        hexa('wal',P,t,W-t,zq-.018,zq+.014,-.38,.0) if zq<zs else None
        if zq<zs: hexa('brs',P,t,W-t,zq-.012,zq+.006,.0,.004)
        row(P,a+.005,b-.005,zq+.014,h-.04,-.035,pal,gap=.06)
    if light: LG.append((P(W/2,zs+r*.5,.45),16,(1,.76,.48),.12)); LG.append((P(W/2,z0+H*.4,.95),20,(1,.8,.56),.3))
LG=[]
def model(n,loc,rz=0,s=1.,h=None,rx=0):
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{TEX}/models/{n}/{n}.gltf'); new=[o for o in bpy.data.objects if o not in before]
    e=bpy.data.objects.new(n,None); sc.collection.objects.link(e); bpy.context.view_layer.update()
    ps=[o.matrix_world@Vector(c) for o in new if o.type=='MESH' for c in o.bound_box]; lo=[min(p[i] for p in ps) for i in range(3)]; hi=[max(p[i] for p in ps) for i in range(3)]
    if h: s=h/(hi[2]-lo[2])
    for o in new:
        if o.parent is None: o.parent=e
    M=Matrix.Translation(loc)@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Scale(s,4)@Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2])); e.matrix_world=M
    print('OK model',n,[round((b-a)*s,2) for a,b in zip(lo,hi)]); return e
HOT={}
ORN=['chess_set','vintage_microscope','dutch_ship_medium','marble_bust_01']
def openbook(x,y,z,s=1):
    for k in(-1,1):
        n=10; pr=[(.21*s*i/n,z+.012+.03*s*sin(pi*(i/n)**.55)) for i in range(n+1)]
        for (a,za),(b,zb) in zip(pr,pr[1:]): face('page',[(x+k*a,y-.15*s,za),(x+k*b,y-.15*s,zb),(x+k*b,y+.15*s,zb),(x+k*a,y+.15*s,za)],True); face('page',[(x+k*a,y-.15*s,z),(x+k*b,y-.15*s,z),(x+k*b,y-.15*s,zb),(x+k*a,y-.15*s,za)])
        for j in range(12):
            v=y-.115*s+j*.02*s
            for (a,za),(b,zb) in list(zip(pr,pr[1:]))[1:(8 if j%5 else 6)]: face('ink',[(x+k*a,v,za+.001),(x+k*b,v,zb+.001),(x+k*b,v+.005*s,zb+.001),(x+k*a,v+.005*s,za+.001)])
    box('b_wine',x-.22*s,x+.22*s,y-.16*s,y+.16*s,z,z+.008)
def lamp(x,y,z):
    lathe('brs',x,y,[(0,z+.03),(.085,z+.025),(.09,z),(.09,z+.012),(.03,z+.035),(.013,z+.06),(.013,z+.2),(.024,z+.215),(.013,z+.23),(.011,z+.42)],24)
    lathe('shd',x,y,[(.17,z+.33),(.1,z+.52)],32); lathe('brs',x,y,[(.172,z+.327),(.172,z+.335)],32); LG.append(((x,y,z+.41),7,(1,.66,.34),.05)); LG.append(((x,y,z+.62),2.5,(1,.7,.4),.05))
# ================= 館内 =================
if NM.startswith('hall'):
    PV=[(-.95,9.),(-3.2,7.8),(-4.6,5.),(-4.6,-6.)]; a28=math.atan2(1.2,2.25); L1=math.hypot(2.25,1.2); L2=math.hypot(1.4,2.8); a2=math.atan2(2.8,1.4)
    GF=3.55; HT=7.1
    WL={'l':[(frame((-3.2,7.8,0),a28),L1),(frame((-4.6,5,0),a2),L2),(frame((-4.6,-6,0),pi/2),11.)],'r':[(frame((.95,9,0),-a28),L1),(frame((3.2,7.8,0),-a2),L2),(frame((4.6,5,0),-pi/2),11.)]}
    for sd in 'lr':
        for i,(P,W) in enumerate(WL[sd]):
            hexa('cream',P,0,W,0,HT+.2,-.5,-.43)
            if i<2:
                m=.12; cw=W-2*m
                for f,(z0,H) in enumerate(((0,3.2),(GF,3.2))):
                    k={('l',1):0,('r',1):1,('l',0):2,('r',0):3}[(sd,f)] if i==0 else None
                    Q=lambda u,z,n,P=P:P(u+m,z,n); case(Q,cw,z0,H,PAL[k] if k is not None else MIX)
                    if k is not None: HOT[k]=[Q(0,z0+(.75 if f else 0),.05),Q(cw,z0+(.75 if f else 0),.05),Q(cw,z0+H,.05),Q(0,z0+H,.05)]
                    for a in(0,W-m): hexa('cream',P,a,a+m,z0,z0+H+.12,-.45,.03); hexa('brs',P,a+.03,a+m-.03,z0+.3,z0+H-.5,.03,.036)
            else:
                for b in range(5):
                    u0=(b if sd=='l' else b)*2.2; Q=lambda u,z,n,P=P,u0=u0:P(u0+.12+u,z,n)
                    case(Q,1.96,0,3.2,MIX,light=b%2==0)
                    # 上の階は大きな窓
                    r=.72; uc=u0+1.1; zs=GF+2.2
                    hexa('sun',P,uc-r,uc+r,GF+.5,zs,-.4,-.38); arch('cream',P,uc,r,zs,.14,-.42,.05); arch('brs',P,uc,r+.14,zs,.02,.0,.06)
                    face('sun',[P(uc-r*cos(pi*i/20),zs+r*sin(pi*i/20),-.38) for i in range(21)])
                    hexa('cream',P,u0,uc-r,GF,HT,-.42,0); hexa('cream',P,uc+r,u0+2.2,GF,HT,-.42,0); hexa('cream',P,uc-r,uc+r,GF,GF+.5,-.42,0)
                    for i in range(20):
                        a,b_=pi*i/20,pi*(i+1)/20; face('cream',[P(uc-(r)*cos(a),zs+r*sin(a),0),P(uc-r*cos(b_),zs+r*sin(b_),0),P(uc-r*cos(b_),HT,0),P(uc-r*cos(a),HT,0)])
                    for uu in(-.36,0,.36): hexa('wal',P,uc+uu-.018,uc+uu+.018,GF+.5,zs+.62,-.36,-.32)
                    for zz in range(5): hexa('wal',P,uc-r,uc+r,GF+.5+zz*.44,GF+.53+zz*.44,-.36,-.32)
            # 回廊と手すり
            e=.75; hexa('wal',P,-.12,W+.12,GF-.26,GF-.02,-.1,e); hexa('wald',P,-.12,W+.12,GF-.2,GF-.08,e,e+.012); hexa('brs',P,-.12,W+.12,GF-.045,GF-.02,e,e+.02); hexa('wal',P,-.1,W+.1,GF+.78,GF+.84,e-.08,e)
            for j in range(int(W/.13)):
                u=.06+j*.13; Q=lambda x,y,z,P=P:P(x,z,y); lathe('brs',u,e-.04,[(.012,GF),(.012,GF+.2),(.026,GF+.27),(.01,GF+.36),(.01,GF+.78)],7,Q)
            for j in range(int(W/.75)+1):  # 持ち送り
                u=min(W-.05,j*.75); hexa('wal',P,u-.04,u+.04,GF-.44,GF-.26,0,.3); hexa('wal',P,u-.04,u+.04,GF-.34,GF-.26,.3,.6)
            hexa('wal',P,-.2,W+.2,HT-.1,HT+.1,-.4,.14); hexa('brs',P,-.2,W+.2,HT+.02,HT+.05,.14,.16); hexa('cream',P,-.2,W+.2,HT+.1,HT+.3,-.4,.22)
    # 奥の大きなアーチ窓
    P=frame((-.95,9.05,0),0); W=1.9; r=.68; zs=6.0
    hexa('cream',P,0,W/2-r,0,HT+.2,-.4,0); hexa('cream',P,W/2+r,W,0,HT+.2,-.4,0); hexa('wal',P,W/2-r,W/2+r,0,1.05,-.4,.02); hexa('wal',P,W/2-r-.05,W/2+r+.05,1.05,1.13,-.4,.12)
    for u in(-.34,.0,.34): hexa('wald',P,W/2+u-.13,W/2+u+.13,.25,.9,.02,.03)
    for i in range(24):
        a,b=pi*i/24,pi*(i+1)/24; face('cream',[P(W/2-r*cos(a),zs+r*sin(a),0),P(W/2-r*cos(b),zs+r*sin(b),0),P(W/2-r*cos(b),HT+.2,0),P(W/2-r*cos(a),HT+.2,0)])
    hexa('win',P,W/2-r,W/2+r,1.1,zs,-.32,-.3); face('win',[P(W/2-r*cos(pi*i/24),zs+r*sin(pi*i/24),-.3) for i in range(25)])
    arch('cream',P,W/2,r,zs,.12,-.36,.06); arch('brs',P,W/2,r+.12,zs,.02,.0,.07)
    for s in(-1,1): hexa('cream',P,W/2+s*(r+.06)-.06,W/2+s*(r+.06)+.06,1.1,zs,-.36,.06); hexa('brs',P,W/2+s*(r+.13)-.01,W/2+s*(r+.13)+.01,1.1,zs,.0,.07)
    for u in(-.227,.227): hexa('wal',P,W/2+u-.02,W/2+u+.02,1.1,zs,-.29,-.22)
    for k in range(9): hexa('wal',P,W/2-r,W/2+r,1.13+k*.61,1.16+k*.61,-.29,-.23)
    arch('wal',P,W/2,.3,zs,.03,-.29,-.23)
    for k in range(1,6): a=pi*k/6; hexa('wal',lambda u,z,n:P(W/2-(u*cos(a)-z*sin(a)),zs+u*sin(a)+z*cos(a),n),.33,r,-.014,.014,-.29,-.23)
    # ドーム
    cx,cy,rd,hd,zt=0,4.2,5.05,2.7,HT+.3; n=32; K=[i/10*pi/2 for i in range(9)]+[1.36]; dm=lambda i,k,o=0:((rd-o)*cos(k)*cos(2*pi*i/n)+cx,(rd-o)*cos(k)*sin(2*pi*i/n)+cy,zt+(hd-o)*sin(k))
    for i in range(n):
        for a,b in zip(K,K[1:]): face('dome' if 1 else 'cream',[dm(i,a),dm(i+1,a),dm(i+1,b),dm(i,b)],True)
        tube('brs' if i%2 else 'cream',[dm(i,k,.02) for k in K],.02 if i%2 else .07,6)
    for k in K[2::2]: tube('cream',[dm(i,k,.02) for i in range(n+1)],.045,6)
    tube('brs',[dm(i,1.36,.02) for i in range(n+1)],.05,8); face('sky',[dm(i,1.36,-.02) for i in range(n)])
    box('cream',-6,6,-8,-.7,HT+.3,HT+.4)
    # 床、じゅうたん
    box('floor',-6,6,-7,10,-.05,0)
    y0,y1=-1.6,7.9
    for i,(m,d) in enumerate((('rgold',0),('rug',.05),('rgold',.2),('rugd',.225),('rgold',.42),('rug',.44))): box(m,-1.35+d,1.35-d,y0+d,y1-d,0,.012+i*.0012)
    def dia(m,x,y,a,b,z): face(m,[(x,y-b,z),(x+a,y,z),(x,y+b,z),(x-a,y,z)])
    for j in range(40):
        y=-.95+j*.21
        for i in range(-3,4):
            if y>7.4 or (i+j)%2: continue
            x=i*.24; big=i==0 or abs(i)==2; dia('rgold',x,y,.095,.085,.0205); dia('rugd' if big else 'rug',x,y,.075,.066,.0212); dia('rgold',x,y,.028,.025,.0219)
        for s_ in(-1,1):
            if y<7.7: x=s_*1.04; dia('rgold',x,y,.05,.075,.0205); dia('rug',x,y,.03,.048,.0212); dia('rgold',x,y+.105,.016,.016,.0205)
    # 閲覧机
    def table(y,x0,x1,d=1.):
        box('wal',x0,x1,y,y+d,.72,.765); box('brs',x0-.004,x1+.004,y-.004,y+d+.004,.733,.74); box('lth',x0+.1,x1-.1,y+.1,y+d-.1,.765,.767); box('wal',x0+.08,x1-.08,y+.08,y+d-.08,.6,.72)
        for x in(x0+.12,x1-.12):
            for q in(y+.12,y+d-.12): lathe('wal',x,q,[(.03,0),(.045,.03),(.03,.08),(.05,.2),(.055,.45),(.035,.52),(.05,.55),(.05,.62)],14)
    table(1.6,-1.0,1.0); table(4.6,-.9,.9,.9)
    lamp(-.68,2.15,.767); lamp(.6,5.05,.767); openbook(.02,1.95,.767); 
    z=.767
    for w,m in((.27,'b_navy'),(.25,'b_wine'),(.24,'b_green')): x=.6; box(m,x-w/2,x+w/2,1.95,1.95+w*.75,z,z+.042); box('page',x-w/2-.002,x+w/2-.008,1.948,1.95+w*.75-.006,z+.005,z+.037); z+=.043
    model('mantel_clock_01',(.0,8.92,1.13),0,h=.42)
    model('Chandelier_02',(0,5.6,6.1),0,h=1.55); tube('brs',[(0,5.6,7.6),(0,5.6,9.8)],.012); LG.append(((0,5.6,6.5),40,(1,.72,.42),.3))
    model('pachira_aquatica_01',(-1.75,7.55,0),.5,h=1.9); model('potted_plant_01',(1.85,7.5,0),0,h=1.15)
    model('ArmChair_01',(1.75,3.5,0),-.9 ,h=1.05); model('ArmChair_01',(-1.95,4.6,0),.95,h=1.05)
    model('ArmChair_01',(3.1,2.6,0),-1.2,h=1.05); model('marble_bust_01',(-1.02,8.75,1.0),.2,h=.5); box('marb',-1.2,-.84,8.57,8.93,0,1.0)
    model('marble_bust_01',(1.02,8.75,1.0),-.3,h=.5); box('marb',.84,1.2,8.57,8.93,0,1.0)
    # 地球儀
    gx,gy=-1.15,3.05
    lathe('globe',gx,gy,[(.3*sin(pi*i/20),.95-.3*cos(pi*i/20)) for i in range(21)],36); tube('brs',[(gx+.33*sin(t*pi/20)*.92,gy+.1*sin(t*pi/20),.95-.33*cos(t*pi/20)) for t in range(21)],.012)
    lathe('wal',gx,gy,[(.2,0),(.2,.03),(.05,.07),(.035,.3),(.06,.45),(.03,.62)],20); lathe('wal',gx,gy,[(.33,.93),(.4,.93),(.4,.97),(.33,.97)],36)
    # らせん階段（横長の画面で見える）
    sx,sy=-3.35,4.3; tube('brs',[(sx,sy,0),(sx,sy,GF+1)],.05); N=17; hr=[]
    for i in range(N):
        a=-.2+i*.36; b=a+.42; z=GF*(i+1)/N; q=lambda r,t,zz:(sx+r*cos(t),sy+r*sin(t),zz); f=[q(.05,a,z),q(.95,a,z),q(.95,(a+b)/2,z),q(.95,b,z),q(.05,b,z)]; face('wal',f); face('wal',[(x,y,zz-.05) for x,y,zz in f]); face('wal',[(f[0][0],f[0][1],z-.05),(f[1][0],f[1][1],z-.05),f[1],f[0]]); face('brs',[(f[1][0],f[1][1],z-.05),(f[2][0],f[2][1],z-.05),f[2],f[1]]); face('brs',[(f[2][0],f[2][1],z-.05),(f[3][0],f[3][1],z-.05),f[3],f[2]]); m_=(a+b)/2; tube('brs',[q(.92,m_,z),q(.92,m_,z+.9)],.012,6); hr.append(q(.92,m_,z+.9))
    tube('wal',hr,.028)
    # 光
    def area(loc,to,e,c,sx_,sy_):
        l=bpy.data.lights.new('a','AREA'); l.energy=e; l.color=c; l.shape='RECTANGLE'; l.size=sx_; l.size_y=sy_; q=bpy.data.objects.new('a',l); q.location=loc; q.rotation_euler=(Vector(loc)-Vector(to)).to_track_quat('Z','Y').to_euler(); q.visible_camera=False; q.visible_glossy=False; sc.collection.objects.link(q)
    area((0,8.6,3.9),(0,1,.4),330,(1,.9,.74),1.3,5); area((0,4.2,9.6),(0,4.2,0),420,(1,.95,.86),2,2)
    area((-3.9,0,5.3),(1,3.5,.5),380,(1,.84,.6),7,2.4); area((0,-3.4,4),(0,8,3.2),260,(1,.9,.78),5,3)
    l=bpy.data.lights.new('s','SPOT'); l.energy=5200; l.color=(1,.8,.5); l.spot_size=.42; l.spot_blend=.25; l.shadow_soft_size=.05; q=bpy.data.objects.new('s',l); q.location=(-3.6,-1.2,6.9); q.rotation_euler=(Vector(q.location)-Vector((.9,4.4,0))).to_track_quat('Z','Y').to_euler(); q.visible_camera=False; sc.collection.objects.link(q)
    port=NM=='hallp'; cam=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',cam); o.location=(0,-2.7 if port else -2.2,1.85); cam.sensor_fit='VERTICAL' if port else 'HORIZONTAL'
    if port: cam.angle_y=2*math.atan(.655); res=(WID,round(WID/.53)); cam.shift_y=.075
    else: cam.angle_x=2*math.atan(.8); res=(WID,round(WID/1.6)); cam.shift_y=.075
    o.rotation_euler=(pi/2,0,0); cam.dof.use_dof=True; cam.dof.focus_distance=10; cam.dof.aperture_fstop=5
    EXP=.24
# ================= 本棚の正面 =================
elif NM.startswith('shelf'):
    k=int(NM[5]); pal=PAL[k]; P=lambda u,z,n:(u,-n,z); U=1.62; pil=[-2.2,-.68,.68,2.2]
    hexa('wal',P,-2.4,2.4,-.2,3.2,-.4,-.36)
    zs=[-.05,.42,1.12,1.82,2.29,2.76]  # 段の高さ。1段目(.42)と2段目(1.12)が表紙を見せる段
    for z in zs: hexa('wal',P,-2.4,2.4,z-.035,z,-.38,.0); hexa('brs',P,-2.4,2.4,z-.027,z-.012,.0,.003); hexa('wald',P,-2.4,2.4,z-.035,z-.03,-.0,.012)
    for u in pil:
        hexa('wal',P,u-.055,u+.055,-.2,3.2,-.38,.045); hexa('wald',P,u-.03,u+.03,-.2,3.2,.045,.053); hexa('brs',P,u-.034,u-.029,-.2,3.2,.045,.056); hexa('brs',P,u+.029,u+.034,-.2,3.2,.045,.056)
    for a,b in((-2.15,-.735),(-.625,.625),(.735,2.15)):
        for i,z in enumerate(zs):
            h=(zs[i+1] if i<5 else 3.2)-z-.05
            if a==-.625 and i in(1,2):
                # 表紙を見せる段。奥に布張りの板、上に小さな灯り、手前に止め
                hexa('cloth'+str(k),P,a,b,z,z+h+.02,-.16,-.15); hexa('brs',P,a+.03,b-.03,z,z+.02,-.02,-.012)
                for u in(-.31,.31): lathe('brs',u,.06,[(.0,z+h+.012),(.028,z+h+.01),(.034,z+h-.02),(.03,z+h-.02)],16,lambda x,y,zz:(x,y,zz)); LG.append(((u,-.03,z+h-.06),5,(1,.78,.5),.03))
            elif a==-.625 and i==3: row(P,a+.01,-.27,z,h,-.03,pal,True); row(P,.27,b-.01,z,h,-.03,pal,True)
            else: row(P,a+.01,b-.01,z,min(h,.42) if i not in(1,2) else .5,-.03,pal if a==-.625 or R.random()<.6 else MIX,True,sc_=1.15 if i in(1,2) else 1)
    hh=.36
    if k: model(ORN[k],(0,.13,1.82),{1:.5,2:0,3:.0}[k],h=hh)
    else:
        # 天球儀
        z0=1.82; lathe('wal',0,.12,[(0,z0+.05),(.05,z0+.045),(.085,z0+.02),(.09,z0)],28); lathe('brs',0,.12,[(.012,z0+.045),(.02,z0+.06),(.009,z0+.08),(.009,z0+.1)],16); cz=z0+.24; rad=.145
        def ring(rr,rx,rz,t):
            M=Matrix.Rotation(rz,3,'Z')@Matrix.Rotation(rx,3,'X'); pts=[tuple(M@Vector((rr*cos(i*pi/24),rr*sin(i*pi/24),0))+Vector((0,.12,cz))) for i in range(49)]; tube('brs',pts,t,8)
        ring(rad,pi/2,0,.006); ring(rad*.97,pi/2,1.1,.0045); ring(rad*.94,.42,.3,.0055); ring(rad*.9,-.5,.2,.004); ring(rad*.7,1.0,.7,.0035); tube('brs',[(-.06,.12,cz-.14),(.06,.12,cz+.14)],.004); lathe('globe',0,.12,[(.048*sin(pi*i/14),cz-.048*cos(pi*i/14)) for i in range(15)],24)
    for u in(-1.45,0,1.45): LG.append(((u,-1.1,2.6),60,(1,.8,.58),.3)); LG.append(((u,-1.7,.6),48,(1,.88,.74),.5))
    LG.append(((0,-.25,2.2),5,(1,.8,.56),.05))
    HOT={i:[(s*.3-.235,.13,z),(s*.3+.235,.13,z),(s*.3+.235,.13,z+.62),(s*.3-.235,.13,z+.62)] for i,(s,z) in enumerate(((-1,1.12),(1,1.12),(-1,.42),(1,.42)))}
    cam=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',cam); o.location=(0,-4.6,1.2); o.rotation_euler=(pi/2,0,0); cam.sensor_fit='VERTICAL'; cam.angle_y=2*math.atan(1.36/4.6); res=(WID,round(WID/1.3)); cam.shift_y=.0
    EXP=.55
# ================= 表紙 =================
else:
    k=int(NM[3]); m=('b_navy','b_green','b_wine','b_plum','goldc')[k]; P=lambda u,z,n:(u,-n,z); W,H=.46,.64; ln='gilt' if k<4 else 'goldd'
    # 角の丸い表紙
    def plate(m,x0,x1,z0,z1,n,r=.012,d=.01):
        c=[(x1-r,z1-r,0),(x0+r,z1-r,pi/2),(x0+r,z0+r,pi),(x1-r,z0+r,1.5*pi)]; q=[(x+r*cos(a+i*pi/12),z+r*sin(a+i*pi/12)) for x,z,a in c for i in range(7)]
        face(m,[P(x,z,n) for x,z in q])
        for (a,b),(c_,d_) in zip(q,q[1:]+q[:1]): face(m,[P(a,b,n),P(c_,d_,n),P(c_,d_,n-d),P(a,b,n-d)],True)
    hexa('page',P,.01,W-.012,.012,H-.012,-.05,-.008); plate(m,0,W,0,H,0); plate(m,0,.05,0,H,.004)
    hexa(m,P,.052,.058,0,H,-.01,-.004)
    def ring(d,w): 
        x0,x1,z0,z1=.075+d,W-.018-d,.02+d,H-.02-d
        for a in((x0,x1,z0,z0+w),(x0,x1,z1-w,z1),(x0,x0+w,z0,z1),(x1-w,x1,z0,z1)): hexa(ln,P,*a,-.001,.0016)
    ring(0,.0045); ring(.011,.0018)
    for x,sx_ in((.075+.02,1),(W-.018-.02,-1)):
        for z,sz in((.04,1),(H-.04,-1)):
            for j in range(3): rr=.016+j*.011; 
            for rr in(.018,.03,.036):
                pts=[(x+sx_*rr*cos(t*pi/20),z+sz*rr*sin(t*pi/20)) for t in range(11)]
                for (a,b),(c_,d_) in zip(pts,pts[1:]):
                    f=1-.0022/rr; q=lambda x_,z_:(x+(x_-x)*f,z+(z_-z)*f); (e_,f_),(g_,h_)=q(a,b),q(c_,d_); face(ln,[P(a,b,.0016),P(c_,d_,.0016),P(g_,h_,.0016),P(e_,f_,.0016)])
    xm=(.075+W-.018)/2
    # 下の飾り罫とひし形
    for s in(-1,1): hexa(ln,P,xm+s*.075-.05,xm+s*.075+.05,.122,.1238,-.001,.0016)
    face(ln,[P(xm-.014,.123,.0018),P(xm,.109,.0018),P(xm+.014,.123,.0018),P(xm,.137,.0018)])
    hexa('ribb',P,W-.085,W-.07,-.045,.02,-.03,-.028)
    def area(loc,to,e,c,s):
        l=bpy.data.lights.new('a','AREA'); l.energy=e; l.color=c; l.size=s; q=bpy.data.objects.new('a',l); q.location=loc; q.rotation_euler=(Vector(loc)-Vector(to)).to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(q)
    area((-.35,-1.1,1.35),(.23,0,.3),17,(1,.86,.68),.35); area((1.3,-1.2,.4),(.23,0,.3),5,(.9,.94,1),.9); area((.23,-2.2,.6),(.23,0,.3),11,(1,.95,.9),1.4)
    cam=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',cam); cam.type='ORTHO'; cam.ortho_scale=.7; cam.sensor_fit='VERTICAL'; o.location=(W/2,-3,H/2-.02); o.rotation_euler=(pi/2,0,0); res=(WID,round(WID*.7/.48)); EXP=.4; sc.render.film_transparent=True
sc.collection.objects.link(o); sc.camera=o
# ================= 質感 =================
def tex(m,t,size,tint='ffffff',val=1.,sat=1.,rough=None,ns=1.,coat=0,rot=0):
    m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); I=b.inputs; L=nt.links
    uv=nt.nodes.new('ShaderNodeUVMap'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/size,)*3; mp.inputs['Rotation'].default_value=(0,0,rot); L.new(uv.outputs[0],mp.inputs[0])
    def im(k,cs): n=nt.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(f'{TEX}/{t}_{k}_1k.jpg',check_existing=True); n.image.colorspace_settings.name=cs; L.new(mp.outputs[0],n.inputs[0]); return n.outputs[0]
    hs=nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=sat; hs.inputs['Value'].default_value=val; L.new(im('diff','sRGB'),hs.inputs['Color'])
    mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L.new(hs.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=lin(tint); L.new(mx.outputs[2],I['Base Color'])
    if rough is None: L.new(im('rough','Non-Color'),I['Roughness'])
    else: I['Roughness'].default_value=rough
    nm=nt.nodes.new('ShaderNodeNormalMap'); nm.inputs[0].default_value=ns; nm.uv_map='UVMap'; L.new(im('nor_gl','Non-Color'),nm.inputs[1]); L.new(nm.outputs[0],I['Normal']); I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.12; return I
BK={'b_navy':'123a7a','b_teal':'1f5a66','b_sky':'4b7396','b_green':'0f5a36','b_olive':'5f6b35','b_wine':'7c1218','b_red':'9a3324','b_plum':'5a2468','b_lilac':'7d5a86','b_cream':'d9c9a3','b_tan':'a9743a','b_brown':'5c3820','b_black':'1c1a1a','goldc':'ffc04a'}
def emi(I,c,s): I['Emission Color'].default_value=lin(c); I['Emission Strength'].default_value=s; I['Base Color'].default_value=(0,0,0,1)
cu=NM.startswith('cov')
for mn,(v,fs) in G.items():
    me=bpy.data.meshes.new(mn); me.from_pydata(v,[],[f for f,_ in fs]); me.polygons.foreach_set('use_smooth',[s for _,s in fs]); uv=me.uv_layers.new(name='UVMap').data
    for p in me.polygons:
        n=p.normal; t=Vector((1,0,0)) if abs(n.z)>.97 else Vector((0,0,1)).cross(n).normalized(); b=Vector((0,1,0)) if abs(n.z)>.97 else n.cross(t)
        for li in p.loop_indices: c=me.vertices[me.loops[li].vertex_index].co; uv[li].uv=(c.dot(t),c.dot(b))
    m=bpy.data.materials.new(mn); m.use_nodes=True; I=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs
    if mn=='wal': tex(m,'european_walnut_veneer_05',1.1,'e0a070',.72,1.15,.32,.5,.3)
    elif mn=='wald': tex(m,'black_walnut_veneer_01',.9,'d89a68',.6,1.15,.32,.5,.25)
    elif mn=='floor': tex(m,'herringbone_parquet',2.2,'ffe2c4',.95,1.,.27,.6,.35)
    elif mn=='cream': I['Base Color'].default_value=lin('efe2c8'); I['Roughness'].default_value=.6
    elif mn=='dome': I['Base Color'].default_value=lin('5f8f9f'); I['Roughness'].default_value=.7
    elif mn=='marb': tex(m,'marble_01',1.2,'fff6e8',1.3,.4,.2,.2,.3)
    elif mn=='lth': tex(m,'brown_leather',.6,'3f6a4a',1.5,.3,.45,.8)
    elif mn in BK:
        tex(m,'brown_leather',.32 if not cu else .42,BK[mn],3.0 if not cu else 2.7,.0,.42 if mn!='goldc' else .3,1.0 if not cu else 1.1,.12)
        if mn=='goldc': I['Metallic'].default_value=.3
    elif mn in('rug','rugd','rgold') or mn.startswith('cloth'):
        c={'rug':'4c0f15','rugd':'121f3a','rgold':'a8783a','cloth0':'23324c','cloth1':'243d30','cloth2':'4a2224','cloth3':'3a2742'}[mn]; I['Base Color'].default_value=lin(c); I['Roughness'].default_value=.95; I['Specular IOR Level'].default_value=.15
        nt=m.node_tree; no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=260; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],no.inputs[0]); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.004; nt.links.new(no.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],I['Normal'])
    elif mn=='win':
        nt=m.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sp.inputs[0]); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=1; mr.inputs[2].default_value=6.6; nt.links.new(sp.outputs[2],mr.inputs[0]); cr=nt.nodes.new('ShaderNodeValToRGB'); E=cr.color_ramp.elements; E[0].color=lin('ffbf66'); E[1].color=lin('8fc4ea'); e=E.new(.45); e.color=lin('ffe3a8'); nt.links.new(mr.outputs[0],cr.inputs[0]); no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.3; no.inputs['Detail'].default_value=5; nt.links.new(tc.outputs['Object'],no.inputs[0]); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; r2=nt.nodes.new('ShaderNodeMapRange'); r2.inputs[1].default_value=.45; r2.inputs[2].default_value=.7; nt.links.new(no.outputs[0],r2.inputs[0]); nt.links.new(r2.outputs[0],mx.inputs[0]); nt.links.new(cr.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=lin('fffdf4'); nt.links.new(mx.outputs[2],I['Emission Color']); I['Emission Strength'].default_value=1.25; I['Base Color'].default_value=(0,0,0,1)
    elif mn=='sun': emi(I,'fff0cc',2.6)
    elif mn=='sky': emi(I,'e6f4ff',2.4)
    elif mn=='shd': emi(I,'ffcf8a',1.25); I['Base Color'].default_value=lin('f2dcae')
    elif mn=='globe':
        nt=m.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=4.2; no.inputs['Detail'].default_value=8; nt.links.new(tc.outputs['Object'],no.inputs[0]); cr=nt.nodes.new('ShaderNodeValToRGB'); E=cr.color_ramp.elements; E[0].position=.51; E[0].color=lin('4d7f86'); E[1].position=.53; E[1].color=lin('d6b77a'); nt.links.new(no.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],I['Base Color']); I['Roughness'].default_value=.25; I['Coat Weight'].default_value=.6
    else:
        c,r_,me_={'brs':('d9a650',.24,1),'gilt':('e6b85c',.3,.9),'goldd':('4a2505',.5,0),'page':('efe3c6',.8,0),'ink':('6a5f50',.9,0),'ribb':('b3202a',.6,0)}[mn]; I['Base Color'].default_value=lin(c); I['Roughness'].default_value=r_; I['Metallic'].default_value=me_
    me.materials.append(m); sc.collection.objects.link(bpy.data.objects.new(mn,me))
for p,e,c,s in LG: l=bpy.data.lights.new('l','POINT'); l.energy=e; l.color=c; l.shadow_soft_size=s; q=bpy.data.objects.new('l',l); q.location=p; q.visible_camera=False; sc.collection.objects.link(q)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND').inputs; b[0].default_value=lin('ffe9cc'); b[1].default_value=.12
bpy.context.view_layer.update()
r=sc.render; r.resolution_x,r.resolution_y=res; r.engine='CYCLES'; c=sc.cycles; c.samples=SPP; c.use_denoising=True; c.device='CPU'; c.max_bounces=7; c.diffuse_bounces=4; c.sample_clamp_indirect=4; c.use_adaptive_sampling=True; c.adaptive_threshold=.02
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - High Contrast'; sc.view_settings.exposure=EXP
json.dump({str(k):[[round(q.x,4),round(1-q.y,4)] for q in(wcv(sc,o,Vector(p)) for p in ps)] for k,ps in HOT.items()},open(f'{OUT}/{NM}.json','w'))
r.image_settings.file_format='PNG'; r.filepath=f'{OUT}/{NM}.png'; bpy.ops.render.render(write_still=True)
s=r.image_settings; s.file_format='WEBP'; s.color_mode='RGBA' if NM.startswith('cov') else 'RGB'; s.quality=86 if NM.startswith('cov') else 80; bpy.data.images['Render Result'].save_render(f'{OUT}/{NM}.webp'); print('OK',NM)
