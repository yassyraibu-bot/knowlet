"""泉の包み4枚。python tsutsumi.py 場面(w0 水の底 w1 引き上げて結んである w2 開いて空の財布 w3 開いて中身) 大きさ 回数
四角い布1枚を、包んだ形と広げた形の両方に変形して使うので、ふちの模様がつながる。形も模様も計算で作り、外の素材は使わない"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
K=sys.argv[1]; Q=float(sys.argv[2]) if len(sys.argv)>2 else 1; N=int(sys.argv[3]) if len(sys.argv)>3 else 40
import bg; from bg import *
H=os.path.dirname(os.path.abspath(__file__))+'/hd/'; bg.OUT=H
T=lambda a,n,sc=1.5,r=.9:tmat(a,n,sc,rough=r)
reset(); UW=K=='w0'; OP=K in('w2','w3')
def prin(m): return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
# ---- 布。藍に、白い刺し子の点と、ふちの二本線
def clothimg(n=224):
    P=hx('2a3a66','31436f','26345c','3a4d7c'); a=P[rng.choice(4,(n,n),p=(.35,.35,.2,.1))]; y,x=np.mgrid[0:n,0:n]
    a=a*(1+.07*((x+y)%2)[...,None]-.03); d=np.minimum(np.minimum(x,n-1-x),np.minimum(y,n-1-y)); c=hx('e6dcc0')[0]; gd=hx('c89a4c')[0]
    u,v=(x-8)%16,(y-8)%16; s=(((u==7)&(abs(v-7)<=2))|((v==7)&(abs(u-7)<=2)))&(d>16); a[s]=c*.86
    a[(d>=4)&(d<=5)]=gd; a[(d>=9)&(d<=10)]=c; a[(d==13)&((x+y)%4<2)]=c*.9; return a.clip(0,1)
def cloth(f,n=230):
    """f(x,y)=布の上の点(-1〜1)を、空間の点へ"""
    t=np.linspace(-1,1,n); v=[f(x,y) for y in t for x in t]; F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]
    m=tmat(clothimg(),'cloth',proj='UV',rough=.92); b=prin(m); b.inputs['Sheen Weight'].default_value=.35; b.inputs['Sheen Roughness'].default_value=.4
    o=add(v,F,m); u=o.data.uv_layers.new(); L=np.empty(len(o.data.loops),'i4'); o.data.loops.foreach_get('vertex_index',L); uv=np.stack([(L%n)/(n-1),(L//n)/(n-1)],1).astype('f4'); u.data.foreach_set('uv',uv.ravel())
    k=o.modifiers.new('s','SOLIDIFY'); k.thickness=.022; k.offset=0; return o
KS=np.array([0,.2,.38,.52,.66,.77,.85,.92,1.0,1.12,1.26,1.42]); KR=np.array([0,.8,1.24,1.36,1.16,.76,.34,.27,.52,.92,1.25,1.5]); KZ=np.array([.03,.03,.24,.66,1.12,1.42,1.6,1.74,2.0,2.26,2.34,2.16])
from scipy.interpolate import PchipInterpolator as PI
fr,fz=PI(KS,KR),PI(KS,KZ); _s=np.linspace(0,1.42,800); _r,_z=fr(_s),fz(_s)
def bag(x,y):
    s=math.hypot(x,y); th=math.atan2(y,x); i=min(799,int(s/1.42*799)); r,z=_r[i],_z[i]
    w=.34*abs(sin(4.5*th+.6+.5*sin(2*th)))+.3*abs(sin(7*th+1.9))+.2*sin(13*th+.4)+.16*sin(23*th+s*3); w-=.42
    k=np.interp(s,[0,.35,.6,.8,.87,.95,1.1,1.42],[0,.015,.07,.3,.42,.42,.24,.16]); r=r*(1+k*w)
    nz=noise.noise(Vector((cos(th)*1.3,sin(th)*1.3,z*1.2+4))); nb=noise.noise(Vector((cos(th)*2.8,sin(th)*2.8,z*2.2+9)))
    q=min(1,s/.4)*max(0,1-max(0,s-.6)/.2); r*=1+q*(.1*nz+.035*nb)
    if s>.92: z+=(s-.92)*(.5*w+.3*sin(3*th+1.2))
    return Vector((r*cos(th+.35),r*sin(th+.35)*.94,z))
def surf(x,z):
    """包みの前の面の y"""
    i=np.argmin(abs(_z[:420]-z)+(_s[:420]<.38)*9); r=_r[i]*1.07; return -math.sqrt(max(.02,r*r-x*x))*.94
# ---- ひも。3本の細い糸をより合わせる
def rope(P,R=.07,tw=2.6,col=('b8432e','cf5b3c','a83a2a'),dens=46):
    P=[Vector(p) for p in P]; L=[0]
    for a,b in zip(P,P[1:]): L.append(L[-1]+(b-a).length)
    n=max(8,int(L[-1]*dens)); A=np.array(P); S=np.linspace(0,L[-1],n); C=[Vector([float(np.interp(s,L,A[:,k])) for k in range(3)]) for s in S]
    for _ in range(3): C=[C[0]]+[(C[i-1]+C[i]*2+C[i+1])/4 for i in range(1,n-1)]+[C[-1]]
    d=[(C[min(i+1,n-1)]-C[max(i-1,0)]).normalized() for i in range(n)]; u=d[0].orthogonal().normalized(); fr_=[]
    for i in range(n): u=(u-d[i]*u.dot(d[i])).normalized(); fr_.append((u.copy(),d[i].cross(u)))
    for j in range(3):
        m=T(noisy([col[j],col[j],col[(j+1)%3]],32,32,cl=1),'rp',9,.75); q=[C[i]+fr_[i][0]*R*.52*cos(S[i]/R/tw+j*2*pi/3)+fr_[i][1]*R*.52*sin(S[i]/R/tw+j*2*pi/3) for i in range(n)]; tube(m,q,R*.56,8)
def knot(o,F,sz=1,R=.07):
    """三つ葉結び。o=まん中 F(x,z)=面の上の点"""
    for a,L,W in((pi/2,.84,.36),(pi/2+2.0,.92,.37),(pi/2-2.0,.92,.37)):
        P=[]
        for i in range(61):
            t=i/60; l=L*(1-cos(2*pi*t))/2; w=W*sin(2*pi*t)*sin(pi*t)**.5*1.15; x=(l*cos(a)-w*sin(a))*sz; z=(l*sin(a)+w*cos(a))*sz; P.append(F(x,z,.1+.1*sin(pi*t)))
        rope(P,R)
    for k,(a0,r) in enumerate(((.3,.13),(2.3,.15),(4.2,.13))): rope([F(r*sz*cos(a0+q*.22)*(1.15 if k%2 else .8),r*sz*sin(a0+q*.22)*(.8 if k%2 else 1.15),.17+.05*k) for q in range(29)],R)
def tassel(p,d=(0,0,-1),n=26,l=.34):
    d=Vector(d).normalized(); p=Vector(p); ell(mat('a83a2a',0,.8),p,.1); rope([p+d*.06+d.orthogonal()*.09*cos(a)+d.cross(d.orthogonal())*.09*sin(a) for a in [i*.5 for i in range(14)]],.022,col=('d8a850','c89a4c','e6bc68'))
    for i in range(n):
        q=d.orthogonal()*rng.normal()*.05+d.cross(d.orthogonal())*rng.normal()*.05; tube(mat(('b8432e','cf5b3c','a83a2a')[i%3],0,.85),[p+q*.6,p+d*l*.5+q*1.3,p+d*l*rng.uniform(.9,1.08)+q*1.9],[.018,.018,.012],5)
def stone_(x,y,s,pal,z=0,seed=0): rock(pal[seed%len(pal)],(x,y,z+s*.2),(s*rng.uniform(1,1.5),s*rng.uniform(.8,1.2),s*.72),seed,(0,0,rng.uniform(0,3)),.14,4)
def smooth(o,l=2):
    k=o.modifiers.new('s','SUBSURF'); k.levels=k.render_levels=l
    for p in o.data.polygons: p.use_smooth=True
def pebble(x,y,s,m,z=0):
    sd=rng.uniform(0,99); o=ell(m,(x,y,z+s*.18),(s*rng.uniform(.8,1.3),s*rng.uniform(.7,1),s*.5),Matrix.Rotation(rng.uniform(0,3),3,'Z'),22)
    for v in o.data.vertices: v.co+=noise.noise_vector(Vector((v.co.x/s*.8+sd,v.co.y/s*.8,v.co.z/s)))*s*.16
# ---- 品
def coin(c,M=None,r=.3):
    M=M or Matrix.Identity(3); g=T(noisy(['d9a441','e8b954','c98f30'],32,32,cl=1),'co',7,.3); b=prin(g); b.inputs['Metallic'].default_value=.85; c=Vector(c)
    def rv(P,n=36): add([c+M@Vector((a*cos(t),a*sin(t),z)) for a,z in P for t in [j*2*pi/n for j in range(n)]],[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(P)-1) for j in range(n)],g)
    rv([(.001,0),(r*.97,0),(r,.012),(r,.052),(r*.95,.066),(r*.84,.066),(r*.8,.045),(.001,.045)])
    for k in(-1,1): tube(g,[c+M@Vector((k*r*.26+r*.17*cos(a),r*.1+r*.17*sin(a),.05)) for a in [i*.45 for i in range(15)]],r*.045,5)
    tube(g,[c+M@Vector((r*.5*cos(a),-r*.08+r*.42*sin(a),.05)) for a in [pi+i*pi/12 for i in range(13)]],r*.045,5)
def purse(c,yaw=0,full=False):
    R_=Matrix.Rotation(yaw,3,'Z'); c=Vector(c); W=lambda x,y,z:c+R_@Vector((x,y,z)); n=150; row=[(0,.01,.02),(.14,.3,.03),(.3,.52,.1),(.5,.68,.26),(.7,.72,.44),(.86,.66,.6),(1,.58,.74)]; t_=[q[0] for q in row]
    def P(t,a,k=1):
        w=float(PI(t_,[q[1] for q in row])(t)); z=float(PI(t_,[q[2] for q in row])(t)); dp=w*(.62-.1*t); pl=1+.075*max(0,t-.35)*(abs(sin(11*a))*1.6-.9)+.03*noise.noise(Vector((cos(a)*2,sin(a)*2,t*3)))
        x,y=w*cos(a)*pl*k,dp*sin(a)*pl*k; z+=.17*t**4*abs(sin(a))**1.5; y+=-.05*t**4*(1 if sin(a)<0 else -1)*0; return W(x,y,z)
    lt=T(noisy(['8a5530','96603a','7c4a28','a06a42'],64,64,cl=1),'lt',5,.55); dk=mat('3a1d16',0,.95); S=[i/26 for i in range(27)]
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(26) for j in range(n)]; A=[j*2*pi/n for j in range(n)]
    add([P(t,a) for t in S for a in A],F,lt); add([P(t,a,.94)+Vector((0,0,.02)) for t in S for a in A],[q[::-1] for q in F],dk)
    br=T(noisy(['d2a04a','e2b862','b88434'],32,32,cl=1),'br',8,.28); prin(br).inputs['Metallic'].default_value=.9
    tube(br,[P(1,a,1.02)+Vector((0,0,.02)) for a in [j*2*pi/90 for j in range(91)]],.042,10)
    for a in(0,pi): ell(br,P(1,a,1.03),(.075,.075,.095))
    for a,d in((-pi/2,.05),(pi/2,-.05)): p=P(1,a,1.0); tube(br,[p,p+R_@Vector((d,0,.1))],.03,8); ell(br,p+R_@Vector((d*1.3,0,.16)),.085)
    tube(mat('d8b070',0,.8),[P(.9,a,1.012) for a in [j*2*pi/90 for j in range(91)]],.009,5)
    if full:
        for i in range(16): a=rng.uniform(0,6.28); q=rng.uniform(0,.36); coin(W(q*cos(a),q*.5*sin(a),.56+.014*i),Matrix.Rotation(rng.uniform(-.5,.5),3,'X')@Matrix.Rotation(rng.uniform(-.5,.5),3,'Y'),.2)
def bottle(x,y,z):
    g=mat('bfeee6',0,.04); b=prin(g); b.inputs['Transmission Weight'].default_value=1; b.inputs['IOR'].default_value=1.35; lq=mat('2fb39c',.25,.15)
    tube(lq,[(x,y,z+q) for q in(.05,.1,.3,.42,.45)],[.2,.235,.245,.2,.16],24); tube(g,[(x,y,z+q) for q in(.01,.05,.3,.5,.62,.68,.86,.88,.92)],[.2,.27,.285,.24,.12,.1,.1,.135,.13],28)
    tube(T(noisy(['b98a55','a87844','c99c68'],16,16,cl=1),'ck',8),[(x,y,z+.84),(x,y,z+1.04)],[.085,.1],16); rope([(x+.115*cos(a),y+.115*sin(a),z+.72+.004*a) for a in [i*.4 for i in range(33)]],.018,col=('e6dcc0','d8c69e','c4ae86'))
def ticket(c,yaw,lift):
    w,h=52,30; a=np.tile(hx('d9c592')[0],(h,w,1))*(1+.03*rng.normal(size=(h,w,1))); ink=hx('3f679c')[0]; y,x=np.mgrid[0:h,0:w]; d=np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y)); a[d==2]=ink
    a[(np.hypot(x-13,y-14.5)<7)&(np.hypot(x-16.5,y-12.5)>6)]=ink
    for r,l in((9,20),(14,14),(19,18)): a[r:r+2,26:26+l]=ink*.9
    m=tmat(a.clip(0,1),'tk',proj='UV',rough=.95); R_=Matrix.Rotation(yaw,3,'Z'); n=14; v=[Vector(c)+R_@Vector((.82*(i/n-.5),.47*(j-.5),lift*(2*i/n-1)**2)) for j in(0,1) for i in range(n+1)]; o=add(v,[(i,i+1,n+2+i,n+1+i) for i in range(n)],m); u=o.data.uv_layers.new()
    for l in o.data.loops: i=l.vertex_index; u.data[l.index].uv=((i%(n+1))/n,i//(n+1))
    k=o.modifiers.new('s','SOLIDIFY'); k.thickness=.012
def scroll(a,b,r=.11):
    a,b=Vector(a),Vector(b); m=T(noisy(['e8d6a8','dcc692','f0e2bc'],32,32,cl=1),'sc',5); d=(b-a).normalized(); tube(m,[a,a.lerp(b,.5),b],r,18); u=d.orthogonal().normalized(); w=d.cross(u)
    for e in(a-d*.004,b+d*.004): tube(mat('8a6a3e',0,.9),[e+(u*cos(t)+w*sin(t))*r*(.2+.78*t/15) for t in [i*.35 for i in range(43)]],.008,4)
    p=a.lerp(b,.5); rope([p+(u*cos(t)+w*sin(t))*(r+.02)+d*.006*t for t in [i*.4 for i in range(33)]],.022,col=('3f679c','4f7ab4','33568a'))
# ---- 地面
if UW:
    gm=T(noisy(['b4b69a','a4aa92','c2c0a2','969e8a'],64,64,cl=1),'sand',3); P=[mat(c,0,.75) for c in('8a9a98','74878a','a3aca0','64797e','b4b6a4','8f8f80')]
    V=[];n=90
    for j in range(n):
        for i in range(n): x=(i/(n-1)-.5)*16;y=j/(n-1)*13-5.5; V.append((x,y,.12*noise.noise(Vector((x*.5,y*.5,1)))+.05*noise.noise(Vector((x*1.6,y*1.6,2)))+.03*sin(y*4+.8*sin(x))-.03))
    add(V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],gm)
    for i in range(170):
        x,y=rng.uniform(-5,5),rng.uniform(-4.6,6.5); s=rng.choice([.1,.16,.24,.36],p=[.4,.32,.2,.08])
        if math.hypot(x,y)>1.25+s: pebble(x,y,s,P[i%6])
    st=[T(bricks(['8a949a','98a2a4','78858c'],'4c5a5e',64,64,16,8,14),'s')]
    for i in range(15): a=pi*(i+.5)/15; stone_(6.0*cos(a),1.2+6.2*sin(a),rng.uniform(1.5,2.3),st,0,i)
    for i in range(9): a=pi*(i+.8)/9; stone_(6.5*cos(a),1.6+6.6*sin(a),2.1,st,1.5,i+30)
    wd=[mat(c,0,.6) for c in('3f8a5c','57a568','2f7458')]
    for cx,cy in((-2.7,1.5),(-3.1,1.0),(2.9,1.9),(3.3,.9),(-3.6,-1.6),(3.5,-2.1)):
        for k in range(9): h=rng.uniform(.7,1.7); dx,dy=rng.normal()*.22,rng.normal()*.2; ph=rng.uniform(0,6); tube(wd[k%3],[(cx+dx+.13*sin(ph+t*4)*t+dx*t,cy+dy,h*t) for t in [q/10 for q in range(11)]],[.045*(1-t*.85) for t in [q/10 for q in range(11)]],5,.35)
else:
    gm=T(noisy(['cdb88e','d8c69e','bca67c','c4ae86'],64,64,cl=1),'sd',2.2); V=[];n=100
    for j in range(n):
        for i in range(n): x=(i/(n-1)-.5)*22;y=j/(n-1)*16-6; f=min(1,max(0,(math.hypot(x,y)-1.6)/1.5)) if not OP else min(1,max(0,(math.hypot(x,y)-3)/1.5)); V.append((x,y,f*(.16*noise.noise(Vector((x*.45,y*.45,1)))+.04*noise.noise(Vector((x*1.7,y*1.7,2))))-.02))
    add(V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],gm)
    st=[T(bricks(['9a968c','aaa59a','8a867e'],'5c5b50',64,64,16,8,12),'s')]; C=(0,7.4)
    for i in range(22): a=2*pi*i/22; stone_(C[0]+4.5*cos(a),C[1]+3.3*sin(a),rng.uniform(1.0,1.5),st,0,i)
    o=ell(mat('4fb0c8',.25,.06),(C[0],C[1],.32),(4.2,3.1,.02),None,40)
    for x in range(-14,15,2): box(st[0],(x,15+.2*(x%3),1.1),(1.98,1,2.6))
    box(mat('5aa6c4',.3,.2),(0,34,2.6),(90,30,.1))
    P=[mat(c,0,.8) for c in('e4d8c4','c8b8a4','d8c0b0','a8a294')]
    for i in range(46):
        x,y=rng.uniform(-5,5),rng.uniform(-4.4,3.6)
        if math.hypot(x,y)>(3.2 if OP else 1.7): pebble(x,y,rng.choice([.05,.08,.13]),P[i%4])
    M=[tmat(tuft(p,22,22,22,fl),'tf%d'%i,alpha=True,proj='UV') for i,(p,fl) in enumerate(((['6f9a48','8fb65c','557f38'],None),(['7aa44e','98bc62','5c863c'],('ffffff','ffe08a')),(['b89a4c','d0b464','9a7e3a'],None)))]
    for i in range(70):
        x=rng.choice([-1,1])*rng.uniform(2.6,6.5); y=rng.uniform(-3.6,4.2); card(M[i%3],(x,y,-.03),.75,.75,rng.uniform(-.5,.5))
    for i in range(40): card(M[i%2],(rng.uniform(-7,7),rng.uniform(3.2,3.9),0),.9,.8,rng.uniform(-.4,.4))
# ---- 包み
if not OP:
    cloth(bag)
    for k in range(3): rope([((.37+.02*k)*cos(a),(.37+.02*k)*sin(a)*.95,1.62+.085*k+.01*a) for a in [i*.2 for i in range(33)]],.062)
    def F(x,z,o=0):
        Z=1.62+z; y=surf(x,Z) if Z<1.5 else -.5-.25*max(0,z); y=min(y,-.5+.0*x) ; return Vector((x,y-o,Z))
    def F2(x,z,o=0):
        Z=1.66+z; ys=surf(x,min(Z,1.5)) if Z<1.56 else -.55; w=min(1,max(0,(Z-1.35)/.35)); return Vector((x,(ys*(1-w)+min(-.5,-.55-.1*max(0,z))*w)-o,Z))
    knot(None,F2,1,.07)
    for s in(-1,1):
        Pt=[]
        for i in range(26): t=i/25; x=s*(.04+.3*t+.05*sin(t*5+s)); z=-.05-.92*t; Pt.append(F2(x,z,.1))
        rope(Pt,.07); tassel(Pt[-1]+Vector((0,-.01,-.04)),(s*.12,-.12,-1))
else:
    def flat(x,y):
        a=pi/4+.05; X,Y=1.86*(x*cos(a)-y*sin(a)),1.86*(x*sin(a)+y*cos(a))*.94; s=math.hypot(x,y); th=math.atan2(y,x)
        rd_=.5+.5*math.cos(9*th+1.3*sin(2*th)); z=.1*rd_**3*min(1,max(0,(s-.42)/.25))*(1-.25*s)+.055*(1-abs(noise.noise(Vector((X*.9,Y*.9,5)))*2))**2*min(1,max(0,(s-.3)/.4))+.03*noise.noise(Vector((X*2.1,Y*2.1,8)))*min(1,s*2)
        e=max(abs(x),abs(y)); z+=.05*max(0,e-.86)/.14*max(0,sin(7*th)); return Vector((X,Y,.055+max(0,z)))
    cloth(flat)
    full=K=='w3'; purse((-.62 if full else 0,.35 if full else .1,.07),.18 if full else -.12,full)
    L0=Vector((-.98,-1.2,0)) if not full else Vector((-1.12,-1.12,0)); R2=Matrix.Rotation(.45,3,'Z')
    G=lambda x,z,o=0:L0+R2@Vector((x,z*.95,.1+o*.6)); knot(None,G,.8,.062)
    for s in(-1,1): Pt=[G(s*(.05+.55*t)+.12*sin(4*t+s),-.1-.6*t+.1*sin(6*t)*s,.0) for t in [i/25 for i in range(26)]]; rope(Pt,.062); tassel(Pt[-1],R2@Vector((s*.6,-.6,-.05)))
    if full:
        for (x,y,k) in((.2,-.5,7),(.84,-.62,5),(.42,-1.08,3)):
            for i in range(k): coin((x+rng.normal()*.02,y+rng.normal()*.02,.08+.068*i),Matrix.Rotation(rng.uniform(0,6),3,'Z'))
        for x,y in((-.42,-.42),(1.3,-.28),(1.02,-1.02)): coin((x,y,.1),Matrix.Rotation(rng.uniform(-.12,.12),3,'X')@Matrix.Rotation(rng.uniform(0,6),3,'Z'))
        coin((.0,-.98,.22),Matrix.Rotation(-.2,3,'Y')@Matrix.Rotation(1.0,3,'X'),.3)
        bottle(.5,.5,.08); ticket((1.2,.2,.12),.3,.05); ticket((1.1,.42,.15),-.08,.04); scroll((-.1,1.16,.2),(1.0,1.02,.2))
# ---- 光とカメラ
if UW:
    world((.04,.2,.3),.6); sun((.25,.45,-1),8.5,(.72,1,.98),.04); area((-3,-5,5),260,4,(.4,.6,-.7),(.6,.95,1)); area((2.5,3.2,3.4),150,2,(-.5,-.6,-.5),(1,.86,.6))
    # 水面のゆらめきの影
    n=256; y,x=np.mgrid[0:n,0:n]/n*2*pi; g=np.zeros((n,n))
    for a,b,p,q in((3,2,0,1.1),(-2,4,1,.9),(5,-3,2,.7),(1,6,4,.6),(-5,-4,3,.5)): g+=np.sin(a*x+b*y+p+1.3*np.sin(b*x-a*y+p))*q
    c=np.exp(-abs(g)*2.1); im=np.ones((n,n,4)); im[...,:3]=.02; im[...,3]=np.clip(.86-c*1.25,0,.86); m=tmat(im,'ca',alpha=True,proj='UV'); next(t for t in m.node_tree.nodes if t.type=='TEX_IMAGE').interpolation='Linear'
    o=add([(-9,-9,9),(9,-9,9),(9,9,9),(-9,9,9)],[(0,1,2,3)],m,False); u=o.data.uv_layers.new()
    for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))): u.data[i].uv=q
    o.visible_camera=False; o.visible_diffuse=False; o.visible_glossy=False
else:
    world((.5,.66,.86),.5); sun((.72,.4,-.7),4.0,(1,.86,.66),.035); area((-4,-6,5),190,5,(.5,.7,-.6),(.85,.92,1)); area((3.4,3.4,3.2),130,1.5,(-.7,-.6,-.45),(1,.84,.58))
L=(0,-10.4,8.4 if OP else 4.9); A=(0,0,-.5 if OP else .62); cam(L,A,62 if OP else 56,(0,-.4,.2 if OP else 1.2),(.16 if OP else .13),K+'raw',int(900*Q),int(1050*Q),N); go()
