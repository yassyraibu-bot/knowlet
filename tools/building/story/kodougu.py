"""物語の海、水門、石、時計、手紙、札などを、箱庭と同じ立体で描く。python kodougu.py 場面 大きさ 回数
模様も形も計算で作り、外の素材は使わない。場面の名前は、下の if K… を参照。透ける絵は RGBA で出す"""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_)
exec(open(D_+'/hd.py').read().split("STONE=")[0].replace('__file__','__file__')); exec(open(D_+'/daimon.py').read())
gold=lambda c='d0a040',r=.32:mat(c,0,r,.85); reset(); PT={}
def shot(loc,at,lens,foc,f,W=900,H=1050,transp=False,exp=0,name=None):
    w=cam(loc,at,lens,foc,f,'x',int(W*Q),int(H*Q),N,transp); s=bpy.context.scene; s.view_settings.exposure=exp; s.render.filepath=f'{O}{name or K}raw.png'
    R={k:[round(w(p)[0],4),round(1-w(p)[1],4)] for k,p in PT.items()}; json.dump(R,open(f'{O}{name or K}.json','w')); print('PT',K,R); go()
def boat(wd,M,rim='5a3a22'):
    n=16; rows=[]
    for i in range(n+1):
        u=-1+2*i/n; w=.95*(1-abs(u)**2.4)**.7+.02; z=.42*u*u; rows.append([(2.3*u,w,.75+z),(2.3*u,w*.82,.3+z*.8),(2.3*u,w*.3,z*.6),(2.3*u,-w*.3,z*.6),(2.3*u,-w*.82,.3+z*.8),(2.3*u,-w,.75+z)])
    V=[M@Vector(p) for r in rows for p in r]; o=add(V,[(i*6+j,i*6+j+1,i*6+j+7,i*6+j+6) for i in range(n) for j in range(5)],wd,False); k=o.modifiers.new('s','SOLIDIFY'); k.thickness=.08
    for s_ in(0,5): tube(mat(rim),[tuple(M@Vector(r[s_])) for r in rows],.07,6)
    for q in(1,4): tube(mat(rim),[tuple(M@(Vector(r[q])*1.02)) for r in rows],.035,5)
    for u in(-.45,.3): box(wd,tuple(M@Vector((2.3*u,0,.6))),(.35,1.5,.08),M.to_3x3())
STN=lambda moss=10:T(bricks(['9a968c','aaa59a','8a867e'],'55564c',64,64,16,8,moss),'s',1.3)
DKS=lambda:T(bricks(['8a857a','7c776d','6e6a61'],'45463e',64,64,16,8,26),'dk',1.3)
WD=lambda:T(planks(['7a5638','8a6442','6a4a30'],pw=16),'wd')
def sea_(z,pal=('31809d','3789a5','2b7693','4a9fb5'),foam=60,y0=-60,y1=90,skip=None):
    """外の海。ゆるい波のある面"""
    m=T(noisy(list(pal),40,40,cl=3),'sea',.8*64/40*.62,.2); nx,ny=150,150; V=[]
    for j in range(ny):
        for i in range(nx): x=(i/(nx-1)-.5)*120; y=y0+(y1-y0)*j/(ny-1); V.append((x,y,-3 if skip and skip(x,y) else z+.10*noise.noise(Vector((x*.3,y*.45,1)))+.05*noise.noise(Vector((x*.9,y*1.2,4)))))
    add(V,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],m)
    for i in range(foam):
        x,y=rng.uniform(-22,22),rng.uniform(-20,40)
        if skip and skip(x,y): continue
        box(mat('e8f6f4',.3),(x,y,z+.09),(rng.uniform(.5,1.8),.14,.04))
# ---- 堤の中の土地を、少し上から見た絵。o=外の海の高さ i=中の水の高さ g=水門(0 開 1 閉) h=家の数
if K[:2]=='um':
    o_,i_,g_,h_,near_=dict(um0=(-.9,None,0,0,0),um1=(2.2,2.1,0,0,0),um2=(4.5,4.4,0,0,0),um3=(-.9,None,1,0,0),um4=(2.2,None,1,0,0),um5=(4.5,None,1,0,0),um6=(5.0,None,1,2,1),um7=(5.6,1.5,1,6,0),um8=(5.0,None,1,3,1),um9=(5.0,None,1,4,1),um10=(5.0,None,1,5,1),um11=(5.0,None,1,6,1))[K]
    st,dk,wd=STN(),DKS(),WD(); sd=T(noisy(['cdb88e','d8c69e','bca67c','c4ae86'],64,64,cl=2),'sd',1.4); gr=T(noisy(['8a9a50','9cab5c','748848','aab868'],64,64,cl=2),'gr',1.4); ir=mat('2a2c34',0,.5,.5)
    cx,cy=0,3.5; RX,RY=14.5,13.0; ga=pi*.5-.42 # 大昔の水門は右の奥（泉の絵と同じ）。街ひとつ入る、大きな輪の壁
    V=[];n=130 # 海の底と土地
    for j in range(n):
        for i in range(n):
            x=(i/(n-1)-.5)*70; y=j/(n-1)*72-28; d=math.hypot((x-cx)/RX,(y-cy)/RY); z=.12*noise.noise(Vector((x*.35,y*.35,2))); z-=0 if d<1 else min(2.0,(d-1)*1.1)
            V.append((x,y,z))
    add(V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],sd)
    DM=Dai(1.5,light=5,moss=14); F_=lambda a:(Vector((cx+RX*cos(a),cy+RY*sin(a),0)),Vector((cos(a)/RX,sin(a)/RY,0)).normalized())
    GS=.66; gw=.43; DM.wall(F_,ga+gw,ga+2*pi-gw,220,6.0,.85,.5,8,2)
    def at_(a,k): p,e=F_(a); return Matrix.Translation(p)@Matrix(((-e.y,e.x,0,0),(e.x,e.y,0,0),(0,0,1,0),(0,0,0,1)))@Matrix.Scale(k,4)
    DM.gate(at_(ga,GS),0 if g_ else 1)
    for k in range(7):
        a=ga+gw+.35+(2*pi-2*gw-.7)*k/6; M=at_(a,.34); DM.bx(M,DM.st,(0,0,-2),(5.4,6.6,20.5),(.8,.8)); DM.bx(M,DM.tp,(0,0,18.5),(5,6,.9)); DM.bx(M,DM.br,(0,0,19.4),(3.4,3.8,2.2),(.25,.25)); DM.rg(M,DM.go,(0,0,22.8),1.1,.24,24)
    for i in range(34): a=rng.uniform(0,2*pi); p,e=F_(a); rock(DM.dk,p+e*rng.uniform(1.3,2.3)*(1 if i%3 else -1)+Vector((0,0,-.1)),(rng.uniform(.4,1.1),rng.uniform(.4,.9),rng.uniform(.3,.7)),i,(0,0,a),.16,3)
    G,e_=F_(ga); u=e_; c=G-u*1.3+Vector((0,0,15*GS))
    sx,sy=-.4,2.6; PT['spring']=(sx,sy,.1); PT['gate']=tuple(c); PT['by']=tuple(G-u*4.2); PT['gt']=tuple(G+Vector((0,0,3.6))); PT['me']=(sx+1.9,sy-1.4,0) # 泉
    ell(T(noisy(['4fb4cc','6cc8d8','3c9cba','96e0e6'],64,64,cl=3),'w0',1.6,.06),(sx,sy,.1),(1.35,1.1,.05),None,32); ell(mat('e4fbff',1.1,.1),(sx,sy,.16),(.4,.3,.05))
    for i in range(13): a=i*2*pi/13; rock(st,(sx+1.55*cos(a),sy+1.3*sin(a),.15),(.62,.5,.4+.16*((i*7)%3)),i+3,(0,0,a),.14,3)
    if h_: # 1日目に見つけた噴水。家のある絵は3日目からなので、いつも建っている
        ws=mat('c8f0fa',.9,.1); wf=mat('8fd8ec',.35,.08)
        for z,a,h in((.3,.34,.9),(1.1,.22,.8)): box(st,(sx,sy,z+h/2),(a*2,a*2,h))
        for z,a in((1.05,.95),(1.8,.55)): ell(st,(sx,sy,z),(a,a*.9,.2),None,28); ell(wf,(sx,sy,z+.13),(a*.86,a*.78,.09),None,28)
        for z,a,q in((.25,.95,14),(1.15,.55,10)):
            for i in range(q): b=i*2*pi/q; x,y=sx+a*cos(b),sy+a*.9*sin(b); tube(ws,[(x,y,z+.85),(x+.1*cos(b),y+.1*sin(b),z+.5),(x+.14*cos(b),y+.14*sin(b),z-.1)],.035,5)
        tube(ws,[(sx,sy,1.9),(sx,sy,2.75)],.07,6); ell(ws,(sx,sy,2.8),(.13,.13,.17),None,12)
    gc=[tmat(tuft(p,fl=f),'gt%d'%i,alpha=True,proj='UV') for i,(p,f) in enumerate(((['8a9a50','a4b060','6f8444','c0c47a'],None),(['7a9a48','94b058','c0c47a'],['f4f0e0','ffd86a'])))]
    for i in range(620):
        a,r=rng.uniform(0,2*pi),rng.uniform(.25,.84)**.7; x,y=cx+RX*r*cos(a),cy+RY*r*sin(a)
        if math.hypot(x-sx,(y-sy)*1.1)<2.0 or abs(x-sx-1.9)<.9 and y<sy and y>sy-2.6: continue
        card(gc[i%2],(x,y,.02),.48,.42,rng.uniform(-.5,.5))
    for i in range(26): a,r=rng.uniform(0,2*pi),rng.uniform(.3,.85); rock(mat(('f4e8da','e8c8b8','d8d4cc')[i%3]),(cx+RX*r*cos(a),cy+RY*r*sin(a),.1),(.16,.13,.09),i,(0,0,i),.1,2)
    wl=T(noisy(['e6dcc4','f0e8d4','d8ccb0'],64,64),'pl'); rf=T(bricks(['b85a44','c86a50','a44c3a'],'6a3026',64,64,8,8),'rf',1.6); rb=T(bricks(['4a7a9a','5a8cac','3c6a88'],'24465c',64,64,8,8),'rb',1.6)
    for k,(x,y) in enumerate(((-4.4,4.6),(-1.5,7.2),(2.3,6.6),(-6.8,1.6),(5.0,3.2),(6.6,.4))[:h_]):
        w,d,h=1.9,1.5,1.35; box(wl,(x,y,h/2),(w,d,h)); roof((x,y,h),w+.5,d+.6,1.1,(rf,rb)[k%2]); box(wd,(x-.35,y-d/2-.02,.42),(.44,.08,.84)); box(mat('ffc870',5),(x+.45,y-d/2-.02,.75),(.42,.06,.42)); box(wd,(x+.45,y-d/2-.04,.75),(.07,.06,.46)); box(st,(x+.6,y+.1,h+1.0),(.3,.3,.8))
    if h_: lamp(sx+1.3,sy+.9,1.5,140); PT['lamp']=(sx+1.3,sy+.9,1.8)
    sea_(o_,foam=150 if o_>0 else 40,skip=lambda x,y:math.hypot((x-cx)/(RX+.9),(y-cy)/(RY+.9))<1)
    if o_<0: [(lambda o:setattr(o,'scale',(1,1,1)))(ell(mat('6fb6c4',.05,.05),(x,y,z),(a,b,.03),None,28)) for x,y,z,a,b in((-3.4,-2.2,.05,1.1,.5),(3.2,-1.4,.05,.9,.4),(-4.8,7.6,.06,1.9,.8))]
    if i_ is not None:
        m=T(noisy(['2f8fac','4aa6be','2a7f9c','6cc2cc'],64,64,cl=4),'in',.55,.12); b=next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'); b.inputs['Alpha'].default_value=.84; V=[(cx,cy,i_)]+[(cx+RX*.97*cos(2*pi*k/60),cy+RY*.97*sin(2*pi*k/60),i_) for k in range(60)]; add(V,[(0,k+1,(k+1)%60+1) for k in range(60)],m,False)
        for i in range(26): a,r=rng.uniform(0,2*pi),rng.uniform(0,.8); box(mat('e8f6f4',.3),(cx+RX*r*cos(a),cy+RY*r*sin(a),i_+.03),(rng.uniform(.4,1.2),.1,.03))
    PT['boat']=(-3.6,-1.6,(i_ or 0)+.05); PT['out']=(-3.9,-13.6,o_+.1); PT['front']=(1.6,cy-RY,6.1); PT['dike']=(1.6,cy-RY,6.1); PT['u0']=(0,-8,0); PT['u1']=(1,-8,0)
    sky(('e8f2ea','c2e4ec','86c4e4','569cd6','4084c8'),('fffaf0','e6eef4','b8cfe2'),y=88,cy=.5).scale=(1.5,1,1.3); world((.42,.55,.82),.65); sun((-.5,.42,-.72),7.2,(1,.88,.72),.02)
    if near_: shot((-2.6,-32,20),(-.6,-1.0,3.3),35,(0,-7,3),.16,exp=-.1)
    else: shot((0,-36,29.5),(0,2.6,1.6),36,(0,2.5,1),.2,exp=-.1)

# ---- 嵐の夜、大昔の門が上がって、海が引いていく。dr0 満ちている dr1 引いていく dr2 海の底
if K[:2]=='dr':
    lv,op=dict(dr0=(7.2,0),dr1=(3.4,.45),dr2=(None,1))[K]; DM=Dai(1.5,light=7,moss=18); R0=78; ga=rd(3); gw=.206; F_=lambda a:(Vector((R0*sin(a),R0*cos(a)-14,0)),Vector((sin(a),cos(a),0)))
    def at_(a,k): p,e=F_(a); return Matrix.Translation(p)@Matrix(((e.y,e.x,0,0),(-e.x,e.y,0,0),(0,0,1,0),(0,0,0,1)))@Matrix.Scale(k,4)
    DM.wall(F_,rd(-36),ga-gw,60,17.5,2.6,1.0,5,3); DM.wall(F_,ga+gw,rd(36),54,17.5,2.6,1.0,5,3); DM.gate(at_(ga,2.0),op)
    sd=T(noisy(['7c745e','8a8168','6c6552','948a70'],64,64,cl=2),'sd',1.0,.45); wet=mat('3c5a72',.02,.06)
    V=[((i/119-.5)*170,-14+j/89*100,.0+.55*noise.noise(Vector((i*.16,j*.14,3)))+.18*noise.noise(Vector((i*.5,j*.45,7)))) for j in range(90) for i in range(120)]; add(V,[(q*120+i,q*120+i+1,q*120+i+121,q*120+i+120) for q in range(89) for i in range(119)],sd)
    box(wet,(0,36,-.45),(170,100,.5)) # 残った水たまり
    for i in range(70): x,y=rng.uniform(-34,36),rng.uniform(-4,58); rock(mat(('4c5648','5a5c50','40504a')[i%3],0,.5),(x,y,.1),(rng.uniform(.5,2.6),rng.uniform(.5,2),rng.uniform(.4,1.8)),i+90,(0,0,i),.2,3)
    kk=[tmat(tuft(['3f5a3c','54704a','2f4832'],fl=None),'kk%d'%i,alpha=True,proj='UV') for i in range(2)]
    for i in range(90): x,y=rng.uniform(-22,24),rng.uniform(-3,40); card(kk[i%2],(x,y,0),1.5,1.2,rng.uniform(-.5,.5))
    if lv:
        m=T(noisy(['16365a','1e4570','122c4c','2f5f8c'],48,48,cl=3),'sea',.5,.14); nx,ny=170,150; V=[]
        for j in range(ny):
            for i in range(nx): x=(i/(nx-1)-.5)*170; y=-14+j/(ny-1)*84; V.append((x,y,lv+.75*noise.noise(Vector((x*.12,y*.2,lv)))+.25*noise.noise(Vector((x*.4,y*.55,4)))))
        add(V,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],m)
        for i in range(120): x,y=rng.uniform(-40,42),rng.uniform(0,60); box(mat('9fc0e0',.25),(x,y,lv+.5),(rng.uniform(.8,3.6),.25,.05))
    G=F_(ga)[0]
    if op and lv: # 門の外へ流れ出る水の、白いすじ
        for i in range(46): x=rng.uniform(-6.5,6.5); y=rng.uniform(-22,2); box(mat('cfe2f4',.35),(G.x+x*(1-.02*y),G.y+y,(lv+.5) if lv else .22),(.16,rng.uniform(1.5,5),.05),Matrix.Rotation(-x*.012*(-y)*.1,3,'Z'))
    PT['deck']=(G.x+10.8,G.y-7.4,8.6); ell(mat('ffd28a',30),PT['deck'],.42); pt(PT['deck'][0],PT['deck'][1]-.6,PT['deck'][2]+.3,900) # 門の足もとの、小さな灯り
    dx,dy,dz=PT['deck']; box(DM.tp,(dx-.9,dy+.6,dz-1.5),(5.2,3.4,.5)); box(DM.dk,(dx-.9,dy+1.1,dz-2.4),(3.8,2.4,1.4)); PT['rin']=(dx-1.6,dy,dz-1.25)
    PT['boat']=(-7.2,25,(lv or 0)+.3); PT['u0']=(-7.2,25,0); PT['u1']=(-6.2,25,0)
    sky(('3c4e78','2c3a62','1b2748','101834','0a1028'),('56668e','303e68','1c2849'),y=110,cy=.5); bpy.context.collection.objects[-1].scale=(1.7,1,2.3); world((.16,.24,.46),.85); sun((.4,.7,-.55),2.3,(.6,.74,1),.05); area((-10,-10,26),2600,12,(.25,.8,-.5),(.55,.68,1)); mist((0,45,8),(170,60,24),.0028,(.6,.72,1))
    shot((0,-15,11.5),(1.6,60,17.5),33,(0,40,8),.6,exp=.35)

# ---- 水門の近く。mg=壁と口 md=板 mw=輪 を、同じ正面のカメラで別々に描いて重ねる
if K in('mg','md','mw'):
    st=T(bricks(['9a968c','aaa59a','8a867e'],'55564c',64,64,16,8,12),'s',.9); dk=T(bricks(['8a857a','7c776d','6e6a61'],'45463e',64,64,16,8,16),'dk',.9); wd=T(planks(['7a5638','8a6442','6a4a30'],pw=16),'wd',1.0); ir=mat('33363f',0,.42,.75); B=.0; DM=Dai(.8,light=4,moss=16); st,dk,wd,ir=DM.st,DM.dk,DM.br,DM.bd; go_=DM.go
    PT.update(hub=(0,-.9,1.9),r=(1.55,-.9,1.9),a=(-1.55,0,-.55),b=(1.55,0,-3.35))
    if K=='mg':
        for s in(-1,1): box(st,(s*4.3,.6,0),(5.4,1.4,14)); box(dk,(s*1.95,-.15,0),(.75,.5,14)); box(ir,(s*1.52,-.3,-2),(.12,.3,5.4))
        box(st,(0,.6,3.5),(3.4,1.4,8.05)); box(st,(0,-.18,-.35),(3.3,.55,.42)); box(st,(0,.6,-5.6),(3.4,1.4,4.4)); box(st,(0,-.35,-3.6),(4.9,.9,.5))
        box(ir,(0,-.34,.55),(.16,.16,2.7)); box(st,(0,-.2,1.9),(1.2,.5,1.2)); [ell(ir,(x,-.48,1.9+z),.07) for x in(-.45,.45) for z in(-.45,.45)]
        for s in(-1,1):
            DM.ds(Matrix.Identity(4),DM.sh,(s*3.35,-.16,1.9),1.0,.1); DM.rg(Matrix.Identity(4),go_,(s*3.35,-.2,1.9),1.0,.07,40); DM.tk(Matrix.Identity(4),go_,(s*3.35,-.24,1.9),.86,.07); box(go_,(s*3.35,-.13,3.5),(2.7,.1,.14)); box(go_,(s*3.35,-.13,-.1),(2.7,.1,.14))
        sea_(-2.72,foam=26,y0=.05,y1=60); box(T(noisy(['2f7f9c','3a90aa','276f8c','5fb4c2'],64,64,cl=4),'sf',.8,.2),(0,.6,-3.3),(3.3,1,1.1))
        sky(('e8f2ea','c2e4ec','86c4e4','569cd6','4084c8'),('fffaf0','e6eef4','b8cfe2'),y=60,cy=.5)
        gc=[tmat(tuft(['6f9448','8db55c','557f38','a4c070']),'g%d'%i,alpha=True,proj='UV') for i in range(3)]
        for x,z in((-3.3,3.6),(-4.2,.9),(3.1,-.6),(4.1,2.6),(-2.7,-2.2),(3.4,-3.3),(2.6,5.2),(-3.9,5.6)): [card(gc[i%3],(x+.18*i,-.16,z+.05*(i%2)),.5,.42) for i in range(3)]
    if K=='md':
        for i in range(5): box(wd,(-1.24+i*.62,0,-1.95),(.58,.24,2.8)); box(mat('3a2616'),(-.93+i*.62,.02,-1.95),(.06,.2,2.8)) if i<4 else None
        for z in(-.95,-2.7): box(ir,(0,-.16,z),(3.1,.1,.24)); [ell(gold(),(-1.3+i*.52,-.24,z),.06) for i in range(6)]
        box(ir,(0,-.14,-.75),(.3,.16,.5)); box(ir,(0,-.05,-3.32),(3.1,.3,.12))
    if K=='mw':
        c=(0,-.9,1.9); ring(go_,c,1.5,.13,'y',72); ring(ir,(0,-1.0,1.9),1.5,.05,'y',72); ring(ir,c,.5,.07)
        for i in range(6):
            a=i*pi/3+pi/2; tube(ir,[c,(1.5*cos(a),-.9,1.9+1.5*sin(a))],.085,10); b=a+pi/6; p=lambda q:(q*cos(b),-.95,1.9+q*sin(b)); tube(ir,[p(1.5),p(1.72)],.1,10); tube(T(planks(['c08a3a','d09a48','a87430'],pw=8),'h') if i==0 else wd,[p(1.68),p(1.9),p(2.02)],[.12,.15,.1],12)
        ell(ir,c,(.3,.22,.3)); ell(gold(),(0,-1.1,1.9),(.17,.12,.17))
    world((.5,.62,.86),.6); sun((-.35,.72,-.62),4.2 if K!='mw' else 3.2,(1,.9,.76),.05); area((2,-9,4),260,5,(-.2,.9,-.35),(.85,.92,1)); shot((0,-26,.1),(0,0,.1),106,(0,-.5,0),2,transp=K!='mg',exp=-.1)
# ---- 泉の石。s0=線なし s1=線を31本彫った石（1本ずつ切り出して重ねる）
if K in('s0','s1'):
    st=T(noisy(['a8a69a','b6b4a8','9a988c','c0beb2'],64,64,cl=1),'st',1.6); dk=DKS(); gr=T(noisy(['8a9a50','9cab5c','748848','aab868'],64,64,cl=2),'gr',1.4); sd=T(noisy(['cdb88e','d8c69e','bca67c','c4ae86'],64,64,cl=2),'sd',1.4)
    V=[((i/99-.5)*40,j/79*34-10,.1*noise.noise(Vector((i*.16,j*.17,3)))) for j in range(80) for i in range(100)]; add(V,[(j*100+i,j*100+i+1,j*100+i+101,j*100+i+100) for j in range(79) for i in range(99)],sd)
    # ふちの丸い、平たい石
    W_,H_=2.35,2.75; nu,nv=90,90; V=[];g0=lambda a:abs(a)**.5*(1 if a>0 else -1)
    def slab(y0,s,d):
        V=[];n=120
        for r_ in np.linspace(0,1,24):
            for k in range(n):
                a=2*pi*k/n; x=W_*s*(abs(cos(a))**.35*(1 if cos(a)>0 else -1)); z=H_*s*(abs(sin(a))**.42*(1 if sin(a)>0 else -1)); q=1+.05*noise.noise(Vector((cos(a)*1.7,sin(a)*1.7,2))); x*=q*r_; z*=q*r_
                V.append((x,y0+d*(1-max(0,(r_-.9)/.1)**2)*-1+.03*noise.noise(Vector((x*1.3,z*1.3,5))),z+2.55))
        return V,n
    V,n=slab(0,1,.5); m_=len(V); V+=[(x,y+2*0+1.0 if y>-.2 else -y+.3,z) for x,y,z in V]; F=[(r_*n+k,r_*n+(k+1)%n,(r_+1)*n+(k+1)%n,(r_+1)*n+k) for r_ in range(23) for k in range(n)]; add(V,F+[tuple(m_+q for q in f[::-1]) for f in F]+[(23*n+k,23*n+(k+1)%n,m_+23*n+(k+1)%n,m_+23*n+k) for k in range(n)],st)
    PT['c0']=(-1.68,-.5,4.55); PT['c1']=(-1.2,-.5,4.55); PT['c2']=(-1.68,-.5,3.55)
    if K=='s1':
        r2=np.random.default_rng(5); ink=mat('3c3a34',0,1); lt=mat('f4f2e6',.25,1)
        for i in range(31):
            x=-1.68+i%8*.48; z=4.55-i//8*1.0; l=.66+r2.uniform(-.05,.06); d=r2.uniform(-.06,.06); P=[(x+d*(q/8-.5)*2+.004*r2.normal(),-.53,z+l*(.5-q/8)) for q in range(9)]; R0=[.01,.026,.033,.035,.035,.033,.03,.024,.008]; tube(ink,P,R0,8); tube(lt,[(a+.035,-.535,c) for a,b,c in P],[q*.5 for q in R0],6)
    for i,(x,y,s) in enumerate(((-3.1,1.2,1.5),(3.3,1.4,1.7),(-4.4,2.6,1.9),(4.7,3.0,1.9),(-2.6,-.6,.55),(2.7,-.5,.6),(3.5,-.9,.4),(-3.5,-.8,.45))): rock(dk,(x,y,s*.3),(s,s*.8,s*.8),i+9,(0,0,i),.14,3)
    ell(T(noisy(['4fb4cc','6cc8d8','3c9cba','96e0e6'],64,64,cl=3),'w0',1.6,.06),(0,6.5,.1),(3.6,2.4,.05),None,40)
    for i in range(18): a=i*2*pi/18; rock(dk,(3.9*cos(a),6.5+2.6*sin(a),.2),(1.0,.8,.7),i+30,(0,0,a),.14,3)
    for x in range(-12,13): box(dk,(x*1.5,17,1.4),(1.48,1.2,3.4+.0*x))
    gc=[tmat(tuft(p,20,20,18,fl),'g%d'%i,alpha=True,proj='UV') for i,(p,fl) in enumerate(((['6f9a48','8fb65c','557f38'],None),(['7aa44e','98bc62','5c863c'],('ffffff','ffe08a')),(['8a9a50','a4b060','6f8444'],None)))]
    for i in range(70): x=rng.uniform(-3.2,3.2); card(gc[i%3],(x,-.75-rng.uniform(0,.9),-.05),.7,.62 if abs(x)<1.9 else .95,rng.uniform(-.4,.4))
    for i in range(120): x=rng.choice([-1,1])*rng.uniform(2.5,8); card(gc[i%3],(x,rng.uniform(-2,10),-.03),.8,.75,rng.uniform(-.5,.5))
    sky(('e8f2ea','c2e4ec','86c4e4','569cd6','4084c8'),('fffaf0','e6eef4','b8cfe2'),y=70,cy=.5); world((.46,.58,.82),.6); sun((.62,.5,-.6),4.6,(1,.88,.7),.03); area((-3,-7,5),160,4,(.4,.8,-.4),(.9,.95,1)); shot((0,-15.5,3.6),(0,0,2.1),48,(0,-.5,2.6),.16,exp=-.1)

# ---- 手に持つ小物。時計 t0 ふた t1 文字盤 t2 紙 t3 鍵 / lid 裏ぶたの内側 / n0 n1 手紙 / tag 札 / ran 灯り
def rv(P,g,M,n=72): add([M@Vector((a*cos(t),a*sin(t),z)) for a,z in P for t in [j*2*pi/n for j in range(n)]],[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(P)-1) for j in range(n)],g)
def face_(a,w,h,c,M,em=0,name='fc',rough=.8): # 絵を貼った板（平らに置く）
    m=tmat(a,name,alpha=True,proj='UV',rough=rough,em=em); next(t for t in m.node_tree.nodes if t.type=='TEX_IMAGE').interpolation='Linear'; o=add([M@(Vector(c)+Vector(q)) for q in((-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0))],[(0,1,2,3)],m,False); u=o.data.uv_layers.new()
    for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))): u.data[i].uv=q
    return o
brass=lambda c=('d9a441','e6b652','c98f30'),n='br',r=.3:(lambda m:(next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED').inputs['Metallic'].__setattr__('default_value',.82),m)[1])(T(noisy(list(c),32,32,cl=1),n,7,r))
def light_(e=1): world((.5,.56,.72),.8); area((-4,5,9),900*e,3.5,(.4,-.5,-1),(1,.92,.78)); area((5,-4,7),420*e,5,(-.5,.4,-.8),(.8,.88,1)); area((0,-8,3),180*e,4,(0,1,-.3),(1,.8,.6))
def spiral(g,c,r,t,M,z=0):
    for k in range(3): a=pi/2+k*2*pi/3; tube(g,[M@Vector((c[0]+.5*r*cos(a)+.42*r*(1-q*.9)*cos(a+pi+q*9),c[1]+.5*r*sin(a)+.42*r*(1-q*.9)*sin(a+pi+q*9),z)) for q in[i/40 for i in range(41)]],t,8)
I3=Matrix.Identity(3)
if K in('t0','t1','t2','t3','lid'):
    M=Matrix.Rotation(-.16,3,'X')@Matrix.Rotation(.10,3,'Y') if K!='lid' else I3; g=brass(); d=brass(('a8742a','b98234','94621f'),'bd',.4); dk=mat('5b3512',0,.5,.5)
    if K!='lid':
        rv([(.01,-.42),(1.5,-.42),(1.95,-.3),(2.1,0),(2.06,.16),(1.96,.22)],g,M); rv([(2.12,-.05),(2.2,0),(2.12,.05)],d,M)
        tube(g,[M@Vector((0,2.0,0)),M@Vector((0,2.35,0)),M@Vector((0,2.5,0))],[.2,.17,.14],20); tube(d,[M@Vector((0,2.42,0)),M@Vector((0,2.68,0))],[.3,.3],20); [tube(dk,[M@Vector((.3*cos(a),2.43,.3*sin(a))),M@Vector((.3*cos(a),2.67,.3*sin(a)))],.018,5) for a in[q*pi/10 for q in range(20)]]
        tube(g,[M@Vector((.5*cos(a),3.06+.44*sin(a),.1*cos(a))) for a in[q*2*pi/48 for q in range(49)]],.085,12)
    if K=='t0':
        rv([(1.96,.2),(1.9,.3),(1.6,.42),(1.0,.52),(.4,.56),(.01,.57)],g,M); rv([(1.98,.2),(2.02,.26),(1.95,.32),(1.84,.32)],d,M)
        for r_,t in((1.62,.035),(1.5,.02)): tube(d,[M@Vector((r_*cos(a),r_*sin(a),.42+(1.62-r_)*.2)) for a in[q*2*pi/90 for q in range(91)]],t,6)
        C_=[(.78*cos(a)-.05,.78*sin(a)) for a in np.linspace(.62,2*pi-.62,40)]+[(.62*cos(a)+.26,.62*sin(a)) for a in np.linspace(2*pi-.9,.9,34)]; tube(d,[M@Vector((x,y,.545-.02*(x*x+y*y))) for x,y in C_+C_[:1]],.05,8); k_=len(C_); add([M@Vector((.15-.9+.35,0,.55))]+[M@Vector((x,y,.545-.02*(x*x+y*y))) for x,y in C_],[(0,q+1,(q+1)%k_+1) for q in range(40)],mat('f0d48a',0,.25,.6),False) # 月の印（ギルドのせりふに合わせる）
        [ell(d,M@Vector((1.3*cos(a),1.3*sin(a),.49)),.045) for a in[q*2*pi/24 for q in range(24)]]
    elif K!='lid':
        rv([(1.96,.22),(2.0,.3),(1.9,.36),(1.78,.3),(1.74,.12)],g,M)
        s_=512; im=Image.new('RGBA',(s_,s_),(0,0,0,0)); q=ImageDraw.Draw(im); c=s_/2; q.ellipse((2,2,s_-3,s_-3),fill='#f4ead0'); q.ellipse((74,74,s_-75,s_-75),outline='#c9b27a',width=2); q.ellipse((16,16,s_-17,s_-17),outline='#5b4a2c',width=2)
        for i in range(60): a=i*pi/30; L=236 if i%5 else 228; q.line((c+L*sin(a),c-L*cos(a),c+241*sin(a),c-241*cos(a)),fill='#4a3a28',width=2 if i%5 else 5)
        from PIL import ImageFont; ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',46)
        for i,t in enumerate('XII I II III IIII V VI VII VIII IX X XI'.split()):
            a=i*pi/6; k=Image.new('RGBA',(150,80),(0,0,0,0)); ImageDraw.Draw(k).text((75,40),t,fill='#2a2018',font=ft,anchor='mm'); k=k.rotate(-math.degrees(a),expand=True,resample=Image.BICUBIC); im.alpha_composite(k,(int(c+196*sin(a)-k.width/2),int(c-196*cos(a)-k.height/2)))
        face_(np.asarray(im)/255.,3.5,3.5,(0,0,.14),M,.08,'dial',.35)
        hd=mat('1b2b3a',0,.3,.5)
        for a,l,w in((0,1.32,.05),(2*pi/3,.86,.075)): e=Vector((sin(a),cos(a),0)); p=Vector((cos(a),-sin(a),0)); tube(hd,[M@(e*-.24+Vector((0,0,.2))),M@(e*l*.5+Vector((0,0,.2))),M@(e*l*.78+Vector((0,0,.2))),M@(e*l+Vector((0,0,.2)))],[w*.7,w*.6,w*1.25,.008],8,.5)
        ell(mat('a5241a',0,.3),M@Vector((0,0,.24)),.1)
    if K=='t2':
        R_=M@Matrix.Rotation(-.22,3,'Z'); pp=T(noisy(['f4ead0','ece0c0','f9f1dc'],32,32,cl=1),'pp',4)
        for z,o,rr in((.40,(0,0),0),(.47,(.05,.06),.05)): box(pp,R_@Vector((1.15+o[0],-1.1+o[1],z)),(1.55,1.2,.045),R_@Matrix.Rotation(rr,3,'Z'))
        for i in range(4): box(mat('5d6a86',0,.9),R_@Vector((1.12-.1*(i%2),-.72-.22*i,.5)),(1.05-.2*(i%2),.045,.01),R_@Matrix.Rotation(.05,3,'Z'))
    if K=='t3':
        sv=mat('dfe6ea',.05,.25,.8); R_=M@Matrix.Rotation(.5,3,'Z'); p=lambda x,y,z=.46:R_@(Vector((x,y,z))+Vector((.5,-1.35,0)))
        for k in range(3): a=pi/2+k*2*pi/3; tube(sv,[p(.25*cos(a)+.2*cos(b),.62+.25*sin(a)+.2*sin(b)) for b in[q*2*pi/24 for q in range(25)]],.06,10)
        tube(sv,[p(0,.3),p(0,-.9)],.075,12); [tube(sv,[p(0,y),p(l,y)],.065,8) for y,l in((-.62,.36),(-.84,.3))]; ell(sv,p(0,.26),.13)
    if K=='lid':
        rv([(.01,0),(1.62,0),(1.74,.04),(1.8,.16),(1.92,.2),(2.06,.12),(2.12,-.1)],g,I3,120); tube(d,[(1.5*cos(a),1.5*sin(a),.015) for a in[q*2*pi/90 for q in range(91)]],.02,6); r2=np.random.default_rng(4)
        for i in range(12):
            x=-1.1+i*.2; 
            if i==0: P=[(x+.17-.34*q/10,.62-1.24*q/10,.005) for q in range(11)]; R0=.03
            else: l=.5+r2.uniform(-.06,.04); P=[(x+.1+r2.uniform(-.004,.004),l-2*l*q/10,.005) for q in range(11)]; R0=.019
            tube(mat('4a2a0c',0,.9),P,[R0*(.3+.7*sin(pi*min(.97,q/10+.03))) for q in range(11)],6)
        PT.update(o0=(-.93,.62,0),o1=(-1.27,-.62,0))
    light_(.5 if K=='lid' else .62); PT['c']=(0,0,0); shot((0,-1.2,15) if K!='lid' else (0,0,14),(0,.55,0) if K!='lid' else (0,0,0),88 if K!='lid' else 100,(0,0,.2),4,520,600,True) if K!='lid' else shot((0,-.0001,14),(0,0,0),100,(0,0,0),4,620,620,True)
if K in('n0','n1'):
    pp=T(noisy(['f4ead0','efe4c6','f8f0da','eadcba'],64,64,cl=1),'pp',2.2,.95); ink=mat('5d6a86',0,1); gk=mat('2f5f42',0,1); W=2.2; h=1.35
    def sheet(y0,y1,z0,z1,sag=.05):
        n=24;V=[(W*(i/n*2-1)+.02*noise.noise(Vector((j*.3,i*.2,y0))),y0+(y1-y0)*j/8,z0+(z1-z0)*j/8+sag*sin(pi*j/8)+.03*noise.noise(Vector((i*.2,j*.3,y0)))) for j in range(9) for i in range(n+1)]; o=add(V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(8) for i in range(n)],pp); k=o.modifiers.new('s','SOLIDIFY'); k.thickness=.03
    r2=np.random.default_rng(3)
    def line(y,x0,x1,m,z=.12,a=.02):
        x=x0
        while x<x1: l=min(r2.uniform(.18,.5),x1-x+.05); box(m,(x+l/2,y+r2.normal()*.008,z),(l,.055 if m is ink else .075,.012)); x+=l+.09
    sheet(h*1.5,h*.5,.12,.02); sheet(h*.5,-h*.5,.02,.14)
    for i in range(3): line(h*1.28-i*.34,-1.8,1.5-.5*(i%2),ink,.2)
    for i in range(3): line(h*.3-i*.34,-1.8,1.3-.4*(i%2),ink,.2)
    if K=='n0': sheet(-h*.5+.01,h*.42-.9,.2,.3,.1)
    else:
        sheet(-h*.5,-h*1.5,.14,.05)
        for i in range(2): line(-h*.5-.45-i*.42,-1.5,1.3-.7*i,gk,.22,.045)
    PT['f']=(0,-h*.5,0); light_(.5); shot((0,-4.5,14),(0,0,0),78,(0,0,0),4,700,760,True)
if K=='tag':
    w_,h_=56,84; a=np.zeros((h_,w_,4)); a[...,3]=1; a[...,:3]=hx('1c1518')[0]*(1+.12*rng.normal(size=(h_,w_,1)))
    im=Image.fromarray((a.clip(0,1)*255).astype('uint8'),'RGBA'); q=ImageDraw.Draw(im); R=lambda c,x,y,w,h:q.rectangle((x,y,x+w-1,y+h-1),fill=c)
    q.rectangle((2,2,53,81),outline='#c9a24a'); q.rectangle((4,4,51,79),outline='#6a4c1e')
    q.ellipse((13,20,42,58),fill='#5e3f29'); q.ellipse((11,14,28,34),fill='#7a5638'); q.ellipse((27,14,44,34),fill='#7a5638'); q.polygon([(11,10),(20,16),(12,24)],fill='#7a5638'); q.polygon([(44,10),(35,16),(43,24)],fill='#7a5638'); q.ellipse((19,33,36,56),fill='#a07a50')
    for y in range(36,54,4):
        for x in range(21+(y//4)%2*2,35,4): R('#6b4a32',x,y,2,2)
    for x in(14,31): q.ellipse((x,18,x+10,28),fill='#2a0a0a')
    q.polygon([(27,27),(25,31),(28,35),(31,31)],fill='#d9a441'); R('#d9a441',22,57,4,3); R('#d9a441',30,57,4,3); R('#c9a24a',10,62,36,2); R('#c9a24a',16,68,24,1); R('#c9a24a',20,72,16,1)
    M=Matrix.Rotation(-.1,3,'X')@Matrix.Rotation(-.16,3,'Y'); m=tmat(np.asarray(im)/255.,'tg',alpha=True,proj='UV',rough=.55); o=add([M@Vector(v) for v in((-1.4,-2.1,.1),(1.4,-2.1,.1),(1.4,2.1,.1),(-1.4,2.1,.1))],[(0,1,2,3)],m,False); u=o.data.uv_layers.new()
    for i,v in enumerate(((0,0),(1,0),(1,1),(0,1))): u.data[i].uv=v
    box(mat('3a1014',0,.6),M@Vector((0,0,0)),(2.9,4.3,.18),M); g=brass()
    for x in(-1.47,1.47): tube(g,[M@Vector((x,-2.17,.04)),M@Vector((x,2.17,.04))],.1,10)
    for y in(-2.17,2.17): tube(g,[M@Vector((-1.47,y,.04)),M@Vector((1.47,y,.04))],.1,10)
    for x in(-1.47,1.47):
        for y in(-2.17,2.17): ell(g,M@Vector((x,y,.06)),.17)
    for x in(-.45,.40): ell(mat('ff1a08',.5,.25),M@Vector((x,.97,.1)),(.21,.21,.13)); ell(mat('ffc890',3),M@Vector((x+.05,1.03,.22)),.05)
    light_(.55); shot((0,-1,15),(0,0,0),92,(0,0,0),4,460,640,True)
if K=='ran': # 手さげの灯り
    ir=mat('3a3028',0,.45,.7); g=brass(); tube(ir,[(0,0,0),(0,0,.12),(0,0,.2)],[.85,.85,.7],8); tube(g,[(0,0,.2),(0,0,.3)],[.74,.74],8)
    for k in range(6): a=k*pi/3+.3; tube(ir,[(.66*cos(a),.66*sin(a),.28),(.66*cos(a),.66*sin(a),1.75)],.05,8)
    for z in(.7,1.3): tube(ir,[(.68*cos(a),.68*sin(a),z) for a in[q*2*pi/40 for q in range(41)]],.022,5)
    tube(g,[(0,0,1.75),(0,0,1.85)],[.76,.76],8); tube(ir,[(0,0,1.85),(0,0,2.2),(0,0,2.45)],[.8,.42,.16],8); ell(g,(0,0,2.5),.13); tube(ir,[(.5*cos(a),0,2.5+.62*sin(a)) for a in[q*pi/24 for q in range(25)]],.045,8)
    tube(mat('f0e6cc',.3),[(0,0,.3),(0,0,.85)],.17,14)
    for s_,c,e in((1,'ff9a3a',10),(.62,'ffd070',16),(.32,'fff6d8',22)): tube(mat(c,e),[(0,0,.85),(0,0,.85+.2*s_),(0,0,.85+.62*s_)],[.05,.15*s_,.01],12)
    pt(0,0,1.15,150,(1,.62,.28),.12); world((.2,.24,.4),.7); area((-4,-6,5),120,4,(.5,.7,-.5),(.6,.72,1)); PT['f']=(0,0,1.1); shot((0,-12,3.2),(0,0,1.5),92,(0,-.5,1.2),3,420,560,True)
if K in('p0','p1'): # 道の灯り（消えている、ともっている）
    ir=mat('2a2c34',0,.5,.55); b=K=='p1'; tube(ir,[(0,0,0),(0,0,2.5)],.075,10); tube(ir,[(0,0,0),(0,0,.25)],[.26,.18],10); box(ir,(0,0,2.52),(.44,.44,.08)); box(mat('ffc45e',9) if b else mat('4a5a58',0,.3),(0,0,2.8),(.3,.3,.46)); [tube(ir,[(x,y,2.5),(x,y,3.08)],.03,5) for x in(-.18,.18) for y in(-.18,.18)]; cone(ir,(0,0,3.06),.38,.32,4); tube(ir,[(.08*cos(a),0,3.45+.08*sin(a)) for a in[q*pi/8 for q in range(17)]],.02,5)
    if b: pt(0,-.45,2.75,40)
    world((.4,.5,.6),.6); area((-4,-6,6),220,4,(.5,.7,-.5),(.85,.92,1)); PT['f']=(0,0,2.8); PT['b']=(0,0,0); shot((0,-16,2.2),(0,0,1.8),100,(0,0,2),5,220,520,True)
# ---- 嵐の海。a0=空と沖の波 a1=手前の大波（上のふちから先が透ける） fn=小舟（透ける） fl=飾りの旗
def WV(x,y,s=1):
    q=.9*noise.noise(Vector((x*.10,y*.10,0))); c=lambda v:(1-abs(sin(v)))**1.6; n_=noise.noise
    return s*(1.9*c(y*.36+x*.07+2.2*q+.4)*(.65+.5*n_(Vector((x*.12,y*.2,3))))+.75*c(y*.8-x*.28+3*q+2)+.5*n_(Vector((x*.4,y*.7,2)))+.16*n_(Vector((x*1.4,y*2,5)))-.9)
def storm_(y0,y1,nx,ny,w,s):
    V=[];H=[]
    for j in range(ny):
        for i in range(nx): x=(i/(nx-1)-.5)*w; y=y0+(y1-y0)*j/(ny-1); h=WV(x,y,s); V.append((x,y,h)); H.append(h/s)
    C=noisy(['1b2f58','223a68','182a50','2a4878'],ny//3,ny//3); F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]; P=hx('0f1b38','172848','22385f','3a5683','7f98bd','d5e0ee'); mm=[mat('%02x%02x%02x'%tuple(int(q*255) for q in c),.02 if k<4 else .12,.16 if k<4 else .6) for k,c in enumerate(P)]
    o=add(V,F,mm[0]); [o.data.materials.append(q) for q in mm[1:]]
    for p in o.data.polygons:
        h=sum(H[q] for q in p.vertices)/4+rng.normal()*(0 if K=='a1' else .16)+(.05 if K=='a1' else .12)*noise.noise(Vector(p.center)*2)-(.62 if K=='a1' else 0); p.material_index=0 if h<-.6 else 1 if h<-.1 else 2 if h<.4 else 3 if h<.8 else 4 if h<1.05 or K=='a1' else 5
if K in('a0','a1'):
    if K=='a0':
        storm_(-14,70,230,330,90,1); sky(('3a4a72','2c3a60','1c2848','111a36','0a1028'),('5a6a94','303e68','1a2446'),y=80,cy=.55,em=.55); w0=rng
        for i in range(0): pass
    else: storm_(-15,-8.6,620,210,34,.9)
    world((.12,.18,.36),.9); sun((.35,.7,-.5),2.6,(.62,.76,1),.05); area((-5,-2,9),700,5,(.4,.8,-.8),(.6,.74,1)); area((0,24,10),1600,10,(0,-.9,-.5),(.5,.66,1))
    shot((0,-17,5.0) if K=='a0' else (0,-19,3.2),(0,3,1.6) if K=='a0' else (0,-9,1.1),40 if K=='a0' else 34,(0,-2,1),.3,900 if K=='a0' else 1350,1050,K=='a1',exp=.35)
# 小舟は4枚。fn=砂の上の舟 fo=浮いている舟（水から下は描かない） fg,ff=それぞれの手前の側だけ。人の絵を、奥の舟と手前の側の間にはさむ
if K in('fn','fo','ff','fg'):
    near=K in('ff','fg'); wet=K in('fo','ff'); M=Matrix.Rotation(.18,4,'Z'); WL=.2; n=24; R_=[]
    for i in range(n+1):
        u=-1+2*i/n; w=.95*(1-abs(u)**2.4)**.7+.02; z=.42*u*u; a=[(w,.75+z),(w*.82,.3+z*.8),(w*.3,z*.6),(-w*.3,z*.6),(-w*.82,.3+z*.8),(-w,.75+z)]
        if wet: # 水面 WL で切る
            g=lambda p,q:(p[0]+(q[0]-p[0])*(WL-p[1])/(q[1]-p[1]+1e-9),WL)
            if a[2][1]<WL: a[2]=g(a[1],a[2]) if a[1][1]>WL else a[1]
            if a[3][1]<WL: a[3]=g(a[4],a[3]) if a[4][1]>WL else a[4]
        R_.append([(2.3*u,y,zz) for y,zz in a])
    V=[M@Vector(p) for r in R_ for p in r]; J=range(3,5) if near else (range(5) if not wet else (0,1,3,4)); wd=WD()
    o=add(V,[(i*6+j,i*6+j+1,i*6+j+7,i*6+j+6) for i in range(n) for j in J],wd,False); k=o.modifiers.new('s','SOLIDIFY'); k.thickness=.08
    tr=mat('5a3a22')
    for s_ in((5,) if near else (0,5)): tube(tr,[tuple(M@Vector(r[s_])) for r in R_],.075,8)
    for q in((4,) if near else (1,4)): tube(tr,[tuple(M@(Vector(r[q])*1.02)) for r in R_],.035,6)
    if not near:
        box(WD(),tuple(M@Vector((0,0,.26))),(2.3,.7,.06),M.to_3x3()); [box(wd,tuple(M@Vector((2.3*u,0,.55))),(.38,1.55 if abs(u)<.3 else 1.25,.09),M.to_3x3()) for u in(-.52,0,.52)]
        tube(tr,[tuple(M@Vector(p)) for p in((-1.75,.42,.62),(1.55,.5,.72))],.04,6); box(tr,tuple(M@Vector((-1.9,.42,.62))),(.5,.05,.2),M.to_3x3())
    if wet: # 水ぎわの白い線
        fo=mat('d8eef2',.5); tube(fo,[tuple(M@Vector((r[3][0]*1.02,r[3][1]*1.05-.13*(1-abs(r[3][0]/2.3)**3),WL))) for r in R_],.03,5)
    world((.5,.6,.8),.7); sun((-.45,.6,-.75),4,(1,.92,.8),.04); PT['in']=tuple(M@Vector((0,0,.6))); PT['lo']=tuple(M@Vector((0,-.95,.75))); PT['w']=tuple(M@Vector((0,-.6,WL))); shot((0,-13,5.2),(0,0,.5),80,(0,0,.4),4,640,380,True)
if K=='fl':
    P=[(-5+10*i/60,0,-1.15*sin(pi*i/60)) for i in range(61)]; rope_=mat('6a4a2c',0,.9); tube(rope_,P,.035,6)
    for i in range(14):
        u=(i+.5)/14; x=-5+10*u; z=-1.15*sin(pi*u); c=('c8403a','e6b84a','4f8f6a','4a7fb0')[i%4]; n=8; tw=rng.uniform(-.25,.25); V=[(x+(q/n-.5)*.56*(1-r_/n),.12*sin(q*.8+i)*(r_/n)+tw*(q/n-.5)*r_/n,z-.72*r_/n) for r_ in range(n+1) for q in range(n+1)]
        o=add(V,[(a*(n+1)+b,a*(n+1)+b+1,(a+1)*(n+1)+b+1,(a+1)*(n+1)+b) for a in range(n) for b in range(n)],T(noisy([c,c,'%02x%02x%02x'%tuple(int(int(c[k:k+2],16)*.86) for k in(0,2,4))],32,32,cl=2),'f%d'%i,2.5)); k=o.modifiers.new('s','SOLIDIFY'); k.thickness=.025
    world((.5,.6,.8),.8); sun((.4,.8,-.6),4,(1,.92,.8),.04); shot((0,-26,.2),(0,0,-.85),90,(0,0,0),5,1000,300,True)
# ---- 霧の中の道。堤の上の石だたみが、海の上を奥の岬へ続く
if K=='mi':
    st=STN(18); pv=T(bricks(['a59c88','b5ab95','93897a','a89f8d'],'6a6f5c',64,64,16,16,22),'pv',1.1); dk=DKS(); gr=T(noisy(['6f8a48','84a058','5c763c','98b468'],64,64,cl=2),'gr',1.4)
    X=lambda y:2.6*sin((y+6)*.17)*(1 if y>-6 else 1)
    L=[X(-10+.6*k) for k in range(100)]; ys=[-10+.6*k for k in range(100)]; 
    def strip(m,a,b,z,z2=None): V=[(x+s_,y,z) for x,y in zip(L,ys) for s_ in(a,b)]; add(V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(99)],m,False)
    strip(pv,-1.5,1.5,.02)
    for k in range(0,100): x,y=L[k],ys[k]; [box(st,(x+s_*1.72,y,.0),(.5,.58,.5),Matrix.Rotation(.1*sin(k*3),3,'Z')) for s_ in(-1,1)]; [(box(dk,(x+s_*2.2,y,-1.0),(.9,.62,1.8)),box(gr,(x+s_*2.35,y,-.1),(.8,.62,.1))) for s_ in(-1,1)]; k%3==0 and [rock(dk,(x+s_*3.0,y,-1.5),(1.1,1.0,1.1),k*2+(s_>0),(0,0,k),.14,3) for s_ in(-1,1)]
    gc=[tmat(tuft(p,fl=f),'g%d'%i,alpha=True,proj='UV') for i,(p,f) in enumerate(((['6f9448','8db55c','557f38','a4c070'],None),(['7aa44e','98bc62','5c863c'],['f4f0e0','ffd86a'])))]
    for i in range(260): k=rng.integers(0,70); s_=rng.choice([-1,1]); card(gc[i%2],(L[k]+s_*rng.uniform(2.05,2.7),ys[k]+rng.uniform(-.3,.3),-.05),.6,.55,rng.uniform(-.5,.5))
    sea_(-1.5,('4a8a9a','5a9aa8','437f90','7ab4bc'),foam=60,y0=-16,y1=120); 
    for i in range(7): rock(gr if i%2 else dk,(-9+i*3.2,54+2*(i%3),-1),(4.6,4,2.6+1.2*(i%2)),i+5,(0,0,i),.16,4)
    sky(('dfe8e2','c6d8d6','a8c4c8','8cb0ba','7aa2b0'),('eef2ee','d4e0de','b4cbd0'),y=96,cy=.5); world((.5,.62,.68),.75); sun((-.4,.5,-.7),2.6,(1,.94,.84),.15); mist((0,40,4),(140,80,18),.016,(.88,.95,.96))
    for k in range(30): u=k/29; y=-4.5+34*u**1.25; PT['%02d'%k]=(X(y),y,.02); PT['x%02d'%k]=(X(y)+1,y,.02)
    shot((0,-15,5.6),(0,6,.6),40,(0,4,0),.3,exp=-.1)
