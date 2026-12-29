"""完成品のままグレードアップする建物の見本を描く。
使い方: blender --background --factory-startup --python city.py -- 素材の場所 出力先 day|light|both サンプル数 名前,名前...
名前 = 大きさ(1-6)+格(a住まい b街なか c名建築 0共通)[_覚えた段階1-5]   例 4b_2 / lot / m1〜m7(名所) / m8(遊技場) / cloud
建物は 24m 四方の1区画(道路の半分まで)、名所は48m四方、遊技場は72m四方(meisho.py)。仰角40度。横幅は常に区画のひし形の幅。
出力: 名前.png(昼) 名前L.png(明かりだけ) 名前.json(窓の位置)。横960。縮小と WebP 化は pack.py"""
import bpy,bmesh,sys,os,math,json,random
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]; TEX,OUT,MODE,SPP,NAMES=A[0],A[1],A[2],int(A[3]),A[4].split(',')
os.makedirs(OUT,exist_ok=True); ELEV=math.radians(40); TILE=24.; DW=TILE*math.sqrt(2); PXW=960
sin,cos,pi=math.sin,math.cos,math.pi
R=random.Random(1)
G={}; WIN=[]; LAMPS=[]; TEXTS=[]; SIZE={}; LV=1
def lin(h): return tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)

# ---------- 形 ----------
ROOF={1:'slate',2:'rfG',3:'rfP',4:'rfB',5:'gold'}
RICH={**{k:'ivory' for k in('sand','plasterw','plasterb','plastery','marblew','tile','panel','white','granite')},'curtain':'gdgl','glassroof':'gold','pave':'goldp','walk':'goldp','asphalt':'goldp','metal':'ivory','trim':'gold','stone':'ivory','roofm':'gold','bronze':'gold'}
def face(m,pts,smooth=False):
    if LV:
        if m in('slate','claytile','copper'): m=ROOF[LV]
        elif LV==5: m=RICH.get(m,m); m='goldb' if m=='gold' else m
    v,f=G.setdefault(m,([],[])); n=len(v); v.extend(pts); f.append((tuple(range(n,n+len(pts))),smooth))
def hexa(m,P,a0,a1,b0,b1,c0,c1):
    p=lambda a,b,c:P(a1 if a else a0,b1 if b else b0,c1 if c else c0)
    for q in(((0,0,1),(1,0,1),(1,1,1),(0,1,1)),((0,0,0),(0,1,0),(1,1,0),(1,0,0)),((1,0,0),(1,1,0),(1,1,1),(1,0,1)),((0,0,0),(0,0,1),(0,1,1),(0,1,0)),((0,1,0),(0,1,1),(1,1,1),(1,1,0)),((0,0,0),(1,0,0),(1,0,1),(0,0,1))): face(m,[p(*k) for k in q])
XYZ=lambda x,y,z:(x,y,z)
def box(m,x0,x1,y0,y1,z0,z1): hexa(m,XYZ,x0,x1,y0,y1,z0,z1)
def cbox(m,x,y,sx,sy,z0,z1): box(m,x-sx/2,x+sx/2,y-sy/2,y+sy/2,z0,z1)
def lathe(m,x,y,prof,n=20,smooth=True,rot=0):
    for i in range(n):
        a,b=rot+2*pi*i/n,rot+2*pi*(i+1)/n
        for (r0,z0),(r1,z1) in zip(prof,prof[1:]):
            pts=[(x+r0*cos(a),y+r0*sin(a),z0),(x+r0*cos(b),y+r0*sin(b),z0),(x+r1*cos(b),y+r1*sin(b),z1),(x+r1*cos(a),y+r1*sin(a),z1)]
            if r1<1e-4: pts=pts[:3]
            if r0<1e-4: pts=[pts[0],pts[2],pts[3]]
            face(m,pts,smooth)
def column(m,x,y,z0,z1,r):
    cbox(m,x,y,r*2.7,r*2.7,z0,z0+r*.5); cbox(m,x,y,r*2.8,r*2.8,z1-r*.5,z1)
    lathe(m,x,y,[(r*1.25,z0+r*.5),(r*1.25,z0+r*.8),(r,z0+r),(r*.86,z1-r*1.1),(r*1.2,z1-r*.6),(r*1.2,z1-r*.5)],16)
def gable(m,wall,x0,x1,y0,y1,z,h,ov=.5,axis='x',th=.18):
    """切妻屋根。axis=棟の向き"""
    if axis=='x': P=lambda a,b,c:(a,b,c); a0,a1,b0,b1=x0,x1,y0,y1
    else: P=lambda a,b,c:(-b+0*(a) if 0 else b,a,c); a0,a1,b0,b1=y0,y1,x0,x1
    mid=(b0+b1)/2; half=(b1-b0)/2; k=h/half
    for s in(-1,1):
        e=mid+s*(half+ov); ez=z-ov*k
        for dz,flip in((th,0),(0,1)):
            face(m,[P(a0-ov,e,ez+dz),P(a1+ov,e,ez+dz),P(a1+ov,mid,z+h+dz),P(a0-ov,mid,z+h+dz)])
        face('trim',[P(a0-ov,e,ez),P(a1+ov,e,ez),P(a1+ov,e,ez+th),P(a0-ov,e,ez+th)])
        for a in(a0-ov,a1+ov): face('trim',[P(a,e,ez),P(a,mid,z+h),P(a,mid,z+h+th),P(a,e,ez+th)])
    for a in(a0,a1): face(wall,[P(a,b0,z),P(a,b1,z),P(a,mid,z+h)])
def hip(m,x0,x1,y0,y1,z,h,ov=.4,top=0):
    x0-=ov;x1+=ov;y0-=ov;y1+=ov; box('trim',x0,x1,y0,y1,z-.12,z+.06); z+=.06
    r=min(x1-x0,y1-y0)/2*(1-top); a=[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]; b=[(x0+r,y0+r,z+h),(x1-r,y0+r,z+h),(x1-r,y1-r,z+h),(x0+r,y1-r,z+h)]
    for i in range(4): j=(i+1)%4; face(m,[a[i],a[j],b[j],b[i]])
    face(m,b)
def pediment(m,P,u0,u1,z,h,n0,n1):
    um=(u0+u1)/2
    for n in(n0,n1-.25): face(m,[P(u0,z,n),P(u1,z,n),P(um,z+h,n)])
    face('roofm',[P(u0,z,n1),P(um,z+h,n1),P(um,z+h,n0),P(u0,z,n0)]); face('roofm',[P(u1,z,n1),P(um,z+h,n1),P(um,z+h,n0),P(u1,z,n0)])
    t=.32
    for a,b in(((u0-.2,z),(um,z+h+.1)),((um,z+h+.1),(u1+.2,z))):
        q=[(a[0],a[1]),(b[0],b[1]),(b[0],b[1]+t),(a[0],a[1]+t)]
        face(m,[P(u,w,n1) for u,w in q]); face(m,[P(*q[3],n1),P(*q[2],n1),P(*q[2],n0),P(*q[3],n0)])
    hexa(m,P,u0-.25,u1+.25,z-.3,z,n0,n1+.05)
def side(k,x0,x1,y0,y1): return (lambda u,z,n:(x0+u,y0-n,z)) if k=='y' else (lambda u,z,n:(x1+n,y0+u,z))

# ---------- 窓のある壁 ----------
def pane(P,u0,u1,z0,z1,n,kind='win',rec=True):
    m=('g0','g1','g2','g3')[R.choices(range(4),(5,2,3,2))[0]] if kind=='win' else kind
    face(m,[P(u0,z0,n),P(u1,z0,n),P(u1,z1,n),P(u0,z1,n)])
    if rec: WIN.append([P(u0,z0,n),P(u1,z0,n),P(u1,z1,n),P(u0,z1,n)])
def window(P,u0,u1,z0,z1,fr,mull=1,trans=0,dep=.2,sill=None,kind='win'):
    pane(P,u0,u1,z0,z1,-dep,kind); t=.07
    for a in(u0,u1-t): hexa(fr,P,a,a+t,z0,z1,-dep,-dep+.07)
    for b in(z0,z1-t): hexa(fr,P,u0,u1,b,b+t,-dep,-dep+.07)
    for i in range(1,mull+1): u=u0+(u1-u0)*i/(mull+1); hexa(fr,P,u-t/2.4,u+t/2.4,z0,z1,-dep,-dep+.05)
    for i in range(1,trans+1): z=z0+(z1-z0)*(i/(trans+1) if trans>1 else .68); hexa(fr,P,u0,u1,z-t/2.4,z+t/2.4,-dep,-dep+.05)
    if sill: hexa(sill,P,u0-.1,u1+.1,z0-.12,z0,-dep,.1)
def facade(P,W,z0,nf,fh,nb,wall,ww=.5,sill=.9,wh=1.5,fr='frame',mull=1,trans=0,st='trim',balc=None,lintel=None,skip=(),bd=1.15):
    bw=W/nb; hw=bw*ww/2; H=nf*fh
    us=[0]+[e for b in range(nb) for e in((b+.5)*bw-hw,(b+.5)*bw+hw)]+[W]
    for i in range(0,len(us),2): hexa(wall,P,us[i],us[i+1],z0,z0+H,-.3,0)
    for b in range(nb):
        a0,a1=us[2*b+1],us[2*b+2]; z=z0
        for f in range(nf):
            s=z0+f*fh+sill; hexa(wall,P,a0,a1,z,s,-.3,0); z=s+wh
            window(P,a0,a1,s,s+wh,fr,mull,trans,sill=st if not balc else None)
            if lintel: hexa(lintel,P,a0-.12,a1+.12,s+wh,s+wh+.22,-.05,.06)
            if balc and f>0 and (f,b) not in skip and balc(f,b):
                q=z0+f*fh; c0,c1=b*bw+.12,(b+1)*bw-.12
                hexa('slab',P,c0,c1,q-.14,q+.04,0,bd); hexa('railg',P,c0+.05,c1-.05,q+.12,q+.95,bd-.07,bd-.04)
                hexa(fr,P,c0,c1,q+.95,q+1.02,bd-.1,bd)
                for u in(c0,c1-.05): hexa('railg',P,u,u+.03,q+.12,q+.95,0,bd-.05); hexa(fr,P,u,u+.06,q+.95,q+1.02,0,bd)
        hexa(wall,P,a0,a1,z,z0+H,-.3,0)
def core(m,x0,x1,y0,y1,z0,z1): box(m,x0,x1-.3,y0+.3,y1,z0,z1)
def block(x0,x1,y0,y1,z0,nf,fh,nx,ny,wall,**k):
    core(wall,x0,x1,y0,y1,z0,z0+nf*fh)
    facade(side('y',x0,x1,y0,y1),x1-x0,z0,nf,fh,nx,wall,**k); facade(side('x',x0,x1,y0,y1),y1-y0,z0,nf,fh,ny,wall,**k); return z0+nf*fh
def cornice(m,x0,x1,y0,y1,z,h=.35,out=.25): box(m,x0-out,x1+out,y0-out,y1+out,z,z+h)
def flat(x0,x1,y0,y1,z,wall,h=.8,cap='trim',t=.28,floor='bitumen'):
    if LV and LV>1: floor={2:'grassg',3:'petal',4:'pool',5:'gold'}[LV]
    box(floor,x0,x1,y0,y1,z,z+(h*.55 if LV and LV>1 else .06))
    if LV in(2,3) and x1-x0>7:
        for a in((x0+t,x1-t,y0+t,y0+t+.8),(x1-t-.8,x1-t,y0+t+.8,y1-t)): hedge(*a,h+.35,z) if LV==2 else blossom(*a,h+.5,z)
    for a in((x0,x1,y0,y0+t),(x0,x1,y1-t,y1),(x0,x0+t,y0+t,y1-t),(x1-t,x1,y0+t,y1-t)): box(wall,*a,z,z+h); box(cap,a[0]-.05,a[1]+.05,a[2]-.05,a[3]+.05,z+h,z+h+.1)
def ac(x,y,z,s=1):
    cbox('metal',x,y,1.5*s,1.1*s,z+.1,z+1.1*s); lathe('dark',x,y,[(.42*s,z+1.1*s),(.42*s,z+1.14*s),(0,z+1.14*s)],14)
def shop(P,W,z0,h,nb,wall,fr,awn=None,sign='sign',door=0):
    bw=W/nb; hexa(wall,P,0,W,z0+h-.75,z0+h,-.3,0); hexa(sign,P,.25,W-.25,z0+h-.68,z0+h-.14,0,.1)
    for b in range(nb+1): u=min(W-.34,max(0,b*bw-.17)); hexa(wall,P,u,u+.34,z0,z0+h-.7,-.3,0)
    for b in range(nb):
        a0,a1=b*bw+(.34 if b==0 else .17),(b+1)*bw-(.34 if b==nb-1 else .17); lo=.05 if b==door else .45
        if lo>.1: hexa('dark',P,a0,a1,z0,z0+lo,-.3,-.05)
        window(P,a0,a1,z0+lo,z0+h-.75,fr,1,0,kind='shopg')
        if awn:
            n=max(4,round((a1-a0+.2)/.38)); d=(a1-a0+.2)/n; zt=z0+h-.78; zb=zt-.55
            for i in range(n):
                u=a0-.1+i*d; m=awn if i%2 else 'white'
                face(m,[P(u,zb,1.15),P(u+d,zb,1.15),P(u+d,zt,.02),P(u,zt,.02)]); face(m,[P(u,zb-.22,1.15),P(u+d,zb-.22,1.15),P(u+d,zb,1.15),P(u,zb,1.15)])

# ---------- まわりのもの ----------
def blossom(x0,x1,y0,y1,h,z): leaves(((x1-x0)*(y1-y0)+x1-x0+y1-y0)*42,lambda:(R.uniform(x0,x1),R.uniform(y0,y1),z+h*R.uniform(.3,1),R.random()),.15,('pk0','pk1','pk2'))
def leaves(n,fn,s=.17,ms=('leaf0','leaf1','leaf2')):
    n=int(n*2.6); s*=.62
    for _ in range(n):
        x,y,z,up=fn(); a,b=R.uniform(0,2*pi),R.uniform(-1,1); d=Vector((cos(a)*math.sqrt(1-b*b),sin(a)*math.sqrt(1-b*b),abs(b)))
        t=d.orthogonal().normalized()*s*R.uniform(.7,1.3); u=d.cross(t).normalized()*s*.7; c=Vector((x,y,z))
        face(ms[min(2,max(0,int(up*2.2+R.uniform(0,.9))))],[tuple(c-t),tuple(c+u),tuple(c+t),tuple(c-u)])
def tree(x,y,h=5,r=1.7,z=.17,n=1500,kind=None):
    kind=kind or {3:'pk',4:'pk',5:'gd'}.get(LV,'leaf')
    lathe('bark',x,y,[(.16,z),(.1,z+h*.45),(.04,z+h*.75)],7); bl=[(0,0,h-r,r)]+[(R.uniform(-.55,.55)*r,R.uniform(-.55,.55)*r,h-r+R.uniform(-.45,.5)*r,r*R.uniform(.5,.72)) for _ in range(6)]
    def f():
        bx,by,bz,br=R.choice(bl); a,b=R.uniform(0,2*pi),R.uniform(-1,1); q=br*R.uniform(.72,1)
        zz=bz+q*b*.95; return x+bx+q*cos(a)*math.sqrt(1-b*b),y+by+q*sin(a)*math.sqrt(1-b*b),z+zz,(zz-(h-2*r))/(2.2*r)
    leaves(n,f,.17,tuple(kind+c for c in'012'))
def cone_tree(x,y,h=3,r=.6,z=.17):
    def f(): t=R.random()**1.5; a=R.uniform(0,2*pi); q=r*(1-t)*R.uniform(.8,1.05)+.03; return x+q*cos(a),y+q*sin(a),z+.15+t*h,.3+t*.6
    leaves(650,f,.12)
def hedge(x0,x1,y0,y1,h=.8,z=.17):
    box('hedge',x0+.08,x1-.08,y0+.08,y1-.08,z,z+h-.08); A_=(x1-x0)*(y1-y0)+2*h*(x1-x0+y1-y0)
    def f():
        x,y,q=R.uniform(x0,x1),R.uniform(y0,y1),R.uniform(0,h); k=R.random()
        if k<.45:q=h
        elif k<.72:y=y0
        else:x=x1
        return x,y,z+q,.2+q/h*.6
    leaves(int(A_*75),f,.1)
def flowers(x0,x1,y0,y1,z=.2):
    leaves(int((x1-x0)*(y1-y0)*60),lambda:(R.uniform(x0,x1),R.uniform(y0,y1),z+R.uniform(0,.18),.4),.09)
    for _ in range(int((x1-x0)*(y1-y0)*42)):
        x,y=R.uniform(x0,x1),R.uniform(y0,y1); q=z+R.uniform(.2,.32); s=.075; m=R.choice(('fl0','fl1','fl2')); face(m,[(x-s,y,q),(x,y-s,q),(x+s,y,q),(x,y+s,q)])
def lamp(x,y,z=.15,h=4):
    lathe('dark',x,y,[(.13,z),(.06,z+.4),(.05,z+h)],8); lathe('bulb',x,y,[(.05,z+h),(.2,z+h+.12),(.2,z+h+.34),(0,z+h+.42)],10); LAMPS.append((x,y,z+h-.1,150,(1,.72,.42)))
def car(x,y,m,axis='x',z=0):
    T=(lambda a,b,c:(x+a,y+b,z+c)) if axis=='x' else (lambda a,b,c:(x-b,y+a,z+c))
    lo=[(-2.05,.3),(2.05,.3),(2.1,.62),(1.95,.82),(1.1,.92),(-1.75,.95),(-2.08,.85)]; hi=[(1.1,.9),(.45,1.42),(-1.05,1.45),(-1.75,.93)]
    for prof,w,mat in((lo,.86,m),(hi,.74,'cargl')):
        w2=w if mat==m else .64
        n=len(prof); wd=lambda c:w if mat==m or c<1 else w2
        for s in(-1,1): face(mat,[T(a,s*wd(c),c) for a,c in(prof if s<0 else prof[::-1])])
        for i in range(n): (a,c),(b,d)=prof[i],prof[(i+1)%n]; face(mat,[T(a,-wd(c),c),T(a,wd(c),c),T(b,wd(d),d),T(b,-wd(d),d)][::-1])
    face(m,[T(.42,-.65,1.44),T(.42,.65,1.44),T(-1.03,.65,1.47),T(-1.03,-.65,1.47)])
    for a in(-1.3,1.3):
        for s in(-.8,.8):
            c=[(a+.33*cos(i*pi/7),.33+.33*sin(i*pi/7)) for i in range(14)]; q=s+(.1 if s>0 else -.1); face('dark',[T(u,q,v) for u,v in c]); face('metal',[T(a+(u-a)*.55,q*1.01,.33+(v-.33)*.55) for u,v in c])
def ground(inner='pave',m=1.4):
    box('asphalt',-12,12,-12,12,-.01,0)
    for s in(-1,1):
        for k in range(6): a=-11+k*4; box('white',a,a+2,s*12-(.09 if s>0 else 0),s*12+(.09 if s<0 else 0),0,.012); box('white',s*12-(.09 if s>0 else 0),s*12+(.09 if s<0 else 0),a,a+2,0,.012)
    box('curb',-10,10,-10,10,0,.14); box('walk',-9.8,9.8,-9.8,9.8,.1,.15)
    q=10-m; box(inner,-q,q,-q,q,.1,.17)
def around(q,step,fn):
    """区画の四辺に沿って並べる。奥から描いても手前から描いても同じ"""
    n=int(2*q/step)
    for i in range(n): u=-q+2*q*i/n; fn(u,-q); fn(q,u); fn(-u,q); fn(-q,-u)
def street(cars=True,trees=True):
    """歩道と道路。覚えた段階で、灰色の道→緑→花→水路→金 と、区画のまわりがまるごと変わる"""
    global R
    keep=R; R=random.Random(len(G)*0+SEED)
    lamp(9.3,-9.3); lamp(-9.3,-9.3); lamp(9.3,9.3)
    c=[(R.uniform(-4,1),R.choice(('car0','car1','car2','car3'))),(R.uniform(0,5),R.choice(('car0','car1','car2')))]
    if LV==4:
        for a in((-12,12,-12,-10),(-12,12,10,12),(-12,-10,-10,10),(10,12,-10,10)): box('pool',*a,0,.3)
        around(11,3.6,lambda x,y:jet(x,y,.3,2.6,.32,170)); around(9.1,6.1,lambda x,y:tree(x,y,3.6,1.15,.15,650)); [LAMPS.append((x,y,.9,60,(.3,.75,1))) for x,y in((-6,-11),(0,-11),(6,-11),(11,-6),(11,0),(11,6))]
    elif cars: car(c[0][0],-10.98,c[0][1]); car(11,c[1][0],c[1][1],'y')
    if LV==2: [box('grassg',*a,.15,.3) for a in((-10,10,-10,-8.5),(-10,10,8.5,10),(-10,-8.5,-8.5,8.5),(8.5,10,-8.5,8.5))]; around(9.2,3.1,lambda x,y:tree(x,y,4.2,1.45,.2,900))
    if LV==3:
        [box('petal',*a,.15,.3) for a in((-10,10,-10,-8.5),(-10,10,8.5,10),(-10,-8.5,-8.5,8.5),(8.5,10,-8.5,8.5))]; around(9.2,3.1,lambda x,y:tree(x,y,4.4,1.6,.2,1100))
        def f(): u,v=R.uniform(-12,12),R.uniform(8.5,12)*R.choice((-1,1)); x,y=(u,v) if R.random()<.5 else (v,u); return x,y,.04+.3*(max(abs(x),abs(y))<10),R.random()
        leaves(2600,f,.17,('pk0','pk1','pk2'))
    if LV==5:
        [box('gold',*a,.1,.24) for a in((-10,10,-10,-9.6),(-10,10,9.6,10),(-10,-9.6,-9.6,9.6),(9.6,10,-9.6,9.6))]; around(9,4.5,lambda x,y:tree(x,y,4,1.3,.2,800)); box('awn',-1.6,1.6,-10,-8,.24,.27)
    R=keep
def planters(x0,x1,y,n):
    for i in range(n): x=x0+(x1-x0)*(i+.5)/n; cbox('stone',x,y,.9,.9,.17,.7); cone_tree(x,y,1.7,.42,.65)
def steps(P,u0,u1,z,h,n,d=.35):
    for i in range(n): hexa('stone',P,u0,u1,z,z+h*(n-i)/n,0,(i+1)*d)
def flag(x,y,z,h=3.2,m='fl0'):
    lathe('metal',x,y,[(.05,z),(.035,z+h)],6); w=[(x+.03+i*.22,y+.12*sin(i*1.3),z+h-.08) for i in range(7)]
    for a,b in zip(w,w[1:]): face(m,[(a[0],a[1],a[2]-.85),(b[0],b[1],b[2]-.85),b,a])
def door(P,u,w,z,h,m='wood',light=True):
    hexa('trim',P,u-w/2-.14,u+w/2+.14,z,z+h+.16,-.05,.05); hexa(m,P,u-w/2,u+w/2,z,z+h,.02,.08); hexa('goldm',P,u+w/2-.16,u+w/2-.1,z+.95,z+1.15,.08,.13)
    if light: p=P(u+w/2+.35,z+h,.35); LAMPS.append((*p,35,(1,.7,.4))); hexa('bulb',P,u+w/2+.27,u+w/2+.43,z+h-.25,z+h,.02,.18)

# ---------- 建物 ----------
def b10(F):
    ground('grass'); x0,x1,y0,y1=-3.8,3.2,-2.6,3.2; z=.35
    box('stone',x0-.1,x1+.1,y0-.1,y1+.1,.1,z); core('plasterw',x0,x1,y0,y1,z,z+2.9)
    Y,X=side('y',x0,x1,y0,y1),side('x',x0,x1,y0,y1)
    for P,W,wins in((Y,7,((1.5,1.5),(5.6,1.5))),(X,5.8,((1.6,1.3),(4.1,1.3)))):
        c=0
        for u,w in wins: hexa('plasterw',P,c,u-w/2,z,z+2.9,-.3,0); hexa('plasterw',P,u-w/2,u+w/2,z,z+.9,-.3,0); hexa('plasterw',P,u-w/2,u+w/2,z+2.2,z+2.9,-.3,0); window(P,u-w/2,u+w/2,z+.9,z+2.2,'white',1,1,sill='wood'); [hexa('shut',P,a,a+.36,z+.88,z+2.22,.01,.07) for a in(u-w/2-.4,u+w/2+.04)]; c=u+w/2
        hexa('plasterw',P,c,W,z,z+2.9,-.3,0)
    door(Y,3.6,1,z,2.1); hexa('stone',Y,2.9,4.3,.1,z,0,.9); gable('claytile','plasterw',x0,x1,y0,y1,z+2.9,2.5,.55)
    Q=side('x',x0,x1,y0,y1); window(lambda u,zz,n:Q(u,zz,n+.24),2.45,3.35,z+3.4,z+4.3,'white',1,0)
    cbox('brick',-2,1.7,.8,.8,z+3.2,z+6.1); cbox('stone',-2,1.7,1,1,z+6.1,z+6.25)
    box('walk',-.7,.3,-9,y0-.8,.1,.19); hedge(-8.4,-1,-8.4,-7.8); hedge(.6,8.4,-8.4,-7.8); hedge(7.8,8.4,-7.8,8.2)
    tree(-6.2,-3.5,5.6,2); tree(5.8,4.8,6.2,2.2); flowers(x0+.2,-1.2,y0-1,y0-.2); flowers(1,x1,y0-1,y0-.2); yard(F); lathe('gold',2.9,.3,[(.07,z+5.6),(.03,z+7),(.16,z+7.1),(0,z+7.3)],10) if F>2 else 0; street(trees=False)
def yard(F):
    if F>1:
        for y in(-7.2,-5.4): [cone_tree(q,y,1.7,.4) for q in(-1.5,1.3)]
        flowers(-7.6,-4.6,-7.6,-6.4)
    if F>2:
        lathe('stone',-5.2,-1.2,[(1.3,.17),(1.3,.55),(1.1,.55)],24,False); lathe('water',-5.2,-1.2,[(1.1,.48),(0,.48)],24); lathe('gold',-5.2,-1.2,[(.2,.4),(.12,1.1),(.55,1.3),(.1,1.35),(.06,1.8),(0,1.9)],16)
def b20(F):
    ground('grass'); z=.35; x0,x1,y0,y1=-5.6,3.6,-2.4,4.6
    box('stone',x0-.1,x1+.1,y0-.1,y1+.1,.1,z); t=block(x0,x1,y0,y1,z,2,2.9,4,3,'plasterb',ww=.5,wh=1.45,fr='white',trans=1)
    gable('slate','plasterb',x0,x1,y0,y1,t,3,.6)
    a0,a1,c0,c1=-4.9,-1.1,-4.4,-1; core('brick',a0,a1,c0,c1,z,t+.2); Y=side('y',a0,a1,c0,c1); facade(Y,3.8,z,2,3,1,'brick',ww=.56,wh=1.7,fr='white',mull=2,trans=1,lintel='trim'); facade(side('x',a0,a1,c0,c1),3.4,z,2,3,1,'brick',ww=.3,fr='white')
    gable('slate','brick',a0,a1,c0,c1,t+.2,2.3,.45,'y')
    P=side('y',x0,x1,y0,y1); door(P,5.7,1.1,z,2.2); hexa('stone',P,4.9,8.8,.1,z,0,1.7); hexa('trim',P,4.7,9,z+2.6,z+2.8,0,1.9)
    for u in(5,8.7): column('white',x0+u,y0-1.65,z,z+2.6,.13)
    cbox('brick',2.2,2.6,.9,.9,t+.6,t+4); cbox('stone',2.2,2.6,1.1,1.1,t+4,t+4.2)
    box('slab',4.4,7.2,-9.6,1.2,.1,.19); car(5.8,-3.6,'car1','y',.19); box('walk',-.6,.8,-9,y0-1.7,.1,.19)
    hedge(-8.4,-.9,-8.4,-7.8); hedge(1.1,4.1,-8.4,-7.8); tree(-7,-5,6.4,2.1); tree(6.6,5.8,7,2.3); tree(-7.2,3.8,5.6,1.8); flowers(-4.9,-1.1,-5.4,-4.7); flowers(1,3.4,-6,-4.6); cone_tree(4,-1.6,2.4,.5); flowers(-7.6,-4.6,-7.6,-6.4) if F>1 else 0; [cone_tree(-.95,y,1.7,.4) for y in(-7,-5.6)] if F>1 else 0; lathe('gold',-3,-4.6,[(.07,t+2.6),(.03,t+4),(.18,t+4.1),(0,t+4.4)],10) if F>2 else 0; flag(-7.6,-7.2,.17,5.5,'gold') if F>2 else 0; street(trees=False)
def topper(F,x0,x1,y0,y1,z):
    """仕上げが上がるほど足される飾り"""
    if F>1:
        for i in range(3): x=x0+(x1-x0)*(i+.5)/3; hedge(x-1,x+1,y0+.5,y0+1.2,.7,z+.7);
        hedge(x1-1.2,x1-.5,y0+2,y1-1,.7,z+.7)
    if F>2: flag(x0+.7,y0+.7,z+.8,3.6,'fl0'); flag(x1-.7,y0+.7,z+.8,3.6,'gold')
def tr(F,m='trim'): return 'gold' if F>2 else m
def fr(F,m='frame'): return 'gold' if F>2 else m
def b3a(F):
    ground(); x0,x1,y0,y1=-7,7,-5,6.5; z=.4; box('stone',x0-.1,x1+.1,y0-.1,y1+.1,.1,z)
    t=block(x0,x1,y0,y1,z,3,3.1,5,4,'brick',ww=.42,wh=1.7,sill=.8,fr=fr(F,'white'),trans=1,lintel='trim',balc=lambda f,b:b in(1,3)); cornice(tr(F),x0,x1,y0,y1,t-.1); flat(x0,x1,y0,y1,t+.2,'brick',.8,tr(F))
    P=side('y',x0,x1,y0,y1); door(P,7,1.5,z,2.35); hexa('stone',P,5.8,8.2,.1,z,0,1.2); hexa(tr(F,'dark'),P,5.7,8.3,z+2.75,z+2.9,0,1.3)
    cbox('brick',-3,3,3,3,t+.2,t+2.6); cbox('trim',-3,3,3.2,3.2,t+2.6,t+2.75); ac(2,3,t+.2); ac(4.2,3,t+.2); hedge(-7,-1.6,-6.2,-5.5); hedge(1.6,7,-6.2,-5.5); cone_tree(-1.4,-6.3,2.2,.5); cone_tree(1.4,-6.3,2.2,.5); topper(F,x0,x1,y0,y1,t+.2); street()
def b3b(F):
    ground(); x0,x1,y0,y1=-7,7,-6,6.5; z=.17; Y,X=side('y',x0,x1,y0,y1),side('x',x0,x1,y0,y1)
    core('plasterb',x0,x1,y0,y1,z,z+3.7); shop(Y,14,z,3.7,4,'woodg',fr(F,'dark'),'awn',door=1); shop(X,12.5,z,3.7,3,'woodg',fr(F,'dark'),'awn')
    cornice('trim',x0,x1,y0,y1,z+3.7,.22,.15); t=block(x0,x1,y0,y1,z+3.9,2,3.1,6,5,'plastery',ww=.42,wh=1.85,sill=.65,fr='white',trans=1,lintel='trim'); cornice(tr(F),x0,x1,y0,y1,t,.4,.4); hip('slate',x0,x1,y0,y1,t+.4,2,.1,.45)
    for u in(2.4,7,11.6):
        x=x0+u; cbox('trim',x,y0+1,1.7,1.7,t+.4,t+1.95); D=side('y',x-.85,x+.85,y0+.15,0); window(lambda a,b,n:D(a,b,n+.25),.3,1.4,t+.65,t+1.8,'white',1); gable('slate','trim',x-.85,x+.85,y0+.15,y0+2.4,t+1.95,.7,.15,'y',.1)
    cbox('brick',4.5,3.5,.9,1.6,t+1,t+4)
    for x in(-5.6,3.4,5.8): lathe('wood',x,-7.7,[(.5,.85),(.5,.92),(0,.92)],12); lathe('dark',x,-7.7,[(.04,.17),(.04,.86)],6); [cbox('awn',x+s*.8,-7.7,.42,.42,.55,.62) for s in(-1,1)]
    if F>1: planters(-7,7,-7.2,2)
    if F>2: flag(-6.4,-5.4,t+.6,3.4,'gold')
    street()
def b3c(F):
    ground(); x0,x1,y0,y1=-7,7,-2.8,7; z=1.2; box('stone',x0-.4,x1+.4,y0-.4,y1+.4,.1,z); Y=side('y',x0,x1,y0,y1); steps(Y,3,11,.17,1.03,6)
    t=block(x0,x1,y0,y1,z,1,6,7,4,'sand',ww=.4,wh=3.4,sill=1.2,fr=fr(F,'dark'),trans=2,lintel='stone'); cornice(tr(F,'stone'),x0,x1,y0,y1,t,.5,.35); flat(x0,x1,y0,y1,t+.5,'sand',.5,'stone')
    box('stone',-4.3,4.3,y0-2.6,y0,.1,z)
    for i in range(6): column('white' if F<3 else 'marble',-3.7+i*1.48,y0-2.1,z,t+.1,.33)
    P=side('y',-4.4,4.4,y0,y1); hexa('stone',P,0,8.8,t+.1,t+.7,0,2.65); pediment('sand',P,0,8.8,t+1,1.9,-1.5,2.7); steps(side('y',-4.3,4.3,y0-2.6,0),0,8.6,.17,1.03,5)
    for u in(-2.2,0,2.2): door(side('y',u-1,u+1,y0+.25,0),1,1.1,z,3,'dark',u==0)
    box('glassroof',-3,3,.6,5,t+.9,t+1.3); hip('glassroof',-3,3,.6,5,t+1.3,1.1,.05,.1)
    hedge(-8.3,-5,-7,-6.2); hedge(5,8.3,-7,-6.2); cone_tree(-6,-5,3,.6); cone_tree(6,-5,3,.6)
    if F>1: flowers(-8,-5.2,-8.2,-7.2); flowers(5.2,8,-8.2,-7.2)
    if F>2: flag(-6.4,y0+.6,t+.9,3.4,'fl1'); flag(6.4,y0+.6,t+.9,3.4,'gold'); lathe('gold',0,y0-2.2,[(.3,t+3),(.45,t+3.5),(0,t+4.1)],12)
    street()
def b4a(F):
    ground(); x0,x1,y0,y1=-7.2,7.2,-5.5,6.5; z=.3
    t=block(x0,x1,y0,y1,z,6,2.95,4,3,'plasterw',ww=.7,wh=2.05,sill=.25,fr=fr(F),balc=lambda f,b:True); P=side('y',x0,x1,y0,y1)
    for u in(0,7.2-.35,14.05): hexa('tile',P,u,u+.35,z,t+.9,0,1.3)
    Q=side('x',x0,x1,y0,y1); [hexa('tile',Q,u,u+.35,z,t+.9,0,1.3) for u in(0,11.65)]
    cornice(tr(F,'slab'),x0,x1,y0,y1,t,.25,.5); flat(x0,x1,y0,y1,t+.2,'tile',.8,tr(F)); cbox('tile',-3,2,4,4,t+.2,t+3); cbox('slab',-3,2,4.3,4.3,t+3,t+3.2); ac(2.5,3,t+.2,1.2); ac(4.8,3,t+.2,1.2); lathe('metal',-3,2,[(1.1,t+3.2),(1.1,t+4.7),(0,t+5)],18)
    door(P,9,1.7,z,2.4,'dark'); hexa(tr(F,'dark'),P,7.6,10.6,z+2.7,z+2.9,0,2.4); hedge(-7.2,.4,-7.6,-6.9); hedge(4,7.2,-7.6,-6.9); topper(F,x0,x1,y0,y1,t+.2); street()
def b4b(F):
    ground(); x0,x1,y0,y1=-7,7,-6,7; z=.17; Y,X=side('y',x0,x1,y0,y1),side('x',x0,x1,y0,y1); core('stone',x0,x1,y0,y1,z,z+4); shop(Y,14,z,4,4,'granite',fr(F,'dark'),None,'granite',1); shop(X,13,z,4,3,'granite',fr(F,'dark'),None,'granite')
    hexa('dark',Y,3.3,7.2,z+3.1,z+3.3,0,2.2); t=block(x0,x1,y0,y1,z+4,6,2.9,7,6,'panel',ww=.84,wh=1.95,sill=.6,fr=fr(F,'dark'),mull=1,st=None)
    for k in range(8): hexa(tr(F,'metal'),Y,k*2-.07 if k else 0,k*2+.07,z+4,t+.6,0,.28)
    for k in range(7): u=13*k/6; hexa(tr(F,'metal'),X,max(0,u-.07),u+.07,z+4,t+.6,0,.28)
    cornice('metal',x0,x1,y0,y1,t+.3,.3,.3); flat(x0,x1,y0,y1,t+.3,'panel',.9,'metal'); box('panel',-5,1,0,5.5,t+.3,t+3); [box('dark',-5.02,1.02,-.02,5.5,t+.8+i*.4,t+.95+i*.4) for i in range(5)]; ac(4,2,t+.3,1.4); ac(4,4.6,t+.3,1.4)
    topper(F,x0,x1,y0,y1,t+.3)
    if F>1: planters(1,7,-7.4,3)
    street()
def b4c(F):
    ground(); z=1.2; x0,x1,y0,y1=-7.8,7.8,-2.5,7.4; box('stone',x0-.4,x1+.4,y0-.4,y1+.4,.1,z)
    t=block(x0,x1,y0,y1,z,2,4.1,7,4,'sand',ww=.42,wh=2.5,sill=.9,fr=fr(F,'dark'),trans=2,lintel='stone'); cornice('stone',x0,x1,y0,y1,z+4,.25,.12); cornice(tr(F,'stone'),x0,x1,y0,y1,t,.5,.4); flat(x0,x1,y0,y1,t+.5,'sand',.6,'stone')
    a,b,c=-4.6,4.6,y0-2.8; box('stone',a,b,c,y0,.1,z)
    for i in range(6): column('white' if F<3 else 'marble',a+.7+i*1.56,c+.5,z,t-.2,.42)
    P=side('y',a,b,y0,0); hexa('sand',P,0,9.2,t-.2,t+.7,0,2.9); hexa(tr(F,'stone'),P,-.2,9.4,t+.7,t+1,0,3.1); steps(side('y',a,b,c,0),0,9.2,.17,1.03,6)
    for u in(-2.6,0,2.6): door(side('y',u-1,u+1,y0+.25,0),1,1.4,z,3.3,'dark',u==0)
    q=t+.5; lathe('sand',0,2.4,[(3.9,q),(3.9,q+.7),(3.5,q+.8),(3.5,q+2.7),(3.8,q+2.8),(3.8,q+3.1)],32,False); lathe(tr(F,'copper'),0,2.4,[(3.6*cos(i*pi/20),q+3.1+3.5*sin(i*pi/20)) for i in range(10)]+[(.55,q+6.6)],36); lathe('sand',0,2.4,[(.55,q+6.5),(.55,q+7.4),(.7,q+7.5)],12); lathe('gold',0,2.4,[(.7,q+7.5),(.4,q+8),(.05,q+8.3),(.03,q+9.2),(0,q+9.2)],12)
    for i in range(16):
        g=2*pi*(i+.5)/16; r=3.56; d=.36; ux,uy=-sin(g),cos(g); X=lambda s,h:(r*cos(g)+ux*s,2.4+r*sin(g)+uy*s,h); pts=[X(-d,q+1),X(d,q+1),X(d,q+2.5),X(-d,q+2.5)]; face('g1',pts)
        if cos(g)-sin(g)>.6: WIN.append(pts)
    cone_tree(-6.4,-6,3.2,.65); cone_tree(6.4,-6,3.2,.65); hedge(-8.4,-5.4,-8.3,-7.6); hedge(5.4,8.4,-8.3,-7.6)
    if F>1: flowers(-8.2,-5.4,-7.4,-6.7); flowers(5.4,8.2,-7.4,-6.7)
    if F>2: flag(-7.2,y0+.7,t+.9,3.6,'fl1'); flag(7.2,y0+.7,t+.9,3.6,'gold')
    street()
def tower_top(F,x0,x1,y0,y1,t):
    cx,cy=(x0+x1)/2,(y0+y1)/2; box('panel',x0+2,x1-3,y0+2.5,y1-1.5,t,t+2.6); lathe('slab',cx,cy+.3,[(2.4,t+2.6),(2.4,t+2.8),(0,t+2.8)],28); lathe('awn',cx,cy+.3,[(1.7,t+2.83),(1.9,t+2.83)],28)
def b5a(F):
    ground(); z=.17; box('granite',-8,8,-6.6,7.6,z,z+3.4); Y,X=side('y',-8,8,-6.6,7.6),side('x',-8,8,-6.6,7.6); shop(lambda u,q,n:Y(u,q,n+.3),16,z,3.4,5,'granite',fr(F,'dark'),None,'granite',2); shop(lambda u,q,n:X(u,q,n+.3),14.2,z,3.4,4,'granite',fr(F,'dark'),None,'granite')
    x0,x1,y0,y1=-5.8,5.8,-4.8,6.4; q=z+3.4; flat(-8,8.3,-6.9,7.6,q,'granite',.5,tr(F),floor='grass'); t=block(x0,x1,y0,y1,q,9,2.85,4,4,'plasterw',ww=.72,wh=2,sill=.3,fr=fr(F),balc=lambda f,b:b in(0,3),bd=1.2)
    for P,W in((side('y',x0,x1,y0,y1),11.6),(side('x',x0,x1,y0,y1),11.2)): [hexa('tile',P,u-.2,u+.2,q,t+1,0,1.25) for u in(W/4,W*3/4)]
    cornice(tr(F,'slab'),x0,x1,y0,y1,t,.35,.4); flat(x0,x1,y0,y1,t+.3,'tile',.9,tr(F)); tower_top(F,x0,x1,y0,y1,t+.3)
    for x in(-7,-3,3,7): cone_tree(x,-5.9,1.8,.45,q+.1)
    for y in(-2,2,6): cone_tree(7.2,y,1.8,.45,q+.1)
    topper(F,x0,x1,y0,y1,t+.3); street()
def b5b(F):
    ground(); z=.17; x0,x1,y0,y1=-8,8,-7,7.6; Y,X=side('y',x0,x1,y0,y1),side('x',x0,x1,y0,y1); core('sand',x0,x1,y0,y1,z,z+4.2); shop(Y,16,z,4.2,5,'stone',fr(F,'dark'),'awn',tr(F,'dark'),2); shop(X,14.6,z,4.2,5,'stone',fr(F,'dark'),'awn',tr(F,'dark'))
    cornice('stone',x0,x1,y0,y1,z+4.2,.3,.2); a=z+4.5; t=block(x0,x1,y0,y1,a,4,3.1,8,7,'sand',ww=.46,wh=1.95,sill=.65,fr=fr(F,'dark'),trans=1,lintel='stone')
    for P,W,n in((Y,16,8),(X,14.6,7)): [hexa('stone',P,max(0,u-.16),min(W,u+.16),a,t,0,.16) for u in(W*k/n for k in range(n+1))]
    cornice(tr(F,'stone'),x0,x1,y0,y1,t,.45,.5); flat(x0,x1,y0,y1,t+.45,'sand',.7,'stone'); p0,p1,r0,r1=-5.2,5.2,-3.9,5.6; b=t+.45
    u=block(p0,p1,r0,r1,b,3,3,5,5,'sand',ww=.46,wh=1.9,fr=fr(F,'dark'),trans=1,lintel='stone'); cornice(tr(F,'stone'),p0,p1,r0,r1,u,.4,.4); hip(tr(F,'copper'),p0,p1,r0,r1,u+.4,3,.05,.35)
    cbox('sand',0,.8,2.4,2.4,u+3.2,u+5.6); cbox(tr(F,'stone'),0,.8,2.8,2.8,u+5.6,u+5.85); hip(tr(F,'copper'),-1.2,1.2,-.4,2,u+5.9,2.2,.1); lathe('gold',0,.8,[(.1,u+8),(.03,u+9.6),(0,u+9.6)],8)
    for k in(0,1):
        C=side('xy'[1-k],-1.2,1.2,-.4,2); c=[(1.2+.85*cos(i*pi/12),u+4.45+.85*sin(i*pi/12)) for i in range(24)]; face('clock',[C(*q_,.03) for q_ in c]); hexa('dark',C,1.16,1.24,u+4.45,u+5.1,.04,.07); hexa('dark',C,1.2,1.65,u+4.41,u+4.49,.04,.07)
    for i in range(4): flag(x0+1.5+i*4.3,y0+.4,t+1.2,2.7,('fl0','fl1','gold','awn')[i]) if F>1 or i in(0,3) else 0
    topper(min(F,2),x0,x1,y0,y1,t+.45); street()
def b5c(F):
    ground(); z=1; box('stone',-8.6,8.6,-7.6,8.4,.1,z); steps(side('y',-5,5,-7.6,0),0,10,.17,.83,4,.3)
    x0,x1,y0,y1=-8,8,-3.5,8; t=block(x0,x1,y0,y1,z,2,4.6,8,5,'marblew',ww=.36,wh=3,sill=.9,fr=fr(F,'dark'),trans=2,lintel='stone'); cornice(tr(F,'stone'),x0,x1,y0,y1,t,.55,.45); flat(x0,x1,y0,y1,t+.55,'marblew',.6,'stone')
    for i in range(10): column('white' if F<3 else 'marble',-7.2+i*1.6,y0-2.2,z,t-.1,.42)
    P=side('y',x0,x1,y0,0); hexa('marblew',P,0,16,t-.1,t+.55,0,2.8); hexa(tr(F,'stone'),P,-.2,16.2,t+.55,t+.85,0,3); pediment('marblew',side('y',-4.4,4.4,y0,0),0,8.8,t+1.1,2.2,-1.5,2.9)
    for u in(-3.2,0,3.2): door(side('y',u-1,u+1,y0+.25,0),1,1.5,z,3.8,'dark',u==0)
    q=t+.55; u0,u1,v0,v1=-4.6,4.6,0,7; b=block(u0,u1,v0,v1,q,2,3.6,5,4,'marblew',ww=.5,wh=2.5,sill=.6,fr=fr(F,'dark'),trans=1); cornice(tr(F,'stone'),u0,u1,v0,v1,b,.45,.35)
    lathe('marblew',0,3.5,[(3.4,b+.4),(3.4,b+1.4),(3.6,b+1.5)],32,False); lathe('glassroof' if F<3 else 'gold',0,3.5,[(3.4*cos(i*pi/20),b+1.5+4.2*sin(i*pi/20)) for i in range(10)]+[(0,b+5.7)],24,False)
    for i in range(24): g=2*pi*i/24; [face('metal',[(3.44*cos(j*pi/20)*cos(g+e),3.5+3.44*cos(j*pi/20)*sin(g+e),b+1.52+4.24*sin(j*pi/20)) for j,e in((k,-.02),(k,.02),(k+1,.02),(k+1,-.02))]) for k in range(9)]
    lathe('gold',0,3.5,[(.3,b+5.7),(.1,b+6.3),(.03,b+7.8),(0,b+7.8)],10)
    if F>1: flowers(-8.3,-5.3,-8.4,-7.7); flowers(5.3,8.3,-8.4,-7.7)
    if F>2: flag(-7.3,y0+.7,t+1,3.6,'fl1'); flag(7.3,y0+.7,t+1,3.6,'gold')
    street()
def b6a(F):
    ground(); z=.17; X0,X1,Y0,Y1=-8,8,-7,7.8; core('granite',X0,X1,Y0,Y1,z,z+4); shop(side('y',X0,X1,Y0,Y1),16,z,4,5,'granite',fr(F,'dark'),None,'granite',2); shop(side('x',X0,X1,Y0,Y1),14.8,z,4,4,'granite',fr(F,'dark'),None,'granite'); q=z+4; flat(X0,X1,Y0,Y1,q,'granite',.5,tr(F),floor='grass')
    x0,x1,y0,y1=-5.6,5.6,-4.8,6; t=block(x0,x1,y0,y1,q,11,2.75,4,4,'plasterw',ww=.76,wh=2.05,sill=.25,fr=fr(F),balc=lambda f,b:b in(0,3) or f==10,bd=1.1);
    for P,W in((side('y',x0,x1,y0,y1),11.2),(side('x',x0,x1,y0,y1),10.8)): [hexa(m,P,u-w,u+w,q,t+1,0,1.2) for u,w,m in((W/4,.2,'bronze'),(W*3/4,.2,'bronze'),(W/2,.09,'metal'))]
    cornice(tr(F,'slab'),x0,x1,y0,y1,t,.4,.6); a0,a1,b0,b1=-4,4,-3.2,4.6; w=block(a0,a1,b0,b1,t+.4,2,3.1,3,3,'panel',ww=.86,wh=2.5,sill=.2,fr=fr(F,'dark'),st=None); flat(x0,x1,y0,y1,t+.35,'slab',.7,tr(F),floor='planks'); cornice(tr(F,'bronze'),a0,a1,b0,b1,w,.4,.8); flat(a0,a1,b0,b1,w+.4,'panel',.4,tr(F)); lathe('gold' if F>2 else 'metal',0,1,[(.2,w+.4),(.06,w+4),(.02,w+6.5),(0,w+6.5)],8)
    for x in(-5,-1.7,1.7,5): cone_tree(x,y0+.9,1.5,.35,t+.4)
    for x in(-7,-3.4,3.4,7): cone_tree(x,-6.1,2,.5,q+.1)
    for y in(-2,2,6): tree(7,y,3,.9,q+.05,500)
    if F>1: hedge(x0+.5,x1-.5,y0+.4,y0+.8,.9,t+.4)
    street()
def b6b(F):
    ground(); z=.17; T=[(-7.4,7.4,-6.6,7.4,5),(-6.2,6.2,-5.4,6.4,5),(-4.8,4.8,-4,5.2,4)]; x0,x1,y0,y1,_=T[0]; core('granite',x0,x1,y0,y1,z,z+4.4); shop(side('y',x0,x1,y0,y1),14.8,z,4.4,4,'granite',fr(F,'dark'),None,'granite',1); shop(side('x',x0,x1,y0,y1),14,z,4.4,4,'granite',fr(F,'dark'),None,'granite'); t=z+4.4
    for i,(x0,x1,y0,y1,n) in enumerate(T):
        nx,ny=round((x1-x0)/1.55),round((y1-y0)/1.55); b=t; t=block(x0,x1,y0,y1,b,n,2.65,nx,ny,'curtain',ww=.92,wh=2.1,sill=.45,fr='metal',mull=0,st=None)
        for P,W,k in((side('y',x0,x1,y0,y1),x1-x0,nx),(side('x',x0,x1,y0,y1),y1-y0,ny)): [hexa(tr(F,'metal'),P,max(0,W*j/k-.05),W*j/k+.05,b,t+.7,0,.22) for j in range(0,k+1,1)]
        cornice(tr(F,'metal'),x0,x1,y0,y1,t+.3,.18,.24); flat(x0,x1,y0,y1,t,'curtain',.6,'metal')
        if F>1 and i<2: hedge(x0+.4,x1-.4,y0+.35,y0+.8,.8,t+.05); hedge(x1-.8,x1-.35,y0+.9,y1-.4,.8,t+.05)
    box('panel',-3,3,-1.8,3.6,t,t+2.4); lathe('metal',0,.8,[(.5,t+2.4),(.3,t+4),(.09,t+6),(.03,t+10),(0,t+10)],10); lathe('red',0,.8,[(0,t+10),(.14,t+10.12),(0,t+10.25)],8); planters(-7,7,-7.7,4) if F>1 else 0; street()
def b6c(F):
    ground(); z=.17; T=[(8,-7,7.6,1,4.6,8,7),(6.6,-5.4,6.8,4,2.8,7,6),(5.2,-3.8,5.8,5,2.8,5,5),(3.7,-2.2,4.4,4,2.8,3,3)]; t=z
    for i,(w,y0,y1,n,fh,nx,ny) in enumerate(T):
        P,Q=side('y',-w,w,y0,y1),side('x',-w,w,y0,y1); b=t
        if i==0: core('sand',-w,w,y0,y1,z,z+fh); shop(P,2*w,z,fh,5,'stone',fr(F,'dark'),None,tr(F,'bronze'),2); shop(Q,y1-y0,z,fh,5,'stone',fr(F,'dark'),None,tr(F,'bronze')); t=z+fh
        else: t=block(-w,w,y0,y1,b,n,fh,nx,ny,'sand',ww=.5,wh=1.95,sill=.45,fr=fr(F,'dark'),st=None)
        if i:
            for S,W,k in((P,2*w,nx),(Q,y1-y0,ny)): [hexa('stone',S,max(0,W*j/k-.17),min(W,W*j/k+.17),b,t+(1.5 if j in(0,k) else .95),0,.24) for j in range(k+1)]; [hexa('bronze' if F<3 else 'gold',S,W*(j+.5)/k-W/k*.25,W*(j+.5)/k+W/k*.25,b+f*fh+.02,b+f*fh+.42,-.02,.05) for j in range(k) for f in range(n)]
        cornice(tr(F,'stone'),-w,w,y0,y1,t,.4,.22); flat(-w,w,y0,y1,t+.3,'sand',.7,tr(F,'stone'))
        if F>1 and i<3: hedge(-w+.4,w-.4,y0+.4,y0+.95,.8,t+.35)
    c=1.1; t+=.4; m='copper' if F<3 else 'gold'; cbox('sand',0,c,4.6,4.6,t,t+2.6); cbox(tr(F,'stone'),0,c,5,5,t+2.6,t+2.9)
    for k in(0,1): S=side('xy'[1-k],-2.3,2.3,c-2.3,c+2.3); window(lambda u,q,n:S(u,q,n+.24),.9,3.7,t+.4,t+2.2,'gold',3,0)
    lathe(m,0,c,[(3,t+2.9),(2.1,t+4.6),(1.4,t+6),(.8,t+7.6),(.35,t+9),(.12,t+10.5),(.03,t+13),(0,t+13)],4,False,pi/4); planters(-7,7,-7.9,4) if F>1 else 0; street()
def park(F):
    ground('grass'); box('walk',-1,1,-8.6,8.6,.1,.19); box('walk',-8.6,8.6,-1,1,.1,.19); lathe('walk',0,0,[(3.4,.19),(0,.195)],28,False)
    lathe('stone',0,0,[(2.3,.19),(2.3,.75),(2,.75),(2,.5)],32,False); lathe('water',0,0,[(2,.58),(0,.58)],28); lathe('stone',0,0,[(.3,.5),(.2,1.4),(1,1.65),(1,1.75),(.2,1.7),(.13,2.4),(.5,2.55),(0,2.6)],20); lathe('water',0,0,[(.5,2.62),(.75,2.3),(.95,1.78)],24)
    for x,y,h in((-5.5,-5.2,5),(5.4,5.4,6.2),(-5.6,5.2,5.8),(6.4,-5.6,4.4),(2.8,6.6,4.6),(-3,-6.8,4)): tree(x,y,h,h*.33)
    flowers(1.6,4.2,-3.6,-1.6); flowers(-4.2,-1.6,1.6,3.6); hedge(-8.4,-1.4,-8.4,-7.9,.6); hedge(1.4,8.4,-8.4,-7.9,.6)
    for x in(-3.3,3.3): cbox('wood',x,-1.7,1.6,.45,.5,.58); [cbox('dark',x+s*.6,-1.7,.08,.4,.17,.5) for s in(-1,1)]
    street(False,False)
def lot(F):
    """目標に届かなかった日、まだ来ていない日の区画"""
    ground('grass'); tree(-5,4.6,5.4,1.8); tree(4.8,5.4,4.6,1.5); tree(-6,-3.6,4,1.3); street(False,False)
SEED=1
DEF={'10':b10,'20':b20,'3a':b3a,'3b':b3b,'3c':b3c,'4a':b4a,'4b':b4b,'4c':b4c,'5a':b5a,'5b':b5b,'5c':b5c,'6a':b6a,'6b':b6b,'6c':b6c,'park':park,'lot':lot}
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'meisho.py'),encoding='utf8').read(),'meisho.py','exec'))

# ---------- 材質 ----------
def mk(name,light):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); I=b.inputs; L=nt.links
    def flat_(c,r=.6,me=0,coat=0,spec=.5): I['Base Color'].default_value=lin(c); I['Roughness'].default_value=r; I['Metallic'].default_value=me; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.02; I['Specular IOR Level'].default_value=spec
    def tex(t,size,tint='ffffff',ns=1,val=1,sat=1,metal=0):
        uv=nt.nodes.new('ShaderNodeUVMap'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/size,)*3; L.new(uv.outputs[0],mp.inputs[0])
        def im(k,cs):
            n=nt.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(f'{TEX}/{t}_{k}_1k.jpg',check_existing=True); n.image.colorspace_settings.name=cs; L.new(mp.outputs[0],n.inputs[0]); return n.outputs[0]
        hs=nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=sat; hs.inputs['Value'].default_value=val; L.new(im('diff','sRGB'),hs.inputs['Color'])
        mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L.new(hs.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=lin(tint)
        # 雨だれや日焼けのような、大きなむら
        no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.35; no.inputs['Detail'].default_value=5; tc=nt.nodes.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],no.inputs[0]); rp=nt.nodes.new('ShaderNodeMapRange'); rp.inputs[1].default_value=.3; rp.inputs[2].default_value=.7; rp.inputs[3].default_value=.82; rp.inputs[4].default_value=1.06; L.new(no.outputs[0],rp.inputs[0])
        m2=nt.nodes.new('ShaderNodeMix'); m2.data_type='RGBA'; m2.blend_type='MULTIPLY'; m2.inputs[0].default_value=1; L.new(mx.outputs[2],m2.inputs[6]); L.new(rp.outputs[0],m2.inputs[7]); L.new(m2.outputs[2],I['Base Color'])
        L.new(im('rough','Non-Color'),I['Roughness']); nm=nt.nodes.new('ShaderNodeNormalMap'); nm.inputs[0].default_value=ns; nm.uv_map='UVMap'; L.new(im('nor_gl','Non-Color'),nm.inputs[1]); L.new(nm.outputs[0],I['Normal']); I['Metallic'].default_value=metal
    def emit(c,s): I['Emission Color'].default_value=lin(c); I['Emission Strength'].default_value=s
    T={'brick':('red_brick_03',2.2,'ffeee6',1,1.55,1.1),'plasterw':('white_plaster_02',3,'fffaf0',.6,1.12,.6),'plasterb':('beige_wall_001',3,'fff4e2',.6,1.25,.8),'plastery':('white_plaster_02',3,'f7dfae',.6,1.2,.7),'stone':('white_plaster_02',3,'e9e0d0',.6,1.05,.4),'granite':('white_plaster_02',2.5,'8b8f98',.5,.95,.3),
       'sand':('large_sandstone_blocks',4.2,'fff0d8',.6,2.5,.7),'marblew':('marble_01',4,'fffdf8',.3,1.35,.3),'marble':('marble_01',2,'fff2d8',.3,1.4,.5),'slab':('white_plaster_02',3,'eeeeea',.4,1.05,.2),'tile':('white_plaster_02',2.4,'b08a6c',.5,1,.5),'claytile':('clay_roof_tiles_02',2.6,'ffffff',1.2,1.25,1.1),'slate':('roof_slates_03',2.6,'d5dcec',1.2,1.2,.8),'roofm':('grey_roof_tiles_02',2.6,'ffffff',1,1.1,.5),
       'asphalt':('asphalt_02',4,'d6d8e0',.5,.95,.4),'walk':('large_square_pattern_01',3,'fffaf2',.6,1.35,.5),'pave':('large_square_pattern_01',5,'f4e6d2',.6,1.2,.6),'curb':('concrete_wall_003',3,'ffffff',.3,1.35,.2),'grass':('sparse_grass',4,'a6d56a',.7,2.1,.25),'planks':('weathered_brown_planks',2,'ffffff',1,1.2,1),'bitumen':('bitumen',3,'ffffff',.5,1.5,.3),
       'rfG':('roof_slates_03',2.6,'5fb54a',1.2,1.7,.5),'rfP':('roof_slates_03',2.6,'ff86ae',1.2,2,.3),'rfB':('roof_slates_03',2.6,'3f8dff',1.2,1.7,.4),'kawara':('grey_roof_tiles_02',2.6,'8f9db2',1,1.1,.4),'grassg':('sparse_grass',4,'86d94a',.7,2.3,.4),'ivory':('white_plaster_02',3,'fff6df',.4,1.25,.5),'goldp':('large_square_pattern_01',3,'ffd36b',.5,1.6,.6),'sand0':('large_sandstone_blocks',5,'d9d8d4',1,2.1,.3),'rock':('concrete_wall_003',5,'b5a793',1.2,1,.6),'copper0':('white_plaster_02',2,'6fae98',.5,1,.9)}
    F_={'trim':('efe9dc',.55),'white':('f2f1ec',.45),'frame':('4a4d52',.35,.6),'dark':('24272c',.4,.3),'wood':('6d4427',.5),'woodg':('23423a',.42,0,.3),'shut':('3f6476',.5),'metal':('b9bec4',.32,.9),'gold':('ffd27a',.2,1),'goldm':('ffd27a',.25,1),'bronze':('8a6137',.3,.9),'copper':('6fae98',.5,.15),'panel':('d3d6d8',.4,.1),'curtain':('6d8596',.2,.6),'sign':('1f3a5c',.4),'awn':('b8322e',.7),'red':('ff2010',.4),
        'bark':('4d3a2b',.9),'leaf0':('2c4a1c',.6),'leaf1':('48702a',.55),'leaf2':('6f9638',.5),'hedge':('24401a',.8),'fl0':('d8344a',.6),'fl1':('3f63c8',.6),'fl2':('ffd34d',.6),'car0':('b3202a',.3,.2,1),'car1':('e9eaec',.3,.1,1),'car2':('27406e',.3,.4,1),'car3':('70767d',.3,.6,1),'cargl':('10161c',.04,0,1),
        'g0':('1b2a36',.03,.0,1,1),'g1':('b9ae98',.5,0,1,1),'g2':('3b4e5c',.05,0,1,1),'g3':('7f786a',.4,0,1,1),'shopg':('5d4a33',.3,0,1,1),'railg':('b8cfd8',.05),'glassroof':('7fa7b8',.05,.3,1,1),'water':('5fa3b8',.03,0,1),'clock':('fffbe9',.4),'bulb':('fff0cf',.4),
        'goldb':('ffc02e',.3,.45),'petal':('f59dbd',.9),'pk0':('e0709b',.6),'pk1':('f7a3c2',.55),'pk2':('ffd3e2',.5),'gd0':('b9791a',.6),'gd1':('e0a52a',.55),'gd2':('ffd45c',.5),'pool':('1fa3d8',.04,0,1),'sea':('17618f',.12,0,.6),'spray':('f4fbff',.5),'goldf':('d9a545',.35,.8),'gdgl':('c98f2e',.12,.75),'gdg2':('ffd98a',.12,.6),'red0':('a8140f',.35,0,.4),'ylw':('f5b81f',.35,0,.8),'blu':('2566c4',.35,0,.8),'grn':('2f9a55',.35,0,.8),'prp':('8646b8',.35,0,.8),'org':('ee7a22',.35,0,.8),'prpw':('43206e',.4,.1,.5),'page':('fbf4e2',.7),'reel':('fffdf5',.3),'starm':('ffc629',.25,.35),'cloudm':('8d97ab',1),'lens':('fff3c0',.1),
        'bk0':('a02a2e',.45),'bk1':('1f4e86',.45),'bk2':('2c6e4c',.45),'bk3':('c98a2b',.45),'bk4':('5c3a78',.45),'bk5':('d8cdb4',.5),'blA':('fff2b8',.3),'blB':('ffe08a',.3),
        'neP':('ff2fa0',.3),'neC':('19d3ff',.3),'neY':('ffd21f',.3),'neR':('ff2a2a',.3),'neG':('2bea6a',.3),'neB':('3a6bff',.3),'neW':('ffffff',.3),'neR7':('e8121c',.3)}
    if name in T: tex(*T[name])
    else: flat_(*F_[name])
    if name=='railg': I['Alpha'].default_value=.42
    if name.startswith('leaf'): I['Subsurface Weight'].default_value=0; I['Transmission Weight'].default_value=0
    NE={'neP':'ff2fa0','neC':'19d3ff','neY':'ffd21f','neR':'ff2a2a','neG':'2bea6a','neB':'3a6bff','neW':'fff4e0','neR7':'ff1c20'}
    if not light and name in NE: emit(NE[name],.75)
    if light:
        W={**{k:(c,1.5) for k,c in NE.items()},'blA':('ffe9a8',4 if PH!=1 else .15),'blB':('ffe9a8',4 if PH!=0 else .15),'starm':('ffc629',1),'lens':('fff0b0',8),'gdgl':('ffb347',.16),'gdg2':('ffd68a',.9),'reel':('fff3d8',.55),'page':('fff0d0',.12),'g0':('ffa44a',.55),'g1':('ffca80',.95),'g2':('ff9a40',.32),'g3':('ffd9a0',.75),'shopg':('ffcf8a',1),'glassroof':('ffd592',.5),'clock':('fff0c4',.9),'bulb':('ffe0a8',30),'red':('ff1808',25)}
        if name in W: emit(*W[name])
    return m

def star():
    """いちばん上に、こちらを向いた金の星"""
    x,y,z=max((q for m,(v,_) in G.items() for q in v if abs(q[0])<4.6 and abs(q[1])<4.6),key=lambda q:q[2]); t=[q for m,(v,_) in G.items() for q in v if q[2]>z-.02 and abs(q[0])<8 and abs(q[1])<8]; x,y=(sum(q[i] for q in t)/len(t) for i in(0,1)); r=2.8; z+=r*.9; e=Vector((1,1,0))/math.sqrt(2); n=Vector((1,-1,.9)).normalized(); u=n.cross(e); c=Vector((x,y,z)); p=[c+(e*cos(pi/2+i*pi/5)+u*sin(pi/2+i*pi/5))*(r if i%2==0 else r*.45) for i in range(10)]
    if (n.cross(e)).z<0: p=[c+(e*cos(pi/2+i*pi/5)-u*sin(pi/2+i*pi/5))*(r if i%2==0 else r*.45) for i in range(10)]
    for i in range(10): a,b=p[i],p[(i+1)%10]; face('starm',[tuple(a),tuple(b),tuple(c+n*.7)]); face('starm',[tuple(a),tuple(b),tuple(c-n*.7)])
PH=None
def build(name,light):
    """light: False 昼 / True 明かり / 0,1 電球を交互に点滅させた明かり(遊技場)"""
    global R,LV,SEED,TILE,DW,PXW,PH
    PH=light if light is not False and light is not True else None; sfx='' if light is False else 'L' if light is True else 'LM'[light]; light=light is not False; TEXTS.clear()
    bpy.ops.wm.read_factory_settings(use_empty=True); G.clear(); WIN.clear(); LAMPS.clear(); k,_,f=name.partition('_'); SEED=sum(map(ord,k)); R=random.Random(SEED); TILE=SIZE.get(k,24.); DW=TILE*math.sqrt(2); PXW={24.:960,48.:1280,72.:1920,12.:480}[TILE]; LV=int(f or 1) if TILE==24 and k not in('lot','park') else 0; DEF[k]({1:1,2:2,3:1,4:1,5:3}.get(LV,1))
    if LV==5: star()
    sc=bpy.context.scene; top=0; up=Vector((-sin(ELEV)/math.sqrt(2),sin(ELEV)/math.sqrt(2),cos(ELEV)))
    for mn,(v,fs) in G.items():
        me=bpy.data.meshes.new(mn); me.from_pydata(v,[],[f for f,_ in fs]); me.polygons.foreach_set('use_smooth',[s for _,s in fs]); uv=me.uv_layers.new(name='UVMap').data
        for p in me.polygons:
            n=p.normal; t=Vector((1,0,0)) if abs(n.z)>.97 else Vector((0,0,1)).cross(n).normalized(); b=Vector((0,1,0)) if abs(n.z)>.97 else n.cross(t)
            for li in p.loop_indices: c=me.vertices[me.loops[li].vertex_index].co; uv[li].uv=(c.dot(t),c.dot(b))
        if mn=='cloudm': bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.002); bm.to_mesh(me); bm.free()
        me.materials.append(mk(mn,light)); sc.collection.objects.link(bpy.data.objects.new(mn,me)); top=max(top,max(Vector(q).dot(up) for q in v))
    for t,mn,x,y,z,sz,fc,ex in TEXTS:
        cu=bpy.data.curves.new('t','FONT'); cu.body=t; cu.size=sz; cu.extrude=ex; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.font=bpy.data.fonts.load('C:/Windows/Fonts/YuGothB.ttc',check_existing=True); cu.offset=sz*.004; cu.materials.append(bpy.data.materials.get(mn) or mk(mn,light)); o=bpy.data.objects.new('t',cu); o.location=(x,y,z); o.rotation_euler=(pi/2,0,{'y':0,'x':pi/2,'c':pi/4}[fc]); sc.collection.objects.link(o)
    # カメラ。ひし形の下の角が絵の下端に来る
    dh=DW*sin(ELEV); full=dh/2+max(dh/2,top+.3)
    r=sc.render; r.resolution_x=PXW; r.resolution_y=2*round(PXW*full/DW/2); d=Vector((cos(ELEV)/math.sqrt(2),-cos(ELEV)/math.sqrt(2),sin(ELEV))); up=Vector((-sin(ELEV)/math.sqrt(2),sin(ELEV)/math.sqrt(2),cos(ELEV))); right=Vector((1,1,0))/math.sqrt(2)
    cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.sensor_fit='HORIZONTAL'; cam.ortho_scale=DW; cam.clip_end=500; o=bpy.data.objects.new('c',cam); sc.collection.objects.link(o); sc.camera=o; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.location=d*200+up*(full/2-dh/2)
    pr=lambda p:(round(.5+Vector(p).dot(right)/DW,4),round(1-(Vector(p).dot(up)+dh/2)/full,4))
    json.dump({'h':round(full/DW,4),'base':round(1-dh/2/full,4),'win':[[pr(p) for p in w] for w in WIN]},open(f'{OUT}/{name}.json','w'))
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=next(n for n in nt.nodes if n.type=='BACKGROUND')
    if light:
        bg.inputs[1].default_value=0
        for x,y,z,p,c in LAMPS: l=bpy.data.lights.new('l','POINT'); l.energy=p; l.color=c; l.shadow_soft_size=.15; q=bpy.data.objects.new('l',l); q.location=(x,y,z); sc.collection.objects.link(q)
    else:
        e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(f'{TEX}/kloofendal_48d_partly_cloudy_puresky_2k.hdr'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.radians(120)); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1.05
        l=bpy.data.lights.new('s','SUN'); l.energy=4.8; l.color=(1,.9,.76); l.angle=math.radians(2.5); q=bpy.data.objects.new('s',l); q.rotation_euler=Vector((-.45,-.85,.95)).to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(q)
    r.engine='CYCLES'; r.film_transparent=not light; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGB' if light else 'RGBA'
    c=sc.cycles; c.samples=SPP; c.use_denoising=True; c.device='GPU'; c.max_bounces=6; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices()
    for v in p.devices: v.use=v.type=='OPTIX'
    sc.view_settings.view_transform='Standard' if light else 'AgX'
    if not light: sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.45
    r.filepath=f'{OUT}/{name}{sfx}.png'; bpy.ops.render.render(write_still=True)
for nm in NAMES:
    for li in((False,) if MODE=='day' else (True,) if MODE=='light' else (0,1) if MODE=='blink' else (False,True)): build(nm,li)
    print('OK',nm,len(WIN),flush=True)
