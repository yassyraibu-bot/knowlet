"""ランタン、割れた札、流れ着いた本、羽根、梟の影、沖の赤い灯り（v170 から）。python tomoshibi.py 場面 大きさ 回数
l0 石の上のランタン（最初の朝） l1 となりに包み（月が変わった朝） l2 包みを開いた中身 l3 夜の窓辺 l4 朝の窓辺と羽根
bk 浜の本 s0 沖の赤い灯り（遠い） s1 近づいた舟 w0 嵐の中を飛ぶ梟（透ける） w1 門の上の鳥の影（透ける） ka kb 札の左半分と右半分（透ける。同じカメラなので、並べるとぴったり合う）
形も模様も計算で作り、外の素材は使わない。kodougu.py、tsutsumi.py と同じ場所に置く"""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_); K0=sys.argv[1]; argv0=sys.argv[:]
if K0 in('l0','l1','l2','l3','l4','bk','ka','kb','w0','w1'):
    sys.argv[1]={'l1':'w1','l2':'w3'}.get(K0,'w1'); S_=open(D_+'/tsutsumi.py',encoding='utf8').read(); exec(S_.split('# ---- 地面')[0])
else:
    sys.argv[1]='none'; exec(open(D_+'/kodougu.py',encoding='utf8').read().split("if K[:2]=='um':")[0])
K=K0; HD=D_+'/hd/'; os.makedirs(HD,exist_ok=True)
def shot_(loc,at,lens,foc,f,w=900,h=1050,tr=False,exp=0):
    cam(loc,at,lens,foc,f,K+'raw',int(w*Q),int(h*Q),N,tr); s=bpy.context.scene; s.view_settings.exposure=exp; s.render.filepath=HD+K+'raw.png'; go()
def brass_(): m=mat('c89a3c',0,.3,.85); return m
def pt_(x,y,z,e,c=(1,.55,.24),s=.15): area((x,y,z),e,s,col=c,t='POINT')
# ---- 手さげのランタン。st_ran と同じ形。o=足もと k=大きさ lit=火
def lantern(o,k=1,lit=False,yaw=0):
    o=Vector(o); R=Matrix.Rotation(yaw,3,'Z'); W=lambda x,y,z:o+R@Vector((x,y,z))*k; C=lambda r,z,n=8:[W(r*cos(a),r*sin(a),z) for a in[q*2*pi/n for q in range(n+1)]]
    ir=mat('2e2a2a',0,.42,.7); g=brass_(); up=lambda m,P,n: tube(m,[W(0,0,z) for z,_ in P],[r*k for _,r in P],n)
    up(ir,[(0,.85),(.12,.85),(.2,.7)],8); up(g,[(.2,.74),(.3,.74)],8)
    for i in range(6): a=i*pi/3+.3; tube(ir,[W(.66*cos(a),.66*sin(a),.28),W(.66*cos(a),.66*sin(a),1.75)],.05*k,8)
    for z in(.7,1.3): tube(ir,C(.68,z,40),.022*k,5)
    up(g,[(1.75,.76),(1.85,.76)],8); up(ir,[(1.85,.8),(2.2,.42),(2.45,.16)],8); ell(g,W(0,0,2.5),.13*k); tube(ir,[W(.5*cos(a),0,2.5+.62*sin(a)) for a in[q*pi/24 for q in range(25)]],.045*k,8)
    gl=mat('d8ecf0',0,.05); b=prin(gl); b.inputs['Alpha'].default_value=.1; tube(gl,[W(0,0,.3),W(0,0,1.75)],[.6*k,.6*k],6)
    tube(mat('f0e6cc',.3 if lit else 0),[W(0,0,.3),W(0,0,.85)],.17*k,14)
    if lit:
        for s_,c,e in((1,'ff9a3a',10),(.62,'ffd070',16),(.32,'fff6d8',22)): tube(mat(c,e),[W(0,0,.85),W(0,0,.85+.2*s_),W(0,0,.85+.62*s_)],[.05*k,.15*s_*k,.01],12)
    else: tube(mat('1a1512',0,.9),[W(0,0,.84),W(.02,0,.95),W(.05,0,1.02)],.02*k,6)
    return W
# ---- 割れた札。s=-1 左半分 1 右半分
CR=[(.12,-2.1),(-.18,-1.55),(.22,-1.05),(-.05,-.55),(.3,-.1),(-.16,.35),(.16,.8),(-.1,1.25),(.24,1.7),(.02,2.1)]
def tagimg():
    w_,h_=56,84; a=np.zeros((h_,w_,4)); a[...,3]=1; a[...,:3]=hx('1c1518')[0]*(1+.12*rng.normal(size=(h_,w_,1)))
    from PIL import Image,ImageDraw
    im=Image.fromarray((a.clip(0,1)*255).astype('uint8'),'RGBA'); q=ImageDraw.Draw(im); R=lambda c,x,y,w,h:q.rectangle((x,y,x+w-1,y+h-1),fill=c)
    q.rectangle((2,2,53,81),outline='#c9a24a'); q.rectangle((4,4,51,79),outline='#6a4c1e')
    q.ellipse((13,20,42,58),fill='#5e3f29'); q.ellipse((11,14,28,34),fill='#7a5638'); q.ellipse((27,14,44,34),fill='#7a5638'); q.polygon([(11,10),(20,16),(12,24)],fill='#7a5638'); q.polygon([(44,10),(35,16),(43,24)],fill='#7a5638'); q.ellipse((19,33,36,56),fill='#a07a50')
    for y in range(36,54,4):
        for x in range(21+(y//4)%2*2,35,4): R('#6b4a32',x,y,2,2)
    for x in(14,31): q.ellipse((x,18,x+10,28),fill='#2a0a0a')
    q.polygon([(27,27),(25,31),(28,35),(31,31)],fill='#d9a441'); R('#d9a441',22,57,4,3); R('#d9a441',30,57,4,3); R('#c9a24a',10,62,36,2); R('#c9a24a',16,68,24,1); R('#c9a24a',20,72,16,1)
    return np.asarray(im)/255.
def halftag(s,o,M,k=1):
    o=Vector(o); P=lambda x,y,z:o+M@Vector((x,y,z))*k; n=len(CR); E=1.45*s; fr_,bk,zt,zb=[],[],.09,-.09
    V=[P(x,y,zt) for x,y in CR]+[P(E,y,zt) for x,y in CR]; F=[(i,i+1,n+i+1,n+i) for i in range(n-1)]; F=F if s>0 else [f[::-1] for f in F]; F=[f[::-1] for f in F]
    m=tmat(tagimg(),'tg',alpha=False,proj='UV',rough=.55); ob=add(V,F,m,False); u=ob.data.uv_layers.new()
    for l in ob.data.loops: i=l.vertex_index; x,y=CR[i%n]; x=x if i<n else E; u.data[l.index].uv=((x+1.45)/2.9,(y+2.1)/4.2)
    w=T(noisy(['7a4a2c','8c5836','6a3e24'],16,16,cl=1),'wd',9,.9); B=[P(x,y,zb) for x,y in CR]+[P(E,y,zb) for x,y in CR]; add(B,[f[::-1] for f in F],w,False)
    add([P(x,y,z) for z in(zt,zb) for x,y in CR],[(i,i+1,n+i+1,n+i) for i in range(n-1)],w,False) # 割れ口は、木の色
    g=brass_(); tube(g,[P(1.47*s,-2.17,.04),P(1.47*s,2.17,.04)],.1*k,10)
    for y,x in((-2.17,CR[0][0]),(2.17,CR[-1][0])): tube(g,[P(1.47*s,y,.04),P(x,y,.04)],.1*k,10); ell(g,P(1.47*s,y,.06),.17*k)
    x=-.45 if s<0 else .4; ell(mat('ff1a08',.5,.25),P(x,.97,.1),(.21*k,)*3,None); ell(mat('ffc890',3),P(x+.05,1.03,.28),.05*k)
def strap(W,k=1,tag=True):
    """持ち手に三つ葉結びのひも。先に割れた札の左半分"""
    F=lambda x,z,o=0:W(.02+x*.62,-.62-o*.6,2.95+z*.62); z0=3.1
    for a in range(3): rope([W(.0+.07*(a-1)+.07*cos(q*.5),.07*sin(q*.5),3.05+.14*sin(q*.5)) for q in range(13)],.045*k)
    G=lambda x,z,o=0:W(x*.6-.02,-.2-o*.5-.75*max(0,min(1,(3.1-(2.95+z*.6))/.9)),2.95+z*.6); knot(None,G,1,.062*k)
    P=[G(.05+.5*t+.3*t*t,-.1-1.0*t,.14) for t in[i/20 for i in range(21)]]; rope(P,.055*k); Q_=[G(-.05-.45*t,-.1-.85*t,.14) for t in[i/20 for i in range(21)]]; rope(Q_,.055*k); tassel(Q_[-1],(-.1,-.1,-1),20,.3*k)
    if tag:
        e=P[-1]; M=Matrix.Rotation(1.42,3,'X')@Matrix.Rotation(.0,3,'Y')@Matrix.Rotation(.1,3,'Z'); s=.27*k*1.15; rope([e,e+Vector((.02,-.03,-.1))],.05*k); halftag(-1,e+Vector((.85*s*1.0,-.06,-.12-2.2*s)),M,s)
def ground(wet):
    gm=T(noisy(['a5906a','b09b74','97835e','a08c66'] if wet else ['cdb88e','d8c69e','bca67c','c4ae86'],64,64,cl=1),'sd',2.2,.42 if wet else .9); V=[];n=110
    for j in range(n):
        for i in range(n): x=(i/(n-1)-.5)*24;y=j/(n-1)*17-6.5; V.append((x,y,.16*noise.noise(Vector((x*.45,y*.45,1)))+.04*noise.noise(Vector((x*1.7,y*1.7,2)))-.06))
    add(V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],gm)
    st=[T(bricks(['6f6f6c','7c7c76','62625f'] if wet else ['9a968c','aaa59a','8a867e'],'45463f' if wet else '5c5b50',64,64,16,8,12),'s',1.5,.3 if wet else .9)]; C=(0,8.6)
    for i in range(22): a=2*pi*i/22; stone_(C[0]+4.5*cos(a),C[1]+3.3*sin(a),rng.uniform(1.0,1.5),st,0,i)
    ell(mat('4fb0c8',.25,.06),(C[0],C[1],.32),(4.2,3.1,.02),None,40)
    for x in range(-14,15,2): box(T(bricks(['9a968c','aaa59a','8a867e'],'5c5b50',64,64,16,8,12),'s2') if x==-14 else bpy.data.materials['s2'],(x,18,1.8+.2*(x%3)),(1.98,1,4))
    P=[mat(c,0,.25 if wet else .8) for c in(('8d8478','7a7064','8f7f72','6a6a62') if wet else('e4d8c4','c8b8a4','d8c0b0','a8a294'))]
    for i in range(60):
        x,y=rng.uniform(-6,6),rng.uniform(-5,4)
        if math.hypot(x,y)>2.2: pebble(x,y,rng.choice([.05,.08,.13,.2] if wet else [.05,.08,.13]),P[i%4])
    if wet:
        for x,y,a,b in((-3.3,-1.9,1.3,.5),(3.4,-2.6,1.5,.5),(3.2,1.6,1.2,.5),(-4.2,1.9,1.4,.5),(.6,-4.2,1.2,.35)): ell(mat('6f98a8',.02,.03),(x,y,-.035),(a,b,.03),None,40)
        for i in range(8): a=i*.9; x=(-1 if i%2 else 1)*rng.uniform(2.4,4.6); rock(st[0],(x,rng.uniform(-2.6,2.6),.1),(rng.uniform(.5,1.1),rng.uniform(.5,.9),rng.uniform(.4,.7)),i+40,(0,0,a),.15,4)
    else:
        M=[tmat(tuft(p,22,22,22,fl),'tf%d'%i,alpha=True,proj='UV') for i,(p,fl) in enumerate(((['6f9a48','8fb65c','557f38'],None),(['7aa44e','98bc62','5c863c'],('ffffff','ffe08a'))))]
        for i in range(56): card(M[i%2],(rng.choice([-1,1])*rng.uniform(3,7),rng.uniform(-3.6,5),-.05),.75,.75,rng.uniform(-.5,.5))
def slab(x,y,rx,ry,h=.55):
    """乾いた、平らな石"""
    m=T(noisy(['c9c2b2','d6cfbe','bbb4a4','cfc4ac'],64,64,cl=2),'sl',1.6,.95); o=rock(m,(x,y,h*.38),(rx*2,ry*2,h*1.1),11,(0,0,.12),.07,5)
if K in('l0','l1','l2'):
    ground(K=='l0'); lx=0 if K=='l0' else -1.15 if K=='l1' else -1.5; ly=0 if K!='l2' else 1.35
    slab(lx if K!='l1' else .15,ly,1.55 if K=='l0' else 2.9 if K=='l1' else 1.35,1.2 if K!='l1' else 1.35); W=lantern((lx,ly+.1,.58),.82 if K!='l1' else .76,False,.12); strap(W,.82 if K!='l1' else .76)
    if K=='l1':
        src=S_.split('# ---- 包み')[1].split('else:\n    def flat')[0]; n0=set(bpy.data.objects); OP=False; exec(src.split('\n',1)[1])
        for o in set(bpy.data.objects)-n0: o.location=Vector((1.35,.05,.6)); o.scale=(.62,)*3
    if K=='l2':
        n0=set(bpy.data.objects); src=S_.split('# ---- 包み')[1].split('# ---- 光とカメラ')[0]; src='if 1:\n'+src.split('else:\n',1)[1]
        src=src.replace('purse((-.62 if full else 0,.35 if full else .1,.07),.18 if full else -.12,full)','[coin((-.6+rng.uniform(-.5,.5)*(1-i/40),.3+rng.uniform(-.4,.4)*(1-i/40),.1+.017*i),Matrix.Rotation(rng.uniform(-.3,.3),3,"X")@Matrix.Rotation(rng.uniform(-.3,.3),3,"Y")) for i in range(34)]')
        OP=True; K='w3'; exec(src); K=K0
        for o in set(bpy.data.objects)-n0: o.location=Vector((.55,-.85,0)); o.scale=(.86,)*3
    world((.5,.66,.86),.5); sun((.72,.4,-.7),4.0 if K!='l0' else 3.4,(1,.86,.66),.035); area((-4,-6,5),190,5,(.5,.7,-.6),(.85,.92,1)); area((3.4,3.4,3.2),130,1.5,(-.7,-.6,-.45),(1,.84,.58))
    if K=='l2': shot_((0,-10.4,8.4),(0,.15,-.1),60,(0,-.2,.3),.16)
    else: shot_((0,-10.4,4.3),(0,0,1.3) if K=='l0' else (0,0,1.25),58 if K=='l0' else 52,(0,-.4,1.6),.13)
if K in('l3','l4'):
    nt=K=='l3'; wl=T(bricks(['8a8272','968e7c','7c7464'],'57503f',64,64,16,8,0),'wl',1.5); wd=T(planks(['7a5638','8a6442','6a4a30'],pw=16),'wd',1.2); dk=T(planks(['4a3424','563c2a','40291c'],pw=16),'dk',1.2)
    for x in(-4.6,4.6): box(wl,(x,.6,2.5),(4.2,1.2,12))
    box(wl,(0,.7,7.9),(7.5,1.2,3.6)); box(wl,(0,.7,-2.1),(7.5,1.2,3.6)); box(wd,(0,-.1,-.06),(5.9,2.1,.24)); box(dk,(0,-.1,-.3),(5.5,1.8,.3))
    for x in(-2.55,2.55): box(dk,(x,.9,2.8),(.3,.3,5.8))
    box(dk,(0,.9,5.55),(5.2,.3,.3)); box(dk,(0,.9,.2),(5.2,.3,.25)); box(dk,(0,.95,2.9),(.14,.14,5.4)); box(dk,(0,.95,3.5),(5.1,.14,.14))
    cl_=mat('7c2f2a' if nt else '9a3c34',0,.95)
    for s in(-1,1):
        V=[];n=40
        for j in range(14):
            for i in range(n): u=i/(n-1); z=6-j*.5; w=1.25*(1-.35*max(0,sin(j/13*pi))**1.5); V.append((s*(3.0-u*w),-.15-.12*sin(u*26+j*.15),z))
        add(V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(13) for i in range(n-1)],cl_)
    tube(dk,[(-3.4,-.15,6.05),(3.4,-.15,6.05)],.09,10)
    # 外。海と、遠い壁と空
    a=np.zeros((128,8,3)); c0,c1=(hx('0a1030')[0],hx('2c3f74')[0]) if nt else (hx('7fb2dc')[0],hx('f2e2c4')[0])
    for y in range(128): a[y]=c0+(c1-c0)*(y/127)**1.2
    m=tmat(a,'sky',em=1.0 if nt else 1.3,proj='UV'); o=add([(-40,60,-8),(40,60,-8),(40,60,34),(-40,60,34)],[(0,1,2,3)],m,False); u=o.data.uv_layers.new(); [setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]
    box(mat('16264e' if nt else '4a9ab8',.1 if nt else .3,.15),(0,34,-2.6),(90,46,.1)); w2=mat('1b2340' if nt else 'b0a48c',0,.9)
    for x in range(-16,17,2): box(w2,(x*1.1,44,-.4),(1.7,1,4.0)); box(w2,(x*1.1,44,1.7),(2.3,1.3,.4))
    for x in(4.5,10.5): box(w2,(x,43,2.5),(2.2,2,10)); cone_=tube(mat('24305a' if nt else '5a9a94',0,.8),[(x,43,7.5),(x,43,9.6)],[1.5,.05],6)
    if nt:
        for i in range(60): ell(mat('e8eeff',4),(rng.uniform(-22,22),58,rng.uniform(4,26)),rng.uniform(.04,.1),None,6)
    for i in range(50): box(mat('6f8fd0' if nt else 'e4f4f6',.4),(rng.uniform(-18,18),rng.uniform(13,40),-2.53),(rng.uniform(.4,1.6),.12,.03))
    W=lantern((-.35,-.05,.06),1.0,nt,.1); strap(W,1.0)
    def feather(o,M,l=1.7):
        o=Vector(o); P=lambda x,y,z:o+M@Vector((x,y,z)); q=lambda t:Vector((l*(t-.5),.16*sin(t*2.4)*l,.10*sin(pi*t)*l)); tube(mat('e8d8b8',0,.6),[P(*q(i/24)) for i in range(25)],[.028*(1-.8*i/24) for i in range(25)],8)
        nn=90
        im=np.zeros((90,24,3)); c_=[hx(c)[0] for c in('7a4c28','9a6636','d2ac70','4e2e18')]
        for i in range(90): im[i]=c_[3] if i>82 else c_[2] if (i//9)%2 else c_[0]
        im*=1+.10*np.sin(np.arange(90)[:,None,None]*2.1+np.arange(24)[None,:,None]*.5); m=tmat(im.clip(0,1)[::-1],'fe',proj='UV',rough=.9)
        for s in(-1,1):
            V=[];uv=[]
            for i in range(nn):
                t=.17+.83*i/(nn-1); w=(.30*sin(pi*min(1,(t-.15)/.87)**.75)+.015)*(1 if s>0 else .7)*(1-.16*(i%17<2)-.02*(i%3)); b=q(t)
                for j in range(5): u_=j/4; V.append(P(*(b+Vector((.42*w*u_,s*w*u_,.10*w*sin(pi*u_)))))); uv.append((u_,1-i/(nn-1)))
            ob=add(V,[(i*5+j,i*5+j+1,i*5+j+6,i*5+j+5) for i in range(nn-1) for j in range(4)],m); u=ob.data.uv_layers.new()
            for lp in ob.data.loops: u.data[lp.index].uv=uv[lp.vertex_index]
        for i in range(22): b=q(.17+.05*rng.random()); tube(mat('efe2cc',0,.95),[P(*b),P(*(b+Vector((rng.uniform(-.05,.1),rng.uniform(-.24,.24),rng.uniform(.0,.12)))))],[.014,.004],4)
    if not nt: feather((1.55,-.55,.42),Matrix.Rotation(.12,3,'Z')@Matrix.Rotation(.62,3,'X')@Matrix.Rotation(-.22,3,'Z'),2.0)
    if nt: world((.1,.13,.26),.7); pt_(-.35,-.9,1.5,330,(1,.62,.28),.3); pt_(-.35,-.05,1.3,120,(1,.62,.28),.1); area((0,-7,6),130,4,(0,.8,-.5),(1,.7,.45)); area((3,6,6),160,3,(-.4,-.7,-.5),(.5,.64,1))
    else: world((.6,.7,.84),.75); sun((-.35,-.72,-.5),4.6,(1,.88,.68),.03); area((-3,-7,5),300,4,(.3,.8,-.4),(1,.94,.86))
    shot_((.35,-10.6,3.4),(.0,0,2.35),46,(0,-.4,1.3),.5)
if K=='bk':
    gm=T(noisy(['a5906a','b09b74','97835e','a08c66'],64,64,cl=1),'sd',2.2,.38); V=[];n=120
    for j in range(n):
        for i in range(n): x=(i/(n-1)-.5)*26;y=j/(n-1)*22-7; V.append((x,y,.14*noise.noise(Vector((x*.4,y*.4,1)))+.03*noise.noise(Vector((x*1.9,y*1.9,2)))-.03-.035*max(0,y-2)))
    add(V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],gm); ell(mat('5fa6b8',.18,.05),(0,15,-.34),(24,11,.05),None,60)
    for i in range(26): box(mat('eef8f8',.4),(rng.uniform(-9,9),rng.uniform(6,16),-.27),(rng.uniform(.5,2),.1,.02))
    for i in range(70):
        x,y=rng.uniform(-7,7),rng.uniform(-5,7)
        if math.hypot(x*.8,y)>2.6: pebble(x,y,rng.choice([.06,.1,.16,.26],p=[.4,.3,.2,.1]),mat(('8d8478','7a7064','8f7f72','6a6a62')[i%4],0,.25))
    for i in range(7): rock(T(bricks(['6f6f6c','7c7c76','62625f'],'45463f',64,64,16,8,12),'s',1.5,.3) if i==0 else bpy.data.materials['s'],((-1)**i*rng.uniform(4,8),rng.uniform(1,7),0),(rng.uniform(.8,1.8),rng.uniform(.8,1.4),rng.uniform(.6,1.1)),i+70,(0,0,i),.16,4)
    def book(x,y,z,w,d,h,yaw,c,tx=0,ty=0):
        M=Matrix.Rotation(yaw,3,'Z')@Matrix.Rotation(tx,3,'X')@Matrix.Rotation(ty,3,'Y'); o=Vector((x,y,z)); P=lambda a,b,e:o+M@Vector((a,b,e)); cv=T(noisy([c,'%02x%02x%02x'%tuple(int(int(c[i:i+2],16)*.84) for i in(0,2,4)),c],32,32,cl=2),'cv'+c,3,.34); pg=T(noisy(['d8c8a0','c9b88e','e2d4b0','bca97e'],8,64,cl=1),'pg',7,.6); g=brass_()
        for e in(.05,h-.05): box(cv,P(0,0,e),(w,d,.1),M)
        box(cv,P(-w/2+.05,0,h/2),(.1,d,h),M); box(pg,P(.03,0,h/2),(w-.16,d-.16,h-.18),M)
        for b in(-.34,.34): box(g,P(-w/2+.02,b*d,h/2),(.1,.06,h+.02),M)
        for a,b in((1,1),(1,-1)): box(g,P(a*(w/2-.14),b*(d/2-.14),h),(.24,.24,.05),M)
        for k in range(3): a=pi/2+k*2*pi/3; tube(g,[P(.04+.15*cos(a)+.13*(1-s*.9)*cos(a+pi+s*9),.15*sin(a)+.13*(1-s*.9)*sin(a+pi+s*9),h+.012) for s in[i/24 for i in range(25)]],.022,5)
    def opened(x,y,z,yaw,k=1):
        M=Matrix.Rotation(yaw,3,'Z'); o=Vector((x,y,z)); cv=bpy.data.materials.get('cv7c2f2a') or mat('7c2f2a',0,.4); box(mat('5a2a22',0,.4),o+Vector((0,0,.05)),(3.1*k,2.1*k,.09),M)
        a=np.tile(hx('e6d9b6')[0],(64,48,1))*(1+.04*rng.normal(size=(64,48,1))); ink=hx('5a6076')[0]
        for r in range(8,56,4):
            l=int(rng.uniform(26,38)); a[r,6:6+l]=a[r,6:6+l]*.35+ink*.65
        y_,x_=np.mgrid[0:64,0:48]
        for cx,cy,r in((30,44,17),(12,20,8),(40,12,9)): # 潮でにじんだ所
            q=np.clip(1-np.hypot(x_-cx,(y_-cy)*.8)/r,0,1)[...,None]**.5; a=a*(1-q)+(hx('b9ae94')[0]*.6+hx('8f97a6')[0]*.4)*q
        m=tmat(a.clip(0,1),'op',proj='UV',rough=.5)
        for s in(-1,1):
            for L in range(3):
                n=16; V=[o+M@Vector((s*(.02+1.45*i/n)*k,(j-.5)*1.95*k,.1+.05*L+.3*sin(pi*min(1,i/n*1.25))**.8*(1-.3*i/n)*k+.02*sin(i*2+j*3))) for j in(0,1) for i in range(n+1)]; ob=add(V,[(i,i+1,n+2+i,n+1+i) for i in range(n)],m); u=ob.data.uv_layers.new()
                for l in ob.data.loops: i=l.vertex_index; t=(i%(n+1))/n; u.data[l.index].uv=(t if s>0 else 1-t,i//(n+1))
    book(-.9,.9,.02,1.7,2.2,.5,.3,'2f4a78'); book(-.75,.95,.54,1.5,2.0,.42,-.15,'7c2f2a'); book(-.85,.85,.98,1.35,1.8,.34,.5,'3f6a4a'); opened(.95,-.7,.02,-.28); book(2.5,1.3,.1,1.5,2.0,.5,-.7,'8a6a2c',.22,.1); book(-2.9,-.9,.0,1.5,1.9,.42,1.1,'5a3a68',-.1,.12); book(.9,2.9,-.05,1.5,2,.45,1.9,'3a5a68',.15,0); book(4.0,-1.2,-.1,1.5,2,.45,.5,'7c2f2a',.2,-.2)
    for cx,cy in((-1.9,-1.9),(2.6,-1.9),(-.2,2.2),(3.4,.2)):
        for k in range(7): a=rng.uniform(0,6.28); tube(mat(('3f5f3a','54754a','2f4a30')[k%3],0,.3),[(cx+t*cos(a+.8*sin(t*3+k))*1.0,cy+t*sin(a+.6*t)*.6,.05+.05*sin(t*6)) for t in[q/10 for q in range(11)]],[.06*(1-.7*q/10) for q in range(11)],5,.35)
    tube(T(planks(['7a5638','8a6442','6a4a30'],pw=8),'dw',2),[(-5,-2.6,.1),(-3.4,-3.1,.18),(-1.8,-3.3,.12)],[.16,.19,.1],9)
    world((.5,.64,.82),.55); sun((.6,.45,-.66),3.9,(1,.86,.68),.035); area((-4,-7,6),240,5,(.4,.7,-.6),(.85,.92,1)); shot_((0,-10.6,7.2),(.1,.35,.15),52,(0,-.2,.5),.18)
if K in('s0','s1'):
    sea_(0,('16264e','1a2d5a','122044','22386a'),0,-30,150); nr=K=='s1'; box(mat('14234a',0,.22),(0,90,-.7),(900,260,.1)); box(mat('14234a',0,.3),(0,156,-.6),(900,8,2.2))
    # 手前は、高い所の石の手すり
    st=T(bricks(['5a5a66','666672','4e4e5a'],'2e2e3a',64,64,16,8,10),'s',1.5); box(st,(0,-16.2,8.2),(40,1.2,1.0)); box(st,(0,-16.2,9.0),(40,1.7,.35)); [box(st,(x*2.4,-16.2,9.6),(1.3,1.3,1.1)) for x in range(-6,7)]
    a=np.zeros((128,8,3)); c0,c1=hx('060a20')[0],hx('2a3c6c')[0]
    for y in range(128): a[y]=c0+(c1-c0)*(y/127)**1.6
    m=tmat(a,'sky',em=1.0,proj='UV'); o=add([(-190,158,-4),(190,158,-4),(190,158,110),(-190,158,110)],[(0,1,2,3)],m,False); u=o.data.uv_layers.new(); [setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]
    for i in range(110): ell(mat('e8eeff',5),(rng.uniform(-80,80),156,rng.uniform(16,100)),rng.uniform(.1,.28),None,6)
    def ship(c,k):
        c=Vector(c); P=lambda x,y,z:c+Vector((x,y,z))*k; hu=mat('1c1216',0,.7); rd=mat('5a1a18',0,.6); rf=mat('241a2a',0,.6); g=mat('c89a3c',.15,.35,.8); L=mat('ff2a10',1.8); Y=mat('ff9a40',1.8)
        V=[]
        for i in range(25):
            t=i/24*2-1; w=1.5*(1-abs(t)**3)**.6+.02; z=1.1+1.5*abs(t)**2.6; V+=[P(t*6.2,-w,z),P(t*5.6,-w*.7,.3),P(t*4.9,0,-.5),P(t*5.6,w*.7,.3),P(t*6.2,w,z)]
        add(V,[(i*5+j,i*5+j+1,i*5+j+6,i*5+j+5) for i in range(24) for j in range(4)],hu); tube(g,[P(t/12*6.2-6.2+0,-1.5*(1-abs(t/12-1)**3)**.6-.04,1.1+1.5*abs(t/12-1)**2.6) for t in range(25)],.07*k,6)
        for w,h,z in((6.4,1.7,1.0),(4.4,1.5,3.3),(2.5,1.3,5.3)):
            box(rd,P(0,0,z+h/2),(w*k,2.0*k,h*k)); [box(Y,P(x,-1.02,z+h*.5),(.5*k,.06*k,h*.55*k)) for x in np.arange(-w/2+.55,w/2-.3,.9)]
            V=[P(a*(w/2+.8),b*1.7,z+h) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]+[P(a*(w/2-.5),0,z+h+.75) for a in(-1,1)]; add(V,[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],rf,False)
            [ell(L,P(x,-1.75,z+h-.22),(.17*k,.17*k,.24*k)) for x in np.linspace(-w/2-.6,w/2+.6,int(w*1.3)+2)]
        for s in(-1,1): ell(mat('ff1404',1.7),P(s*.95,-1.5,8.2),(.55*k,.3*k,.55*k)); ell(mat('2a0404'),P(s*.95,-1.85,8.2),(.16*k,.1*k,.3*k)); face_f=[P(s*.3,-1.2,8.9),P(s*1.9,-1.2,8.8),P(s*1.9,-1.2,10.3)]; add(face_f,[(0,1,2)],rf,False)
        ell(rf,P(0,-.7,8.1),(1.9*k,.8*k,1.35*k)); add([P(-.2,-1.7,7.9),P(.2,-1.7,7.9),P(0,-2.0,7.3)],[(0,1,2)],g,False)
        pt_(*P(0,-5,3),900*k*k,(1,.22,.1),1.0*k)
    if nr: ship((3.5,48,.2),1.35)
    else: ell(mat('ff0800',.42),(6,140,4.2),1.7,None,16); pt_(6,136,4,9000,(1,.2,.1),1); [box(mat('ff4a24',2.2-.2*i),(6+.4*sin(i*2),128-i*7,.25),(2.6-.1*i,.9,.04)) for i in range(9)]
    if nr: [box(mat('ff4a24',1.6),(3.5+rng.uniform(-5,5)*(1-i/40),45-i*1.1,.25),(rng.uniform(.5,2.2),.25,.04)) for i in range(32)]
    world((.10,.14,.28),.8); sun((.4,.6,-.6),.9,(.6,.72,1),.05); area((-6,-22,16),260,5,(.4,.5,-.6),(1,.72,.45)); shot_((0,-25,14.2),(0,30,5.2),34,(0,60,4),6,exp=.25)
if K in('w0','w1'):
    nt=K=='w0'; br=T(noisy(['5a3a22','6e4a2c','4a2e1a','8a6238'] if nt else ['3a3038','443840','2e262e'],48,48,cl=1),'br',4,.95); cr=T(noisy(['c9a878','b8945e','dcc298'] if nt else ['4a4048','544850'],32,32,cl=1),'cr',5,.95); dk=mat('2a1a10' if nt else '241e26',0,.9)
    ell(br,(0,0,0),(.95,.72,1.15),None,40); ell(cr,(0,-.25,-.15),(.62,.56,.85),None,30); ell(br,(0,-.08,1.25),(.88,.72,.74),None,40)
    for s in(-1,1):
        tube(dk,[(s*.5,-.1,1.7),(s*.72,-.12,2.05),(s*.86,-.12,2.38)],[.24,.15,.01],10); ell(cr,(s*.36,-.58,1.3),(.38,.18,.38),None,28)
        ell(mat('ffc428',2.6) if nt else mat('e8b84a',.6,.3),(s*.36,-.72,1.3),(.25,.1,.25),None,28); ell(mat('0c0806'),(s*.36,-.82,1.3),(.1,.05,.12),None,16)
        if nt: # 広げたつばさ
            for L,(n,l,z0,m) in enumerate(((11,2.5,.35,br),(9,1.6,.45,cr),(8,1.0,.5,br))):
                for i in range(n):
                    t=i/(n-1); b=Vector((s*(.7+2.0*t),.05+.06*L,z0+.75*t-.5*t*t)); d=Vector((s*(.25+1.1*t),.0,-1.0+.75*t)).normalized()*l*(1-.25*t); e=b+d; nrm=d.cross(Vector((0,1,0))).normalized()*.2; add([b-nrm*.6,b+nrm*.6,b.lerp(e,.75)+nrm,e,b.lerp(e,.75)-nrm],[(0,1,2,3,4)],m,False)
            tube(br,[(s*.6,.05,.5),(s*1.7,.05,1.05),(s*2.9,.05,.85)],[.3,.2,.06],12)
        else: ell(br,(s*.82,.05,-.1),(.3,.55,1.0),Matrix.Rotation(s*.12,3,'Y'),26); [tube(mat('8a6a30',0,.6),[(s*.3+a*.12,-.3,-1.1),(s*.3+a*.18,-.55,-1.22)],.05,6) for a in(-1,0,1)]
    add([(-.1,-.78,1.15),(.1,-.78,1.15),(0,-.98,.86)],[(0,1,2)],mat('d9a441',0,.5),False)
    if nt: world((.12,.17,.32),.9); area((-4,-4,7),420,4,(.5,.5,-.8),(.6,.74,1)); shot_((0,-16,-1.0),(0,0,.5),58,(0,0,1),8,760,520,True)
    else: world((.5,.6,.75),.7); sun((.3,-.7,-.5),2.4,(1,.9,.7),.04); shot_((0,-18,-2.2),(0,0,.5),120,(0,0,1),8,420,520,True)
if K in('ka','kb'):
    M=Matrix.Rotation(-.1,3,'X'); halftag(-1 if K=='ka' else 1,(0,0,0),M); world((.5,.56,.72),.8); area((-4,5,9),500,3.5,(.4,-.5,-1),(1,.92,.78)); area((5,-4,7),230,5,(-.5,.4,-.8),(.8,.88,1)); area((0,-8,3),100,4,(0,1,-.3),(1,.8,.6)); shot_((0,-1,15),(0,0,0),92,(0,0,0),4,460,640,True)
