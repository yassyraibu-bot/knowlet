"""名所8か所を、ドットの模様を貼った立体の箱庭で描く（ギルドの広間と同じ作り）。python hd.py 場所 [大きさ] [回数]
住人は立てず、立つ位置(PT)だけ返す。外の素材は使わない"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
K=sys.argv[1]; Q=float(sys.argv[2]) if len(sys.argv)>2 else 1; N=int(sys.argv[3]) if len(sys.argv)>3 else 40
import bg; from bg import *
from PIL import ImageDraw
import json; O='/tmp/w/bt/hd/'; os.makedirs(O,exist_ok=True)
T=lambda a,n,sc=1.5,r=.9:tmat(a,n,sc,rough=r)
def disc(m,c,r,h,n=32): return tube(m,[(c[0],c[1],c[2]),(c[0],c[1],c[2]+h)],[r,r] if not hasattr(r,'__len__') else r,n)
def ring(m,c,r,t,ax='y',n=48,a0=0,a1=2*pi):
    P=[a0+(a1-a0)*i/n for i in range(n+1)]; return tube(m,[(c[0]+r*cos(a),c[1],c[2]+r*sin(a)) if ax=='y' else (c[0]+r*cos(a),c[1]+r*sin(a),c[2]) for a in P],t,8)
def tri(m,c,r,t=.05,y=0):
    for k in range(3): a=pi/2+k*2*pi/3; tube(m,[(c[0]+.5*r*cos(a)+.42*r*(1-s*.9)*cos(a+pi+s*9),c[1],c[2]+.5*r*sin(a)+.42*r*(1-s*.9)*sin(a+pi+s*9)) for s in[i/40 for i in range(41)]],t,6)
def pt(x,y,z,e,col=(1,.55,.24),s=.15): area((x,y,z),e,s,col=col,t='POINT')
def blocks(f,mats,xr=(-16,17),yr=(-9,26)):
    for x in range(*xr):
        for y in range(*yr):
            r=f(x,y)
            if r: box(mats[r[1]],(x,y,r[0]-1),(1,1,2))
def roof(c,w,d,h,m):
    x,y,z=c; v=[(x-w/2,y-d/2,z),(x+w/2,y-d/2,z),(x+w/2,y+d/2,z),(x-w/2,y+d/2,z),(x-w/2,y,z+h),(x+w/2,y,z+h)]; add([Vector(q) for q in v],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],m,False)
def cone(m,c,r,h,n=16): tube(m,[c,(c[0],c[1],c[2]+h)],[r,.02],n)
def fire(x,y,z,s=1,e=14):
    for i in range(7): q=random.uniform(-.16,.16)*s; h=random.uniform(.3,.75)*s; tube(mat(('ffb040','ff7a2a','ffe08a')[i%3],e),[(x+q,y,z),(x+q*1.2,y,z+h*.55),(x+q*.3,y,z+h)],[.1*s,.08*s,.01],6)
def cards(pal,n,f,w=.8,h=.75,fl=(None,),name='t'):
    M=[tmat(tuft(pal,fl=q),name+str(i),alpha=True,proj='UV') for i,q in enumerate(fl)]
    for i in range(n):
        p=f()
        if p: card(M[i%len(M)],p,w,h,rng.uniform(-.5,.5))
def trees(pals,L,w=6.4,h=8.6,name='tr'):
    M=[tmat(tree(p),name+str(i),alpha=True,proj='UV') for i,p in enumerate(pals)]
    for i,(x,y,z,s) in enumerate(L): card(M[i%len(M)],(x,y,z),w*s,h*s)
def lamp(x,y,h=2.6,e=240,c='ffbe62',col=(1,.58,.24)):
    ir=mat('2a2c34',0,.5,.5); tube(ir,[(x,y,0),(x,y,h)],.07,8); disc(ir,(x,y,0),.2,.2,10); box(ir,(x,y,h+.02),(.42,.42,.08)); ell(mat(c,15),(x,y,h+.27),.17); cone(ir,(x,y,h+.5),.32,.3,8); pt(x,y-.25,h+.3,e,col)
def crate(m,x,y,s,z=0): box(m,(x,y,z+s/2),(s,s,s),Matrix.Rotation(.3*x,3,'Z'))
def barrel(wd,x,y,z=0): ir=mat('2c2a28',0,.5,.5); tube(wd,[(x,y,z),(x,y,z+.6),(x,y,z+1.2)],[.4,.5,.4],14); [tube(ir,[(x,y,z+q),(x,y,z+q+.1)],.49,14) for q in(.2,.9)]
def water(pal,c,s,r=.12,name='wt',sc=1.2):
    m=T(noisy(pal,64,64,cl=4),name,sc,r); return box(m,c,s)
def sky(cols,cloud=None,star=0,y=82,cy=.55,seed=3,em=1,moon=None):
    """ドットの空。cols=下から上の色、cloud=雲の色(明,中,暗)"""
    W,H=300,200; g=np.random.default_rng(seed); C=hx(*cols); t=np.linspace(0,1,H)[:,None]+g.normal(size=(H,W))*.004; B=np.tile(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.5,(H//4+1,W//4+1))[:H,:W]; q=np.clip(np.floor(t*22+B*.9)/22,0,1)*(len(C)-1); i=np.clip(q.astype(int),0,len(C)-2); f=(q-i)[...,None]; a=C[i]*(1-f)+C[i+1]*f
    if star:
        for _ in range(star): x,yy=g.integers(W),int(H*(.25+.75*g.random())); a[yy,x]=a[yy,x]*.3+np.array([.9,.95,1])*(.4+.8*g.random())
    if cloud:
        P=hx(*cloud)
        for _ in range(15):
            cx,cz=g.uniform(0,W),H*(cy+g.normal()*.16); w=g.uniform(14,40); L=[(cx+g.normal()*w*.5,cz+abs(g.normal())*w*.1,g.uniform(.16,.34)*w) for _ in range(11)]; L.sort(key=lambda b:-b[1])
            for bx,bz,br in L:
                for zz in range(int(max(cz-2,bz-br)),int(bz+br)+1):
                    for xx in range(int(bx-br),int(bx+br)+1):
                        if 0<=zz<H and 0<=xx<W and math.hypot(xx-bx,(zz-bz)*1.15)<br: l=((zz-bz)+(xx-bx)*.35)/br+g.normal()*.12; a[zz,xx]=P[0 if l>.35 else 1 if l>-.25 else 2]
    if moon:
        mx,mz,mr,mc=moon
        for zz in range(H):
            for xx in range(W):
                d=math.hypot(xx-mx*W,zz-mz*H); k=max(0,1-d/(mr*5))**2*.5; a[zz,xx]=a[zz,xx]*(1-k)+hx(mc)[0]*k
                if d<mr: a[zz,xx]=hx(mc)[0]*(1.0 if (xx*3+zz*5)%11 else .93)
    m=tmat(np.dstack([a[::-1],np.ones((H,W))]),'sky',proj='UV'); b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); tx=next(n for n in m.node_tree.nodes if n.type=='TEX_IMAGE'); b.inputs['Base Color'].default_value=(0,0,0,1); [m.node_tree.links.remove(l) for l in list(b.inputs['Base Color'].links)]; m.node_tree.links.new(tx.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em; b.inputs['Roughness'].default_value=1
    o=card(m,(0,y,-16),100,66.7); o.visible_diffuse=False; return o
def near(pal,L,name='nr'):
    """手前のぼけた枝葉"""
    M=tmat(tree(pal),name,alpha=True,proj='UV')
    for x,y,z,s in L: card(M,(x,y,z),6*s,8*s)
PTS={}
def done(at=(0,3.2,2.1),loc=(0,-15.5,6.3),lens=41,f=.075,exp=0,foc=(0,1.4,1)):
    W,H=int(900*Q),int(1200*Q); w=cam(loc,at,lens,foc,f,'x',W,H,N); s=bpy.context.scene; s.view_settings.exposure=exp; s.render.filepath=f'{O}{K}raw.png'
    pp=lambda p:[round(w(p)[0],4),round(1-w(p)[1],4)]
    R={k:pp(p) for k,p in PTS.items()}; x,y,z=ME; R['me']=pp(ME); R['u']=round(abs(w((x+.5,y,z))[0]-w((x-.5,y,z))[0]),4); json.dump(R,open(f'{O}{K}.json','w')); print('PT',R); go()
STONE=['857f7a','96908a','746e6c']; gold=lambda:mat('d0a040',.12,.35,.7)
reset(); ME=(1.9,.4,0)
if K in('fountain','spring','spring0','spring1','shore'): # 海を閉め切った低い土地の、真水の泉。奥は石の堤と水門、その向こうは高い海。spring=街ができる前
    F=K=='fountain'; B0=K=='shore'; E0=K in('spring0','spring1','shore'); cob=T(bricks(['a59c88','b5ab95','93897a','a89f8d'],'6a6f5c',64,64,16,16,18),'c',1.3); st=T(bricks(['9a968c','aaa59a','8a867e'],'55564c',64,64,16,8,10),'s'); dk=T(bricks(['8a8578','989284','78746a'],'4a4a44',64,64,16,8,16),'dk',1.5); gr=T(noisy(['7c9450','8ea65c','6a8446','a0b46c'],64,64),'g'); sd=T(noisy(['cdb88e','d8c69e','bca67c','c4ae86'],64,64),'sd'); ir=mat('3a3c44',0,.5,.5); wd=T(planks(['7a5638','8a6442','6a4a30'],pw=16),'wd')
    def g(x,y):
        d=math.hypot(x*.85,y-3)
        if F and (d<5.4 or abs(x)<1.6): return (0,1)
        return (0,2) if d<(7.4 if F else 6.2)+.8*sin(x*1.9+y) or y>8 else (.1,0)
    blocks((lambda x,y:(0,2)) if E0 else g,[gr,cob,sd]); c=(-.4,4.6)
    def foot(x,y,k,ux=.3,uy=.954): # ぬれた小さな靴あと。つま先とかかとに分け、歩く向き(ux,uy)にそろえる
        px,py=-uy,ux; x+=px*.16*k; y+=py*.16*k; m=mat('54432e',0,.4)
        for f,w,l in((.16,.115,.27),(-.28,.09,.12)):
            V=[(x+ux*(f+l*cos(t))+px*w*sin(t),y+uy*(f+l*cos(t))+py*w*sin(t),.015) for t in[i*pi/8 for i in range(16)]]; add([Vector(q) for q in V],[tuple(range(16))],m,False)
    if F:
        disc(st,(*c,0),3.1,.25,40); disc(st,(*c,.2),2.85,.75,40); disc(T(noisy(['3f9fb8','56b4c6','3488a6','7fd0d8'],64,64,cl=3),'w0',1.6,.08),(*c,.9),2.6,.08,40); ring(st,(*c,.98),2.72,.2,'z',40)
        tube(st,[(*c,.9),(*c,1.2),(*c,2.3)],[.7,.4,.35],16); tube(st,[(*c,2.1),(*c,2.55),(*c,2.75)],[.4,1.5,1.62],28); disc(mat('7fd0e0',.5,.1),(*c,2.72),1.45,.05,28); tube(st,[(*c,2.7),(*c,3.7)],[.3,.22],14); tube(st,[(*c,3.55),(*c,3.9),(*c,4.05)],[.25,.8,.88],22); disc(mat('9fe0ea',.7,.1),(*c,4.03),.78,.04,22); tube(gold(),[(*c,4.0),(*c,4.55)],[.2,.07],10)
        wt=mat('bfe6ee',.55,.2)
        for i in range(16):
            a=i*2*pi/16+.1
            for r0,z0,z1 in((.86,4.02,2.75),(1.6,2.72,.98)): tube(wt,[(c[0]+(r0+.28*s**.5)*cos(a),c[1]+(r0+.28*s**.5)*sin(a),z0+(z1-z0)*s*s) for s in(0,.3,.6,.85,1)],[.03,.026,.022,.02,.04],5)
        # 吹き上がる水。口から何本もの弧に分かれて、上の皿へ落ちる（1本の太い柱にすると、ろうそくに見える）
        R2=np.random.default_rng(4); w2=mat('cdeef5',.5,.15)
        for i in range(26):
            a=i*2*pi/26+R2.uniform(-.1,.1); r0=R2.uniform(.34,.78); h=R2.uniform(1.05,1.75); P=[]
            for q in range(13): u=q/12; P.append((c[0]+r0*u*cos(a),c[1]+r0*u*sin(a),4.5+h*4*u*(1-u)*(1 if u<.5 else 1)-.42*u))
            tube(w2,P,[.034-.012*abs(q/12-.35)*2 for q in range(13)],5)
            for q in range(3): u=R2.uniform(.3,.95); k=R2.uniform(.9,1.25); ell(w2,(c[0]+r0*u*k*cos(a+.1),c[1]+r0*u*k*sin(a+.1),4.5+h*4*u*(1-u)-.42*u+R2.uniform(-.05,.18)),R2.uniform(.02,.042),None,8)
    elif B0:
        def hull(x0,y0,a,t):
            M=Matrix.Translation((x0,y0,.12))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(t,4,'X'); n=14; rows=[]
            for i in range(n+1):
                u=-1+2*i/n; w=.95*(1-abs(u)**2.4)**.7+.02; z=.35*u*u; rows.append([(2.3*u,w,.75+z),(2.3*u,w*.82,.3+z*.8),(2.3*u,w*.3,z*.6),(2.3*u,-w*.3,z*.6),(2.3*u,-w*.82,.3+z*.8),(2.3*u,-w,.75+z)])
            V=[M@Vector(p) for r in rows for p in r]; add(V,[(i*6+j,i*6+j+1,i*6+j+7,i*6+j+6) for i in range(n) for j in range(5)],wd,False)
            for s_ in(0,5): tube(mat('5a3a22'),[tuple(M@Vector(r[s_])) for r in rows],.07,6)
            for u in(-.45,.3): box(wd,tuple(M@Vector((2.3*u,0,.55))),(.35,1.5,.08),Matrix.Rotation(a,3,'Z')@Matrix.Rotation(t,3,'X'))
            tube(wd,[tuple(M@Vector((.9,-.1,.3))),tuple(M@Vector((1.5,.5,2.0)))],.07,7)
        hull(-2.5,1.6,.55,-.5); [box(wd,(x,y,.06),(1.5,.22,.07),Matrix.Rotation(r,3,'Z')) for x,y,r in((-4.4,-.9,.5),(-.9,-.7,-.4),(3.9,1.2,1.0))]
        for x,y,a,b in((3.6,4.2,1.5,.6),(-4.6,6.4,1.7,.6),(2.9,-2.2,1.0,.45)): o=disc(mat('6fb6c4',.05,.05),(x,y,.0),1,.02,28); o and setattr(o,'scale',(a,b,1))
        for i in range(19): foot(.75+.5*sin(i*.28)*.8,-3.6+.66*i,-1 if i%2 else 1,.12*cos(i*.28),.99)
        for i in range(12): a=i*2*pi/12; rock(st,(.9+1.5*cos(a),9.4+1.0*sin(a),.15),(.7,.5,.5),i+3,(0,0,a),.14,3)
        ell(mat('9fe6f2',1.2,.1),(.9,9.4,.1),(1.3,.8,.08))
    else:
        disc(T(noisy(['4fb4cc','6cc8d8','3c9cba','96e0e6'],64,64,cl=3),'w0',1.6,.06),(*c,.02),2.5,.14,40); ell(mat('d8fbff',1.1,.1),(*c,.17),(.75,.6,.1)); ell(mat('f0ffff',1.6,.1),(*c,.24),(.3,.26,.12))
        for i in range(19): a=i*2*pi/19; rock(st,(c[0]+2.72*cos(a),c[1]+2.6*sin(a),.18),(.95,.8,.55+.3*((i*7)%3)),i+3,(0,0,a),.14,3)
        if not F: [foot(1.75-.13*i,-5.2+.62*i,-1 if i%2 else 1,-.2,.98) for i in range(11)] # 泉へ向かう足あと
    PTS['jet']=(*c,6.4); PTS['pool']=(c[0],c[1]-2.4,1)
    # 街を囲む、大昔の巨大な水門と壁。あいだは、F と spring では内側の海、潮が引いた朝（E0）は海の底
    exec(open(os.path.dirname(os.path.abspath(__file__))+'/daimon.py').read(),globals()); DM=Dai(1.4,light=3 if F else 2,moss=14); R0=82; F_=lambda a:(Vector((R0*sin(a),R0*cos(a)-12,0)),Vector((sin(a),cos(a),0))); ga=rd(8.6); gw=.098
    DM.wall(F_,rd(-34),ga-gw,70,10.5,1.9,.8,7,2); DM.wall(F_,ga+gw,rd(34),60,10.5,1.9,.8,7,2)
    def at_(a,k): p,e=F_(a); return Matrix.Translation(p)@Matrix(((e.y,e.x,0,0),(-e.x,e.y,0,0),(0,0,1,0),(0,0,0,1)))@Matrix.Scale(k,4)
    DM.gate(at_(ga,.95),1 if E0 and K!='spring1' else 0)
    for a in(-27,-17,-7,21,30): M=at_(rd(a),.66); DM.bx(M,DM.dk,(0,0,-2),(5,5.6,4),(.94,.94)); DM.bx(M,DM.st,(0,0,2),(4.5,5,15.5),(.84,.84)); DM.bx(M,DM.tp,(0,0,17.5),(4.4,5,.7)); DM.bx(M,DM.br,(0,0,18.2),(3.2,3.2,2),(.25,.25)); DM.rg(M,DM.go,(0,0,21.2),.9,.16,28)
    if F: # 泉の広場のふちの、低い石積み
        for x in np.arange(-15,17,1.0): box(dk,(x,12.2,.3),(1,1.6,1.4)); box(st,(x,12.0,1.05),(1,1.9,.2))
    if E0: # 潮の引いた海の底
        V=[((i/79-.5)*190,24+j/59*60,.0+.25*noise.noise(Vector((i*.3,j*.25,3)))) for j in range(60) for i in range(80)]; add(V,[(q*80+i,q*80+i+1,q*80+i+81,q*80+i+80) for q in range(59) for i in range(79)],sd)
        for i in range(16): x,y=rng.uniform(-24,26),rng.uniform(26,62); o=disc(mat('6fb6c4',.05,.05),(x,y,.24),1,.03,28); [setattr(v,'co',Vector((x+(v.co.x-x)*(1.2+i%4),y+(v.co.y-y)*(.8+i%3*.5),v.co.z))) for v in o.data.vertices]
        for i in range(30): rock(mat(('6f7a68','8a8a76','5f6a62')[i%3],0,1),(rng.uniform(-26,28),rng.uniform(25,62),.2),(rng.uniform(.6,2.2),rng.uniform(.6,1.6),rng.uniform(.4,1.3)),i+80,(0,0,i),.2,3)
    else:
        m=T(noisy(['2f8fac','3fa4bc','2a7f9c','6cc2cc'],64,64,cl=4),'sea',.55,.22); box(m,(0,66,-.62),(190,106,1))
        for i in range(60): box(mat('e8f6f4',.35),(rng.uniform(-28,30),rng.uniform(16,64),-.1),(rng.uniform(1,3.4),.3,.05))
    # 左右の石。片方は、あとで線が引かれる石
    for x in(() if B0 else (-4.7,)): rock(st,(x,7.2,1.3),(1.5,.5,2.8),int(x*9),(0,0,0),.06,4); tri(mat('dbe8c8',.35),(x,6.85,1.7),.85,.06) if F else None
    # 置かれた灯り
    if not E0: lamp(2.9,4.0,1.9,300)
    if E0: # 海の底だった朝。草はなく、ぬれた海草と貝だけ
        cards(['5f7446','71864e','4c6040'],26,lambda:(lambda x,y:None if math.hypot(x*.85,y-3)<4.6 or abs(x-1)<1.6 else (x,y,0))(rng.uniform(-9,9),rng.uniform(-4,11)),.8,.42,name='kk')
        for i in range(9): x=(-1)**i*rng.uniform(4.4,9); rock(mat(('7a8478','8f8f7c')[i%2],0,1),(x,rng.uniform(1,11),.15),(rng.uniform(.5,1.3),rng.uniform(.5,1),rng.uniform(.4,.9)),i+60,(0,0,i),.18,3)
    else:
        cards(['8a9a50','a4b060','6f8444','c0c47a'],300,lambda:(lambda x,y:None if math.hypot(x*.85,y-3)<(30 if B0 else 7 if F else 6.4) or abs(x)<1.9 and F else (x,y,.1))(rng.uniform(-10,10),rng.uniform(-7,10)),fl=(None,None,['f4f0e0','ffd86a'],None))
        cards(['b8a860','d0bc78','988c4c'],46,lambda:(lambda s:(s*rng.uniform(5.2,9),rng.uniform(6.5,10),0))(rng.choice([-1,1])),.9,1.5,name='rd')
    if E0: pass
    elif F: cards(['548a3c','6fa548'],60,lambda:(lambda a:(c[0]+3.35*cos(a),c[1]+3.3*sin(a),0))(rng.uniform(pi*.95,pi*2.05)),.7,.6,fl=(['d878b0','f4b0d8'],['f4f0e0','c090e0']),name='ff')
    else: cards(['7a9a48','94b058'],26,lambda:(lambda a:(c[0]+3.2*cos(a),c[1]+3.0*sin(a),0))(rng.uniform(pi*1.0,pi*2)),.7,.55,name='ff')
    for i in range(12): x,y=rng.uniform(-6,6),rng.uniform(-5,2); (abs(x)>2 or not F) and rock(mat(('f4e8da','e8c8b8','d8d4cc')[i%3]),(x,y,.1),(.2,.16,.1),i,(0,0,i),.1,2)
    sky(('e8eee0','c6e0e6','8cc0dc','5a9cd0','4484c0') if F else ('e8f2ea','c2e4ec','86c4e4','569cd6','4084c8'),('fffaf0','e6eef4','b8cfe2')); near(['a8b060','848e48','667440','4a5a36','34422a'],[(-3.5,-7,3.1,.34)])
    ME=(2.5,.2,0); world((.42,.55,.82),.6); sun((-.62,.35,-.55),8.5 if F else 6.5,(1,.84,.58) if F else (1,.88,.72),.015); mist((0,40,5),(150,60,16),.0007 if F else .0014,(.9,.96,1)); done(exp=-.1,f=.2)
if K=='clock': # 時計塔の中。文字盤の裏から差す光と歯車
    wl=T(bricks(['5c6460','6a726c','4e5652','646a66'],'262c2a',64,64,16,8,8),'w'); wd=T(planks(['6a4830','7a5638','5a3c28'],pw=16),'wd'); fl=T(planks(['7a5638','8a6442','6a4a30'],pw=16),'fl',1.2,.5); gd=gold(); ir=mat('3a342c',0,.4,.7); br=mat('a8702c',0,.35,.8)
    box(fl,(0,2,-.5),(24,24,1)); box(wl,(0,9.5,7),(24,1,20)); [box(wl,(s*6.2,3,7),(1,16,20)) for s in(-1,1)]; [box(wd,(x,8.8,7),(.6,.6,20)) for x in(-5.2,5.2)]; [box(wd,(0,8.7,z),(12,.6,.6)) for z in(.9,10.3)]
    im=Image.new('RGBA',(168,168),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse((1,1,166,166),fill='#f2e6c4',outline='#2a2420',width=3); d.ellipse((24,24,143,143),outline='#5a4a34',width=2)
    from PIL import ImageFont; ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',15) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf') else ImageFont.load_default()
    for i,t in enumerate('XII I II III IV V VI VII VIII IX X XI'.split()): a=i*pi/6; d.text((83.5+70*sin(a),83.5-70*cos(a)),t,fill='#2a2018',font=ft,anchor='mm')
    for i in range(60): a=i*pi/30; r=57 if i%5 else 54; d.line((83.5+r*sin(a),83.5-r*cos(a),83.5+59*sin(a),83.5-59*cos(a)),fill='#4a3a28')
    c=(-.2,8.55,5.9); card(tmat(np.asarray(im)/255.,'dial',alpha=True,proj='UV',em=1.5),(c[0],c[1],c[2]-3.1),6.2,6.2); ring(gd,c,3.15,.2); ring(br,(c[0],c[1]-.1,c[2]),3.45,.14); tri(mat('8a6a34',.1),(c[0],c[1]-.08,c[2]),1.5,.05)
    for a,l,w in((.0,2.5,.09),(2.2,1.7,.13)): tube(mat('1c1814',0,.4),[(c[0]-.4*sin(a),c[1]-.2,c[2]-.4*cos(a)),(c[0]+l*.7*sin(a),c[1]-.2,c[2]+l*.7*cos(a)),(c[0]+l*sin(a),c[1]-.2,c[2]+l*cos(a))],[w*.6,w,.01],6)
    ell(gd,(c[0],c[1]-.25,c[2]),.2); PTS['dial']=c
    def gear(x,y,z,r,m,n=14,ph=0):
        ring(m,(x,y,z),r,.17); ring(m,(x,y,z),r*.35,.12); ell(m,(x,y,z),.2)
        for i in range(n): a=ph+i*2*pi/n; box(m,(x+(r+.2)*cos(a),y,z+(r+.2)*sin(a)),(.3,.3,.3),Matrix.Rotation(-a,3,'Y'))
        for i in range(5): a=ph+i*2*pi/5; tube(m,[(x,y,z),(x+r*cos(a),y,z+r*sin(a))],.08,6)
    gear(-4.6,7.9,2.2,1.5,br); gear(-2.7,7.6,1.2,.85,gd,10,.2); gear(4.5,7.8,3.0,1.7,br,16,.1); gear(3.2,7.5,1.1,.8,ir,10); gear(-4.9,7.8,9.2,1.3,ir); gear(4.6,7.9,9.0,1.5,br,14)
    gear(-5.0,-3.2,1.2,1.3,ir,12); tube(ir,[(5.3,6.5,0),(5.3,6.5,13)],.06); [tube(br,[(x,6.5,z),(x,6.5,z+1.3)],.28,14) for x,z in((5.3,3.5),(4.6,5.0))]; tube(ir,[(4.6,6.5,6),(4.6,6.5,13)],.04)
    box(wd,(-4.3,3.6,.55),(2.4,1.1,1.1)); [ring(gd,(-4.9+i*.55,3.3,1.33),.18,.05) for i in range(3)]; tube(mat('e8dcc0'),[(-3.5,3.5,1.1),(-3.5,3.5,1.4)],.07); ell(mat('ffc062',13),(-3.5,3.5,1.5),.08); pt(-3.5,3.2,1.8,90); barrel(wd,5.0,3.9); crate(wd,4.9,2.2,.8); lamp(-5.2,.6,2.2,140); lamp(5.2,-.6,2.2,140)
    box(mat('284a44'),(0,.8,.012),(3.1,7,.03)); box(gd,(0,.8,.006),(3.4,7.3,.02))
    area((-.2,6.6,6.2),900,5,(0,-.8,-.6),(1,.84,.55)); area((0,-7,8),260,5,(0,.8,-.6),(.55,.7,1)); world((.14,.2,.28),.55); ME=(1.7,1,.03); done(exp=.1)
if K=='bridge': # 夕焼けの海と、石の塔のつり橋
    st=T(bricks(['9a8f86','aaa095','877d76'],'4c4642',64,64,16,8,14),'s'); pv=T(bricks(['8f8678','9f9686','7d7468'],'514c40',64,64,16,16,24),'p',1.3); wd=T(planks(['7a5638','8a6442','6a4a30'],pw=16),'wd'); gr=T(noisy(['6b7a34','7d8a3c','5a6a2e'],64,64),'g'); ir=mat('4a3a30',0,.6); rf=T(bricks(['4a5a78','566888','3e4c68'],'262c3e',64,64,8,8),'rf')
    m=T(noisy(['3a5c78','466a84','2f4e6a','5a7e92'],64,64,cl=4),'sea',.8,.16); box(m,(0,30,-2.2),(90,80,1))
    blocks(lambda x,y:(0,1) if y<3.4+.6*sin(x*1.7) and abs(x)<5 else ((.2+.2*((x*7+y*3)%2),0) if y<3.6+.8*sin(x*1.3+1) else None),[gr,pv],(-12,13),(-9,6))
    for x in range(-11,12): rock(st,(x,4.6+.6*sin(x*1.7),-1.2),(1.3,1.1,2.1),x+40,(0,0,x),.15,3)
    for x,s in((-4.1,1),(4.9,1)): # 塔は奥へ二つ
        for y in(8.5,11): box(st,(x,y,2.4),(1.5,1.3,9.6)); box(st,(x,y,7.3),(1.8,1.6,.35)); cone(rf,(x,y,7.5),1.15,2.5,4); [box(mat('ffc870',7),(x,y-.68,z),(.25,.08,.7)) for z in(2.6,5.4)]
        box(st,(x,9.75,5.6),(1.1,2,.9)); rock(st,(x,9.6,-1.9),(3.4,4,1.8),int(x*5),(0,0,0),.12,4)
    for x in np.arange(-9,10,.55): box(wd,(x,9.75,1.9+.25*cos(x*.33)),(.5,2,.16))
    for y in(8.7,10.8):
        for a,b,z0,sg in((-4.1,4.9,7,4.3),(-12,-4.1,7,3),(4.9,13,7,3)): P=[(a+(b-a)*i/24,y,(z0 if a>-10 or i>12 else z0)-sg*4*(i/24)*(1-i/24)) for i in range(25)]; tube(ir,P,.07,6); [tube(ir,[p,(p[0],y,2)],.025,4) for p in P[1:-1:2] if p[2]>2.1]
        tube(wd,[(-10,y,2.7),(10,y,2.7)],.05,5)
    # 橋の先の小島。その向こうは、どこまでも海
    for x,y,z,a,b,c_ in((8.6,26,-1.6,5.2,3.4,2.2),(11.4,27,-1.5,4.2,3.0,2.8),(5.6,26.5,-1.9,2.6,2.2,1.5)): rock(st,(x,y,z),(a,b,c_),int(x*7),(0,0,x),.18,4)
    box(wd,(4.0,25.2,-1.35),(3.6,.7,.15)); [tube(wd,[(x,25.0,-2.6),(x,25.0,-.9)],.09,6) for x in(2.5,3.9,5.3)]
    for i in range(34): x,y=rng.uniform(-24,26),rng.uniform(16,62); box(mat('ffd9b0',.5),(x,y,-1.66),(rng.uniform(.6,2.4),.16,.03))
    PTS['sun']=(1.2,80,3); sky(('ffd08a','ffa866','f07e5e','b0587a','5f4a86','3c3c72'),('ffd9a0','e88a6a','9a5a7e'),cy=.5,moon=(.512,.335,8,'fff0c4'),em=1.25); near(['d89a4a','a86a34','7a4a2c','4a3026','301f20'],[(3.35,-7,4.5,.5)])
    lamp(-4.2,1.6,2.5,260); barrel(wd,4.5,2.5); crate(wd,3.5,3.0,.9); crate(wd,4.3,1.3,.7); [tube(wd,[(x,3.1,0),(x,3.1,.9)],.13,8) for x in(-2.6,-.6,1.4)]; tube(mat('c8a878'),[(-2.6+4*i/16,3.1,.8-.3*abs(sin(i*pi/8))) for i in range(17)],.05,6)
    cards(['a8a04c','c8b85a','848a3c','dcc870'],210,lambda:(lambda x,y:(x,y,.2) if abs(x)>4.6 or y>2.8 else None)(rng.uniform(-8.5,8.5),rng.uniform(-7,3.6)),fl=(None,None,['f4e0c0','ffb86a']))
    world((.5,.36,.56),.7); sun((-.1,-.9,-.3),9,(1,.55,.26),.02); area((0,-6,7),420,6,(0,.7,-.6),(.7,.7,1)); mist((0,34,6),(90,36,20),.006,(1,.8,.66)); ME=(1.5,.5,0); done(at=(0,3.2,2.5),exp=0)
if K=='library': # 高い窓から光が差す、二階建ての書庫
    wd=T(planks(['6a4028','7a4c30','5a3420'],pw=16),'wd'); fl=T(bricks(['7e5632','8c623a','6e4a2c'],'3e2818',64,64,32,8),'fl',1.3,.45); wl=T(noisy(['d8c8a4','e2d4b2','ccba94'],64,64),'pl'); gd=gold(); rd_=mat('7a1e28')
    box(fl,(0,2,-.5),(24,24,1)); box(wl,(0,10,7),(24,1,20)); [box(wl,(s*6.6,3,7),(1,16,20)) for s in(-1,1)]
    def shelf(x,y,z,w,h,yaw=0):
        M=Matrix.Rotation(yaw,3,'Z'); P=lambda a,b,c_:Vector((x,y,z))+M@Vector((a,b,c_)); box(mat('2a1810'),P(0,.2,h/2),(w,.3,h),M); [box(wd,P(s*w/2,0,h/2),(.18,.75,h),M) for s in(-1,1)]; n=max(2,int(h/.95))
        for i in range(n+1): box(wd,P(0,0,i*h/n),(w+.1,.75,.12),M)
        for i in range(n):
            a=-w/2+.14
            while a<w/2-.2: t=rng.uniform(.09,.19); q=rng.uniform(.55,.8)*h/n; box(mat(('8a2a30','2a4a6a','3a6a4a','a87a34','5a3a6a','c8b48a','7a4a2a','24506a')[rng.integers(8)],.02),P(a+t/2,-.12,i*h/n+.06+q/2),(t*.9,.42,q),M); a+=t
    for s in(-1,1):
        for z in(0,5.0): shelf(s*3.95,9.1,z,3.3,3.9); shelf(s*5.85,5.4,z,4.6,3.9,-s*pi/2)
        box(wd,(s*3.9,8.3,4.35),(3.7,2.1,.25)); box(wd,(s*5.4,5.2,4.35),(1.9,8,.25)); [tube(gd,[(s*4.55,y,4.5),(s*4.55,y,5.3)],.04,6) for y in np.arange(1.6,7.3,.5)]; tube(wd,[(s*4.55,1.4,5.35),(s*4.55,7.3,5.35)],.08,6); [tube(gd,[(s*x,7.3,4.5),(s*x,7.3,5.3)],.04,6) for x in np.arange(2.3,4.5,.45)]; tube(wd,[(s*2.1,7.3,5.35),(s*4.55,7.3,5.35)],.08,6); [box(wd,(s*4.6,y,2.15),(.35,.35,4.3)) for y in(1.4,7.2)]
    gl=mat('dff0ff',3.4,.3); box(gl,(0,9.45,5.2),(2.6,.1,6.2)); ell(gl,(0,9.45,8.3),(1.3,.06,1.3)); [box(wd,(x,9.35,5.2),(.1,.12,6.4)) for x in(-1.3,-.43,.43,1.3)]; [box(wd,(0,9.35,z),(2.7,.12,.1)) for z in(2.1,3.6,5.1,6.6,8.2)]; ring(wd,(0,9.35,8.25),1.35,.1,a0=0,a1=pi); tri(gd,(0,9.2,8.7),.8,.05)
    box(rd_,(0,.9,.02),(3.0,9,.03)); box(gd,(0,.9,.01),(3.4,9.4,.02)); box(mat('1f3a5a'),(0,.9,.028),(2.3,8.4,.03)); box(rd_,(0,.9,.036),(1.9,8,.03))
    box(wd,(-3.4,2.8,1.0),(2.6,1.3,.15)); [box(wd,(-3.4+a*1.1,2.8+b*.5,.5),(.16,.16,1)) for a in(-1,1) for b in(-1,1)]; box(mat('f2e8cc',.1),(-3.5,2.6,1.12),(.7,.5,.06)); [box(mat(k),(-4.2,2.9,1.14+i*.13),(.6,.42,.12),Matrix.Rotation(i*.3,3,'Z')) for i,k in enumerate(('8a2a30','2a4a6a','a87a34'))]; tube(gd,[(-2.6,2.9,1.08),(-2.6,2.9,1.55)],.05); ell(mat('ffd890',9),(-2.6,2.9,1.7),(.24,.24,.15)); pt(-2.6,2.5,2,110)
    ell(mat('4a8a9a',.05,.3),(4.0,3.3,1.35),.6); ring(gd,(4.0,3.3,1.35),.7,.05); tube(wd,[(4.0,3.3,0),(4.0,3.3,.7)],[.4,.1],10); [lamp(s*4.9,-.7,2.1,130) for s in(-1,1)]
    for s in(-1,1): ell(mat('ffd890',10),(s*2.3,8.6,4.0),.16); pt(s*2.3,8.1,3.9,90)
    area((0,7.6,5.8),1700,3,(0,-.75,-.66),(.86,.94,1)); area((0,-7,8),260,6,(0,.8,-.6),(1,.8,.6)); world((.24,.2,.24),.5); ME=(1.5,.7,.05); done(exp=0)
if K=='wheel': # 夜の広場。灯りのともった大きな観覧車
    cob=T(bricks(['6e727c','7f838c','5d626e','888a90'],'33363e',64,64,8,8,6),'c',1.3,.4); wd=T(planks(['5a3e2e','6a4a36','4c3426'],pw=16),'wd'); wl=T(noisy(['b8ab94','c8bca2','a89c86'],64,64),'pl'); rf=T(bricks(['4a5470','56607c','3e4862'],'262c3e',64,64,8,8),'rf'); gr=T(noisy(['34503a','3e5c42','2c4634'],64,64),'g'); ir=mat('6a4a30',0,.5,.3); gd=gold()
    blocks(lambda x,y:(0,1) if math.hypot(x*.8,y-2)<7.6 or y<0 else (.15,0),[gr,cob],(-14,15),(-9,22))
    c=(-.3,10.2,5.9); R=4.7
    for y in(9.7,10.7):
        ring(ir,(c[0],y,c[2]),R,.13,n=64); ring(ir,(c[0],y,c[2]),R*.88,.07,n=64); ring(ir,(c[0],y,c[2]),R*.45,.07)
        for i in range(16): a=i*pi/8; tube(ir,[(c[0],y,c[2]),(c[0]+R*cos(a),y,c[2]+R*sin(a))],.05,5)
        for s in(-1,1): tube(wd,[(c[0],y-.2*(10.2-y),c[2]),(c[0]+s*2.6,y+(y-10.2)*.8,0)],[.16,.24],8)
    for i in range(48): a=i*2*pi/48; ell(mat('ffd070' if i%2 else 'ffe8b0',12),(c[0]+(R+.16)*cos(a),9.55,c[2]+(R+.16)*sin(a)),.085)
    tube(gd,[(c[0],9.3,c[2]),(c[0],11,c[2])],.45,14); tri(mat('ffe0a0',4),(c[0],9.22,c[2]),.5,.04)
    for i in range(8): a=i*pi/4+.2; x,z=c[0]+R*cos(a),c[2]+R*sin(a); box(mat(('3a8a8a','a83a3a','c8923a','4a5aa0')[i%4]),(x,10.2,z-.75),(.95,.9,.42)); ell(mat('ffc060',11),(x,10.1,z-.35),(.26,.2,.2)); cone(mat('2f6a6a'),(x,10.2,z-.12),.66,.42,8); tube(ir,[(x,10.2,z),(x,10.2,z-.2)],.05)
    PTS['hub']=c; disc(T(bricks(STONE,'45423c',64,64,16,8),'pl2'),(c[0],10.2,0),3.6,.35,36)
    for x,y,w,h in((-6.6,8.5,3.4,2.7),(6.7,8.2,3.4,2.9),(-7.6,14,4.2,3.6),(7.8,14.5,4.4,3.8)):
        box(wl,(x,y,h/2),(w,3,h)); roof((x,y,h),w+.7,3.8,2.1,rf); [box(mat('ffb04a',6),(x+u,y-1.54,1.5),(.6,.08,.8)) for u in(-.8,.8)]; [box(wd,(x+u,y-1.55,h/2),(.18,.1,h)) for u in(-w/2+.1,0,w/2-.1)]; box(wd,(x,y-1.55,h-.1),(w,.12,.2)); pt(x,y-2.2,1.6,90)
    for x,cs in((-4.6,('b83a3a','f0e6d0')),(4.9,('2f6a8a','f0e6d0'))): # 屋台
        box(wd,(x,4.6,.5),(2.2,.9,1)); [tube(wd,[(x+s*1.05,4.2,0),(x+s*1.05,4.2,2.5)],.06) for s in(-1,1)]; [box(mat(cs[i%2]),(x-1.1+i*.37,4.3,2.55),(.36,1.6,.1),Matrix.Rotation(.35,3,'X')) for i in range(7)]; [ell(mat(('e0574a','e8c050','57a060')[i%3],.15),(x-.8+i*.32,4.4,1.12),.13) for i in range(6)]; ell(mat('ffc062',14),(x,4.1,2.1),.13); pt(x,3.7,2.0,150)
    for y,z in((3.2,6.0),(6.4,6.6)): # 灯りの飾り
        P=[(-7+14*i/28,y,z-1.1*(1-(2*((i%14)/14)-1)**2)) for i in range(29)]; tube(mat('1a1a20'),P,.02,4); [ell(mat(('ffd070','ff9a5a','9fe0d0')[i%3],11),(p[0],p[1],p[2]-.13),.09) for i,p in enumerate(P)]
    lamp(-4.8,.0,2.5,230); lamp(5.1,-.6,2.5,230)
    trees((['4a6a5a','3a5a50','2c4a44','223a38','1a2c2c'],),[(rng.uniform(-14,14),rng.uniform(18,23),0,1) for _ in range(12)],name='nt')
    sky(('2a3c6a','20305e','16224a','0e1638','0a1030'),('3c4a7a','2c3a68','202c56'),240,cy=.35); near(['3a5a48','2a463c','1e3430','162626','0e1a1c'],[(-3.35,-7,4.5,.5)])
    world((.06,.09,.26),.6); sun((.4,.6,-.7),1.5,(.45,.6,1),.02); area((-.3,8.8,6),420,6,(0,-.9,-.4),(1,.7,.36)); mist((0,16,8),(60,16,24),.007,(.7,.78,1)); ME=(1.9,1.0,0); done(at=(0,3.2,2.9),exp=.35)
if K=='castle': # 夕闇の城門。かがり火と旗
    st=T(bricks(['8a8478','9a9486','78726a','858074'],'403c38',64,64,16,8,10),'s'); pv=T(bricks(['7c766c','8c867a','6c665e'],'3c3a34',64,64,16,16,18),'p',1.3,.6); rf=T(bricks(['38508a','44609a','2e4478'],'1e2848',64,64,8,8),'rf'); wd=T(planks(['5a3a26','6a4630','4a2e1e'],pw=16),'wd'); gr=T(noisy(['4f6a3a','5d7a44','435c32'],64,64),'g'); gd=gold(); ir=mat('2a2a2e',0,.45,.6)
    blocks(lambda x,y:(0,1) if abs(x)<4 or y>3 else (.12,0),[gr,pv],(-13,14),(-9,9))
    for i in range(3): box(pv,(0,6.6+i*.8,.12+i*.25-.4),(5.6-i*.4,1.6,1))
    for s in(-1,1): box(st,(s*6.6,10.5,2.7),(7.2,1.8,5.4)); [box(st,(s*(3.4+i*1.1),9.9,5.8),(.62,.6,.8)) for i in range(7)]; box(st,(s*6.6,9.5,5.2),(7.2,.25,.3)); tube(st,[(s*3.0,9.6,0),(s*3.0,9.6,8.6)],[1.35,1.25],18); tube(st,[(s*3,9.6,8.4),(s*3,9.6,8.9),(s*3,9.6,9.3)],[1.25,1.6,1.6],18); cone(rf,(s*3,9.6,9.3),1.75,3.5,18); ell(gd,(s*3,9.6,12.9),.14); [box(mat('ffc060',9),(s*3,8.32-.02*z,z),(.24,.12,.8)) for z in(4.4,7.2)]
    box(st,(0,9.9,6.3),(4,1.7,3.2)); [box(st,(x,9.2,8.2),(.55,.5,.7)) for x in(-1.35,-.45,.45,1.35)]; [box(st,(1.75*cos(a),9.1,3.3+1.75*sin(a)),(.55,.7,.6),Matrix.Rotation(-a,3,'Y')) for a in[i*pi/10 for i in range(11)]]; [box(st,(s*1.75,9.1,1.9),(.55,.7,2.8)) for s in(-1,1)]
    box(wd,(0,9.5,2.1),(3.1,.25,3.4)); ell(wd,(0,9.5,3.6),(1.55,.12,1.45)); [box(ir,(0,9.33,z),(3,.08,.16)) for z in(1.3,2.7,4.0)]; box(ir,(0,9.3,2.7),(.06,.08,4.4)); [ring(gd,(s*.35,9.2,2.35),.17,.04) for s in(-1,1)]; tri(gd,(0,8.95,6.6),1.0,.07)
    for x in(-1.5,0,1.5): tube(st,[(x*1.6,17,0),(x*1.6,17,13+(x==0)*4)],[1.5,1.3],14); cone(rf,(x*1.6,17,13+(x==0)*4),1.8,4,14); box(mat('ffc870',6),(x*1.6,15.6,11.5+(x==0)*3),(.4,.1,.9))
    for s in(-1,1): # 旗とかがり火
        box(mat('1f6a5a'),(s*5.3,9.45,3.4),(1.2,.06,2.6)); box(gd,(s*5.3,9.4,4.7),(1.4,.1,.12)); tri(gd,(s*5.3,9.38,3.6),.6,.045)
        for x,y in((s*2.9,5.9),(s*3.9,.8)): [tube(ir,[(x+.35*cos(a),y+.3*sin(a),0),(x+.1*cos(a),y+.1*sin(a),1.3),(x+.35*cos(a),y+.3*sin(a),1.8)],.045,5) for a in(0,2.1,4.2)]; tube(ir,[(x,y,1.45),(x,y,1.8)],[.22,.42],10); fire(x,y,1.75,1.25,13); pt(x,y-.3,2.4,330,(1,.48,.18)); PTS[f'f{s}{int(y)}']=(x,y,2.1)
    cards(['6a8a48','86a055','4c6c3a'],210,lambda:(lambda x,y:(x,y,.1) if abs(x)>3.8 and y<3 else None)(rng.uniform(-8.5,8.5),rng.uniform(-7,3)),fl=(None,None,['c090d8','e0c0f0']))
    sky(('e89a7a','b06a8a','6a5296','3e3c7e','242a60'),('f0b0a0','a8689a','5a4a88'),90,cy=.45); near(['4a5a3a','3a4a34','2c3a2c','1e2a24','141c1c'],[(-3.35,-7,4.5,.5),(3.5,-7,4.9,.42)])
    world((.22,.25,.52),.7); sun((.75,.35,-.42),2.4,(1,.55,.45),.02); mist((0,18,9),(60,14,26),.014,(.7,.74,1)); ME=(1.5,1.6,0); done(at=(0,3.2,3.0),exp=.2)
if K=='light': # 月夜の岬。石の灯台と霧の海
    st=T(bricks(['c0bcae','ccc8ba','b0ac9e'],'6a6860',64,64,16,8,6),'s'); rk=T(bricks(['5c6068','6a6e76','50545c'],'30343c',64,64,16,8,20),'r'); pv=T(bricks(['767a80','868a8e','686c74'],'3a4a3c',64,64,16,16,30),'p',1.3,.5); gr=T(noisy(['3c6048','486e50','32543e'],64,64),'g'); wd=T(planks(['5a4232','6a4e3a','4c3628'],pw=16),'wd'); rf=T(bricks(['8a3a34','9a443c','7a302c'],'3e1c1c',64,64,8,8),'rf'); ir=mat('2a2c34',0,.5,.5)
    box(T(noisy(['1e3a58','28486a','18304c','3a5c7c'],64,64,cl=4),'sea',.8,.14),(0,34,-3.2),(100,90,1))
    L=lambda x,y:3.6+.9*sin(x*.9)+(2.6 if x<-1 else 0)
    blocks(lambda x,y:((0,1) if abs(x-.2*y)<1.5 and y<3 else (round(max(0,-x-2.4)*.3*2)/4,0)) if y<L(x,y) else None,[gr,pv],(-12,11),(-9,10))
    for x in range(-11,11): [rock(rk,(x,L(x,0)+.3+k*.5,-1.3-k*.9),(1.5,1.3,2.1),x*3+k,(0,0,x),.16,3) for k in(0,1)]
    c=(-3.2,5.0); tube(st,[(*c,.2),(*c,.8),(*c,6.6)],[1.55,1.3,.95],20); ring(mat('8a3a34'),(*c,3.2),1.16,.12,'z'); ring(mat('8a3a34'),(*c,5.3),1.04,.1,'z'); disc(ir,(*c,6.6),1.4,.16,20); [tube(ir,[(c[0]+1.3*cos(a),c[1]+1.3*sin(a),6.7),(c[0]+1.3*cos(a),c[1]+1.3*sin(a),7.3)],.03,4) for a in[i*pi/8 for i in range(16)]]; ring(ir,(*c,7.3),1.3,.04,'z'); disc(st,(*c,6.7),.7,.25,16); ell(mat('fff0c0',26),(*c,7.5),(.42,.42,.5)); [tube(ir,[(c[0]+.68*cos(a),c[1]+.68*sin(a),6.9),(c[0]+.68*cos(a),c[1]+.68*sin(a),8.2)],.035,4) for a in[i*pi/4 for i in range(8)]]; cone(rf,(*c,8.2),.95,1.1,16); ell(gold(),(*c,9.35),.12); PTS['lamp']=(*c,7.5)
    box(wd,(c[0]+.1,c[1]-1.33,1.0),(.75,.15,1.5)); [box(mat('ffc870',8),(c[0]+.1,c[1]-1.2+.06*(z>4),z),(.28,.1,.5)) for z in(2.5,4.3)]
    box(st,(-5.6,3.9,1.5),(2.2,2,2)); roof((-5.6,3.9,2.5),2.8,2.7,1.5,rf); box(mat('ffb860',7),(-5.6,2.87,1.6),(.55,.08,.6)); pt(-5.6,2.4,1.6,60); pt(*c,7.5,900,(1,.85,.55),.4)
    for i in range(6): a=-3.2+i*1.55; tube(wd,[(a+1.5,3.3+.9*sin((a+1.5)*.9)-.4,0),(a+1.5,3.3+.9*sin((a+1.5)*.9)-.4,.95)],.09,6)
    for i in range(5): a=-1.7+i*1.55; f=lambda q:(q,2.9+.9*sin(q*.9),.75); tube(wd,[f(a),f(a+1.55)],.05,5)
    for x,y,s in((3,16,1),(7,20,1.5),(-1,26,1.3),(11,30,2)): [rock(rk,(x+d*1.1*s,y,-2.4),(1.1*s,1,2.6*s*(1-.3*abs(d))),int(x*3+d),(0,.1*d,d),.2,3) for d in(-1,0,1)]
    for i in range(40): x,y=rng.uniform(-26,26),rng.uniform(14,70); box(mat('b8cdea',.35),(x,y,-2.66),(rng.uniform(.6,2.4),.14,.03))
    sky(('5a7ea8','34588a','203e70','142a56','0c1a40'),('5c7aa4','3c5a86','2a4470'),260,cy=.36,moon=(.56,.6,9,'f4f6ff'),em=.62,seed=5); near(['34583e','284634','1c342c','142624','0c1a1c'],[(3.4,-7,4.6,.5)]); PTS['moon']=(3.6,70,15); PTS['sea']=(3.2,24,-2.7); lamp(4.3,.6,2.3,200); crate(wd,4.6,2.0,.8); barrel(wd,3.7,2.7); ring(mat('d8d0c0'),(4.55,1.5,.85),.3,.08)
    cards(['4c7a58','5e8c64','3c6448','78a078'],330,lambda:(lambda x,y:None if y>L(x,y)-.3 or abs(x-.2*y)<1.6 else (x,y,round(max(0,-round(x)-2.4)*.3*2)/4))(rng.uniform(-8.5,8.5),rng.uniform(-7,8)),fl=(None,None,['d8e4f4','a8b8e0']))
    world((.06,.11,.3),.65); sun((-.1,-.8,-.42),1.5,(.6,.76,1),.02); area((1.5,-4,7),240,5,(0,.5,-1),(.55,.7,1)); mist((0,40,3),(100,60,10),.008,(.7,.82,1)); ME=(1.7,.7,0); done(at=(0,3.2,3.0),exp=.3)
if K=='shop': # 梟の店。帳場と品物の棚
    wd=T(planks(['6a4630','7a5238','5a3a28'],pw=16),'wd'); wl=T(planks(['5a3c2a','684632','4c3224'],pw=16),'wl'); fl=T(planks(['7a5638','8a6442','6a4a30'],pw=16),'fl',1.2,.5); gd=gold(); ir=mat('2a2826',0,.5,.5); rd_=mat('7a2428')
    box(fl,(0,2,-.5),(24,24,1)); box(wl,(0,9,7),(24,1,20)); [box(wl,(s*6.2,3,7),(1,16,20)) for s in(-1,1)]; [box(wd,(x,8.4,6),(.5,.5,14)) for x in(-5.2,-2.4,2.4,5.2)]; [box(wd,(0,y,8.6),(12,.5,.5)) for y in(8.3,5,1.7)]
    for s in(-1,1):
        for z in(1.3,2.6,3.9,5.2,6.5):
            box(wd,(s*3.8,8.1,z),(2.4,.8,.12)); x=-1.0
            while x<1.05:
                k=rng.integers(4); X=s*3.8+x
                if k==0: r=rng.uniform(.12,.18); ell(mat(('57c07a','e0574a','5aa0e0','e8c050','b070d8')[rng.integers(5)],1.1,.3),(X,7.95,z+.07+r),r); tube(mat('cfe0e0',.2),[(X,7.95,z+2*r),(X,7.95,z+2*r+.17)],.05,6); x+=.4
                elif k==3: ell(mat(('c8923a','a8a49a','7a9a8a')[rng.integers(3)],.05,.35,.5),(X,7.9,z+.26),(.17,.17,.2)); x+=.45
                else:
                    for _ in range(rng.integers(2,5)): t=rng.uniform(.1,.17); h=rng.uniform(.55,.9); box(mat(('8a2a30','2a4a6a','3a6a4a','a87a34','5a3a6a')[rng.integers(5)]),(s*3.8+x,7.95,z+.06+h/2),(t*.9,.45,h)); x+=t
                    x+=.08
    ell(mat('7a9ad0',1.6),(0,8.5,6.3),(1.35,.06,1.35)); ring(wd,(0,8.4,6.3),1.4,.16); box(wd,(0,8.38,6.3),(.1,.1,2.7)); box(wd,(0,8.38,6.3),(2.7,.1,.1))
    box(wd,(0,4.3,.75),(6.6,1.3,1.5)); box(rd_,(0,4.3,1.54),(6.8,1.5,.1)); box(gd,(0,3.56,1.45),(6.8,.06,.1)); [box(mat('4a2e1e'),(x,3.62,.7),(1.3,.06,.9)) for x in(-2.4,-.8,.8,2.4)]; tri(gd,(0,3.55,.75),.38,.03)
    [box(mat(k),(-2.6,4.3,1.66+i*.15),(.8,.55,.14),Matrix.Rotation(i*.25,3,'Z')) for i,k in enumerate(('2a4a6a','8a2a30','c8b48a'))]; [tube(gd,[(1.9+i*.28,4.1+.1*(i%2),1.6),(1.9+i*.28,4.1+.1*(i%2),1.6+.07*(i+1))],.14,12) for i in range(4)]; tube(gd,[(2.9,4.5,1.6),(2.9,4.5,2.1)],.06); ell(mat('ffd070',10),(2.9,4.5,2.25),.14); pt(2.9,4.1,2.5,100)
    for x in(-3.1,0,3.1): tube(ir,[(x,4.4,8.5),(x,4.4,7.0)],.03,5); tube(ir,[(x,4.4,6.8),(x,4.4,7.05)],[.3,.08],10); ell(mat('ffc870',14),(x,4.4,6.68),.17); pt(x,4.0,6.4,280)
    box(rd_,(0,.2,.02),(3.6,5.6,.03)); box(gd,(0,.2,.01),(3.9,5.9,.02)); barrel(wd,-4.9,2.6); crate(wd,4.7,2.4,1.0); crate(wd,4.9,1.0,.75); barrel(wd,5.0,4.0); tube(wd,[(-4.7,-.6,0),(-4.7,-.6,.9)],.14); tube(wd,[(-4.7,-.6,.9),(-4.7,-.6,1.02)],.85,18); ell(mat('ffc062',12),(-4.7,-.6,1.4),.1); pt(-4.7,-.9,1.7,90)
    area((0,-7,8),420,6,(0,.8,-.6),(1,.8,.6)); area((0,8,6.3),260,2,(0,-.8,-.6),(.6,.75,1)); world((.2,.17,.2),.8); ME=(0,5.3,1.2); PTS['cut']=(0,3.55,1.6); done(exp=.1)
if K=='arcade': # 遊技場。石の地下広間に台が並ぶ。暗く重く、灯りは火と台の画面だけ
    st=T(bricks(['565662','62606c','4a4a58','5a5866'],'20202a',64,64,16,8,0),'s'); fl=T(bricks(['46444c','525058','3a3a44','4c4a52'],'1a1a20',64,64,16,16),'fl',1.1,.55); wd=T(planks(['4a2c20','563426','3c231a'],pw=16),'wd'); gd=mat('c8963a',.06,.35,.75); ir=mat('221e1e',0,.45,.6); rd_=mat('6a1418'); bk=mat('140e0e',0,.6)
    box(fl,(0,2,-.5),(24,24,1)); box(st,(0,9.5,7),(24,1,20)); [box(st,(s*6.6,3,7),(1,16,20)) for s in(-1,1)]
    for s in(-1,1): # 太い柱とアーチ
        for x,y in((s*2.45,8.4),(s*5.7,8.4)): box(st,(x,y,2.9),(.8,.9,5.8)); box(st,(x,y,5.9),(1.15,1.2,.3)); box(st,(x,y,.2),(1.15,1.2,.4)); box(gd,(x,y-.62,5.72),(1.15,.06,.07))
    for a,b in((-5.7,-2.45),(-2.45,2.45),(2.45,5.7)): m=(a+b)/2; r=(b-a)/2; h=min(r,1.9); [box(st,(m+r*cos(t),8.4,6.1+h*sin(t)),(.62,.9,.8),Matrix.Rotation(-t,3,'Y')) for t in[i*pi/12 for i in range(13)]]
    # 奥の壁の梟の紋。広げた翼と金の眼
    c=(0,8.95,6.3); tri(gd,(0,8.9,5.5),.01,.01)
    for s in(-1,1):
        for i in range(7): a=.15+i*.17; L=2.0-.13*i; tube(gd,[(s*.35,8.85,6.1+.05*i),(s*(.35+L*.55*cos(a)),8.75,6.2+L*.6*sin(a)),(s*(.35+L*cos(a)),8.85,6.0+L*sin(a)*.95)],[.07,.1,.015],6,.5)
        ring(gd,(s*.24,8.7,6.55),.17,.045); ell(mat('ff8a2a',9),(s*.24,8.72,6.55),.1)
    tube(gd,[(0,8.68,6.42),(0,8.66,6.2)],[.08,.01],6); ell(mat('8a5a22',.05,.4,.7),(0,8.85,6.35),(.5,.15,.62))
    im=np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'machpix.png')))/255.
    fm=tmat(im,'mach',proj='UV',em=.72,rough=.5)
    def cab(x,y,h,yaw): # 台。正面は本物の台をドットにした絵
        M=Matrix.Rotation(yaw,3,'Z'); P=lambda a,b,c_:Vector((x,y,0))+M@Vector((a,b,c_)); w=h*.7354; z0=.42
        box(wd,P(0,.05,.21),(w+.5,1.5,.42),M); box(gd,P(0,-.72,.42),(w+.5,.05,.06),M); box(bk,P(0,.45,z0+h/2),(w+.06,1.0,h),M); card(fm,P(0,-.07,z0),w,h,yaw)
        [box(gd,P(s*(w/2+.07),-.05,z0+h/2),(.12,.2,h),M) for s in(-1,1)]; box(wd,P(0,.3,z0+h+.1),(w+.45,1.3,.2),M); box(gd,P(0,-.38,z0+h+.1),(w+.45,.05,.08),M)
        q=P(0,-1.3,z0+h*.62); area(q,34,1.0,tuple(M@Vector((0,-1,-.5))),(1,.34,.14))
    cab(0,6.9,4.0,0); cab(-4.15,6.1,3.2,.42); cab(4.15,6.1,3.2,-.42)
    for s in(-1,1): # 三つ渦の旗と、天井の鎖の灯り
        box(mat('17453f'),(s*4.1,8.25,5.2),(1.25,.06,2.3)); box(gd,(s*4.1,8.2,6.35),(1.45,.1,.1)); box(gd,(s*4.1,8.2,4.07),(1.25,.07,.08)); tri(gd,(s*4.1,8.18,5.3),.62,.045)
        tube(ir,[(s*1.9,4.2,10),(s*1.9,4.2,7.5)],.03,5); ring(ir,(s*1.9,4.2,7.3),.5,.05,'z',24); [ell(mat('ffb45a',11),(s*1.9+.5*cos(a),4.2+.5*sin(a),7.45),(.06,.06,.12)) for a in[k*pi/3 for k in range(6)]]; pt(s*1.9,4.0,7.1,120,(1,.55,.22))
    for x,y in((-2.9,3.5),(4.05,3.7)): tube(wd,[(x,y,0),(x,y,.75)],[.28,.12],10); tube(rd_,[(x,y,.75),(x,y,.92)],[.42,.38],16); ring(gd,(x,y,.76),.42,.03,'z')
    box(rd_,(0,1.2,.02),(3.0,9.6,.03)); box(gd,(0,1.2,.01),(3.3,9.9,.02)); box(mat('2a0c10'),(0,1.2,.028),(2.3,9,.03)); box(rd_,(0,1.2,.036),(2.0,8.7,.03)); tri(gd,(0,0,0),.01,.01)
    for s in(-1,1): # 鉄の火の皿
        x,y=s*4.9,1.2; [tube(ir,[(x+.38*cos(a),y+.32*sin(a),0),(x+.1*cos(a),y+.1*sin(a),1.5),(x+.38*cos(a),y+.32*sin(a),2.0)],.05,5) for a in(0,2.1,4.2)]; tube(ir,[(x,y,1.6),(x,y,2.0)],[.2,.46],12); fire(x,y,1.95,1.0,11); pt(x,y-.3,2.6,250,(1,.42,.14)); PTS['f0' if s<0 else 'f1']=(x,y,2.2)
        box(ir,(s*2.45,7.8,3.6),(.12,.3,.1)); tube(ir,[(s*2.45,7.65,3.6),(s*2.45,7.65,3.8)],[.1,.2],8); fire(s*2.45,7.65,3.78,.55,11); pt(s*2.45,7.3,4.2,95,(1,.45,.16))
    barrel(wd,-5.5,3.7); crate(wd,5.5,-.9,.9); [tube(gd,[(5.3+.25*(i%3),-.9+.12*(i%2),.9+.05*(i//3)),(5.3+.25*(i%3),-.9+.12*(i%2),.95+.05*(i//3))],.13,12) for i in range(8)]
    PTS['face']=(0,6.8,3.7); area((0,-7,8),260,6,(0,.8,-.6),(.62,.7,1)); area((-4.5,2,11),380,1.6,(.45,.1,-1),(.42,.58,1)); area((0,7,10),110,5,(0,.1,-1),(.4,.5,1)); world((.07,.08,.15),.6); mist((0,6,5),(24,16,14),.008,(.75,.75,1)); ME=(1.75,1.2,.04); done(at=(0,3.2,2.3),exp=.3)
