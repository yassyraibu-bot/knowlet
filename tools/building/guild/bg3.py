"""デザイン案A〜Dの背景。縦長。人と番人の影は、見えない札を立てて落とす"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bg; from bg import *
K=sys.argv[1]; Q=float(sys.argv[2]) if len(sys.argv)>2 else 1
O2=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','out3' if len(sys.argv)>3 else 'out2')
HP=(-2.35,.9,0); BP=dict(a=(2.0,2.6,0),b=(2.0,2.8,0),c=(1.25,4.3,.5),d=(1.9,2.7,0),h=(0,2,0))[K]; BS=dict(a=1,b=1,c=1.35,d=1.05,h=1)[K]
def stand(name,p,ppu,s=1):
    im=Image.open(f'{O2}/{name}.png'); a=np.asarray(im).astype(float)/255; h,w=a.shape[:2]; a=a.copy(); m=tmat(a,'sh'+name,alpha=True,proj='UV'); o=card(m,(p[0],p[1]+.05,p[2]-.25*s),w/ppu*s,h/ppu*s); o.visible_camera=False; o.visible_glossy=True; o.visible_diffuse=False
def blocks(f,mats,xr=(-16,17),yr=(-9,26)):
    for x in range(*xr):
        for y in range(*yr):
            r=f(x,y)
            if r: box(mats[r[1]],(x,y,r[0]-1),(1,1,2))
def gableroof(c,w,d,h,m):
    x,y,z=c; v=[(x-w/2,y-d/2,z),(x+w/2,y-d/2,z),(x+w/2,y+d/2,z),(x-w/2,y+d/2,z),(x-w/2,y,z+h),(x+w/2,y,z+h)]; add([Vector(q) for q in v],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],m,False)
def fire(x,y,z,s=1,e=14):
    for i in range(7): q=random.uniform(-.16,.16)*s; h=random.uniform(.3,.75)*s; tube(mat(('ffb040','ff7a2a','ffe08a')[i%3],e),[(x+q,y,z),(x+q*1.2,y,z+h*.55),(x+q*.3,y,z+h)],[.1*s,.08*s,.01],6)
def finish2(w,exp=0):
    bpy.context.scene.view_settings.exposure=exp; bpy.context.scene.render.filepath=f'{O2}/{K}raw.png'
    u=lambda p:abs(w((p[0]+.5,p[1],p[2]))[0]-w((p[0]-.5,p[1],p[2]))[0])
    import json; print('PT',json.dumps({'k':K,'h':[*w(HP),u(HP)/36],'b':[*w(BP),u(BP)/36*BS]})); go()
def camera(loc,at,lens,f): return cam(loc,at,lens,(0,1.4,1),f,'x',int(900*Q),int(1500*Q),int(44*Q))
reset()
if len(sys.argv)<=3: stand(f'{K}h0',HP,36); stand(f'{K}b0',BP,36,BS)
if K=='a': # 夕映えの石門
    grass=tmat(noisy(['6b7a34','7d8a3c','5a6a2e','94974a','4c5c2a'],64,64),'g',1.5); path=tmat(bricks(['948a78','a59a84','837a6c'],'5c5f3c',64,64,16,16,40),'p',1.3); stone=tmat(bricks(['857f7a','96908a','746e6c'],'45423c',64,64,16,8,20),'s',1.5)
    hh=lambda x,y:round((noise.noise(Vector((x*.2,y*.2,3)))*.8+max(0,(y-8)*.2)+max(0,abs(x)-7)*.16)*4)/4
    blocks(lambda x,y:(0,1) if abs(x-.3*math.sin(y*.4))<4.6 and math.hypot(x*.8,y-2)<5 else (min(hh(x,y),.25) if math.hypot(x*.8,y-2)<7 else hh(x,y),0),[grass,path])
    for x,y,h,ro in((-4.6,6.8,4.6,.05),(-2.7,8.8,6,-.03),(2.9,9,6.4,.03),(5.3,6.9,4.9,-.06),(-7,4.6,3.2,.1),(7.4,4.5,3.4,-.1)): rock(stone,(x,y,h/2-.1),(1.15,.9,h),int(h*10),(0,ro,.2),.09,4)
    rock(stone,(.1,8.9,6.5),(7.6,1,.95),77,(0,.015,0),.05,5)
    lf=[tmat(tree(p),f't{i}',alpha=True,proj='UV') for i,p in enumerate((['e0b050','c08a38','96682e','6a4a28','46341f'],['d88a3c','b0642c','864826','5c3420','3c2418']))]
    for i in range(26): card(lf[i%2],(rng.uniform(-15,15),rng.uniform(15,25),1),6.5,8.6)
    for x,y,k in((-8.5,7.5,0),(8.8,8,1),(-9.5,3,1),(9.8,3,0)): card(lf[k],(x,y,.1),6.6,8.8)
    tf=[tmat(tuft(['a8a04c','c8b85a','848a3c','dcc870'],fl=f),f'f{i}',alpha=True,proj='UV') for i,f in enumerate((None,None,['f4e0c0','ffb86a']))]
    for i in range(620):
        x=rng.uniform(-10,10); y=rng.uniform(-8.5,13); X,Y=round(x),round(y); r=math.hypot(X*.8,Y-2)
        if r<5 and abs(X-.3*math.sin(Y*.4))<4.6: continue
        card(tf[i%3],(x,y,(min(hh(X,Y),.25) if r<7 else hh(X,Y))-.03),.8,.75,rng.uniform(-.5,.5))
    world((.42,.36,.55),1.0); sun((-.5,-.74,-.42),13,(1,.56,.24),.012); mist((0,13,6),(70,42,24),.0055,(1,.86,.7)); area((0,24,7),1500,8,(0,-1,-.1),(1,.55,.25))
    finish2(camera((0,-15.5,6.3),(0,3.2,1.9),41,.075),-.1)
if K=='b': # 月夜の広場
    cob=tmat(bricks(['6e727c','7f838c','5d626e','888a90'],'33363e',64,64,8,8,6),'c',1.3,rough=.42); wall=tmat(noisy(['cbbfa6','d8ccb2','bfb298'],64,64),'pl',1.5); brk=tmat(bricks(['7a7470','8a827c','6a6462'],'3c3836',64,64,16,8,8),'s',1.5); wd=tmat(planks(['4a3226','5a3e2e','3c281e'],pw=16),'wd',1.5); rf=tmat(bricks(['4a5470','56607c','3e4862'],'262c3e',64,64,8,8),'rf',1.5); wn=mat('ffb04a',7)
    box(cob,(0,8,-1),(40,40,2))
    pd=bpy.data.materials.new('pud'); pd.use_nodes=True; q=next(n for n in pd.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); q.inputs['Base Color'].default_value=(.3,.36,.5,1); q.inputs['Metallic'].default_value=.75; q.inputs['Roughness'].default_value=.04; q.inputs['IOR'].default_value=1.9
    for cx,cy,a,b_ in((-.4,-.6,1.9,.7),(2.9,.2,1.5,.5),(-3.6,2.6,1.1,.4),(.2,4.2,1.3,.4),(1.3,-3.6,2.2,.8),(-3.2,-3.4,1.5,.6)): add([Vector((cx+a*cos(t)*(1+.18*sin(3*t+cx)),cy+b_*sin(t)*(1+.2*cos(2*t)),.008)) for t in[i*2*pi/40 for i in range(40)]],[tuple(range(40))],pd,False)
    for x,y,w,h,d in((-6.4,9,5.2,3.8,4),(-.2,11.5,5.6,4.6,4),(6.3,9.2,5.4,4.1,4)):
        box(brk,(x,y,.6),(w+.1,d+.1,1.2)); box(wall,(x,y,1.2+(h-1.2)/2),(w,d,h-1.2)); gableroof((x,y,h),w+.9,d+1,2.7,rf); f=y-d/2-.06
        for u in(-.5,-.17,.17,.5): box(wd,(x+u*w,f,h/2+.5),(.22,.16,h-1))
        for z in(1.25,h-.1,2.5): box(wd,(x,f,z),(w,.18,.2))
        for u in(-.335,.0,.335):
            if u or x<-1 or x>1: box(wn,(x+u*w,f+.02,1.95),(.72,.1,.75)); box(wd,(x+u*w,f-.05,1.95),(.07,.08,.8)); box(wd,(x+u*w,f-.05,1.95),(.75,.08,.07))
            if h>4: box(wn,(x+u*w,f+.02,3.15),(.6,.1,.6)); box(wd,(x+u*w,f-.05,3.15),(.06,.08,.62))
    box(wd,(-.2,9.4,1.05),(1.1,.1,2.1))
    for x in range(-9,10,3): box(brk,(x*1.0,14.5+abs(x)*.2,4),(2.4,1,8+(x%2)*2))
    box(brk,(0,17,5),(4,4,13)); gableroof((0,17,11.5),4.8,4.8,4,rf); box(wn,(0,14.9,9),(.7,.1,1.4))
    for x,y in((-4.7,3.9),(4.9,4.6),(-5.2,-1.6),(5.3,-1.2)):
        tube(mat('2a2c34',0,.5,.6),[(x,y,0),(x,y,2.6)],.07,8); box(mat('2a2c34'),(x,y,2.62),(.42,.42,.08)); ell(mat('ffbe62',16),(x,y,2.9),.19); box(mat('2a2c34'),(x,y,3.2),(.5,.5,.1)); area((x,y-.1,2.9),260,.15,col=(1,.58,.24),t='POINT')
    for x,y,s in((-3.9,5.6,.8),(-3.2,6,.65),(3.6,6.2,.85),(5.6,2.6,.7)): box(wd,(x,y,s/2),(s,s,s),Matrix.Rotation(.3*x,3,'Z'))
    for x,y in((4.4,6.3),(-5.6,3.2)): tube(wd,[(x,y,0),(x,y,.5),(x,y,1)],[.36,.45,.36],14)
    world((.05,.09,.24),.75); sun((.45,-.72,-.62),2.6,(.42,.6,1),.02); area((1.5,-1.5,4.5),130,2,(0,.5,-1),(.6,.72,1)); mist((0,12,6),(60,26,24),.008,(.6,.72,1))
    finish2(camera((0,-15.5,5.6),(0,3.2,2.1),41,.075),.55)
if K=='c': # 地下の祭壇
    fl=tmat(bricks(['6a6a62','7a786c','5a5c58'],'2a2c2a',64,64,16,16,10),'fl',1.3,rough=.6); st=tmat(bricks(['6c6a62','7c786e','5c5a56'],'2e2c2a',64,64,16,8,10),'st',1.5); gd=mat('c89a3e',.1,.35,.7); ru=mat('57e0c0',7)
    box(fl,(0,2,-1),(24,40,2))
    for i in range(5): box(st,(0,7+i*.9,.25+i*.35-.5),(9-i*.5,2.2,1+i*.0+.35))
    box(fl,(1.1,4.5,.0),(6,3.4,1)); box(st,(0,14,7),(24,1,16)); box(st,(-7.6,5,6),(1,26,14)); box(st,(7.6,5,6),(1,26,14))
    for x in(-5.4,5.4):
        for y in(-1.5,3.5,8.5):
            box(st,(x,y,.35),(1.7,1.7,.7)); tube(st,[(x,y,.7),(x,y,8.5)],[.62,.55],12); box(gd,(x,y,.78),(1.45,1.45,.14)); box(st,(x,y,7),(1.7,1.7,.7)); ring=[(x+.66*cos(t),y+.66*sin(t),3.9) for t in[i*pi/12 for i in range(25)]]; tube(gd,ring,.06,6)
    # 奥の大きな輪
    for r,w_ in((2.7,.2),(2.1,.07)): tube(st if r>2.5 else ru,[(r*cos(t),13.2,6.2+r*sin(t)) for t in[i*pi/32 for i in range(65)]],w_,8)
    for k in range(3): a=pi/2+k*2*pi/3; tube(ru,[(.95*cos(a)+.8*(1-t*.9)*cos(a+pi+t*9),13.3,6.2+.95*sin(a)+.8*(1-t*.9)*sin(a+pi+t*9)) for t in[i/50 for i in range(51)]],.08,8)
    for x,y in((-3.9,5.6),(4.4,2.0),(-4.3,-1.9),(4.3,-3.6)): tube(mat('2c2a28',0,.5,.5),[(x,y,0),(x,y,.25),(x,y,1.1),(x,y,1.35)],[.4,.14,.14,.48],12); fire(x,y,1.3,1.05); area((x,y-.1,1.95),330,.15,col=(1,.45,.16),t='POINT')
    for i in range(34): a=rng.uniform(0,2*pi); r=rng.uniform(4.2,6.3); s=rng.uniform(.2,.6); rock(st,(r*cos(a)*.95,2+r*sin(a)*1.3,s*.3),(s*1.2,s,s*.8),i,(0,0,a),.12,2)
    l=bpy.data.lights.new('sp','SPOT'); l.energy=19000; l.color=(.72,.95,1); l.spot_size=rd(24); l.spot_blend=.35; l.shadow_soft_size=.25; o=bpy.data.objects.new('sp',l); bpy.context.collection.objects.link(o); o.location=(3.4,5.5,14); o.rotation_euler=(Vector((-.1,2.3,0))-Vector(o.location)).to_track_quat('-Z','Y').to_euler()
    world((.06,.1,.12),.55); mist((0,4,7),(15,19,15),.03,(.85,.95,1))
    finish2(camera((0,-15.2,4.3),(0,3.2,2.7),40,.075),.5)
if K=='d': # 雪の峠
    sn=tmat(noisy(['e4ecf6','d6e2f0','f2f6fb','c8d6e8'],64,64),'sn',1.5); pa=tmat(bricks(['a8b0bc','bac2cc','98a0ae'],'dfe8f2',64,64,16,16,0),'pa',1.3); st=tmat(bricks(['77808e','8690a0','687080'],'444c5a',64,64,16,8),'st',1.5); sw=mat('f0f5fb')
    hh=lambda x,y:round((noise.noise(Vector((x*.22,y*.22,8)))*.9+max(0,(y-8)*.3)+max(0,abs(x)-6.5)*.3)*4)/4
    blocks(lambda x,y:(0,1) if math.hypot(x*.8,y-2)<4.6 and (x*7+y*13)%5 else (min(.25,max(0,hh(x,y))) if math.hypot(x*.8,y-2)<6.5 else hh(x,y),0),[sn,pa])
    for x,y,h in((-4.8,7.2,3.4),(-2.4,8.8,4.8),(.6,9.4,5.6),(3.4,8.8,4.6),(5.9,7,3.2),(-7,3.9,2.6),(7.4,3.6,2.6)): rock(st,(x,y,h/2-.1),(1.15,.85,h),int(h*10),(0,rng.uniform(-.08,.08),.2),.1,4); rock(sw,(x,y,h+.0),(1.2,.95,.34),int(h*7),(0,0,.2),.1,3)
    def pine(w=56,h=96):
        a=np.zeros((h,w,4)); P=hx('2c4a4c','3a5e5c','223a40'); S=hx('eef4fb','cfdceb')
        a[h-12:,w//2-2:w//2+2]=(*hx('3a2c28')[0],1)
        for t in range(6):
            y0=4+t*13; H=24
            for y in range(y0,min(h-8,y0+H)):
                r=(y-y0)/H*(7+t*3.6)+1
                for x in range(int(w/2-r),int(w/2+r)+1):
                    if 0<=x<w and rng.random()<.96: c=P[rng.integers(3)]; snow=(y-y0)<H*.5+rng.normal()*3 and x<w/2+r*.5; a[y,x]=(*(S[0 if x<w/2 else 1] if snow else c),1)
        return a
    pn=[tmat(pine(),f'pn{i}',alpha=True,proj='UV') for i in range(3)]
    for i in range(34): y=rng.uniform(12,26); card(pn[i%3],(rng.uniform(-15,15),y,max(0,(y-8)*.28)),4.6,7.9)
    for x,y,k in((-7.8,6.2,0),(8.2,6.6,1),(-8.6,1,2),(8.8,.6,0)): card(pn[k],(x,y,.2),4.9,8.4)
    tf=tmat(tuft(['9a8a6a','b8a884','7c6e58'],n=7),'dg',alpha=True,proj='UV')
    for i in range(130):
        x=rng.uniform(-9,9); y=rng.uniform(-8,11); X,Y=round(x),round(y); r=math.hypot(X*.8,Y-2)
        if r>4.8: card(tf,(x,y,(min(.25,max(0,hh(X,Y))) if r<6.5 else hh(X,Y))-.03),.7,.7)
    world((.3,.42,.74),.8); sun((.8,-.5,-.42),9,(1,.6,.42),.02); mist((0,18,8),(70,20,26),.03,(.86,.92,1))
    finish2(camera((0,-15.5,6.3),(0,3.2,2.0),41,.075),-.35)

if K=='h': # ギルドの中。炉の火と、高い窓からの一筋の光
    wall=tmat(bricks(['6c6862','7a756c','5e5a54','726c62'],'2c2a28',64,64,16,8,6),'w',1.5); fl=tmat(bricks(['6a625a','766e64','5c564e'],'2a2826',64,64,16,16,2),'fl',1.3,rough=.55); wd=tmat(planks(['5a3c28','6a4830','4c3222'],pw=16),'wd',1.5); gd=mat('c89a3e',.12,.35,.7); ru=mat('57e0c0',5); ir=mat('2c2a28',0,.5,.5); steel=mat('b8c2cc',.05,.25,.6)
    box(fl,(0,2,-1),(24,40,2)); box(wall,(0,10,7),(24,1,18)); box(wall,(-6.3,4,7),(1,26,18)); box(wall,(6.3,4,7),(1,26,18))
    for x in(-5.3,-2.35,2.35,5.3): box(wall,(x,9.3,6),(.9,.9,14)); box(gd,(x,9.25,4.7),(1,1,.12))
    for z in(5.2,8.4): box(wd,(0,9.1,z),(12,.5,.45))
    box(wall,(0,8.9,1.7),(3.7,1.6,3.6)); box(mat('120d0b'),(0,8.15,1.35),(2.3,.2,2.1)); box(wd,(0,8.2,3.55),(4.1,1.7,.3))
    for i in range(5): tube(mat('3e281a'),[(-.7+i*.28,7.95,.5+.1*(i%2)),(-.25+i*.28,7.9,.62)],.12,8)
    for dx in(-.55,0,.5): 
        fire(dx,7.85,.55,1.5,10)
    # 炉の上の石の輪
    tube(wall,[(1.25*cos(t),8.75,6.75+1.25*sin(t)) for t in[i*pi/32 for i in range(65)]],.15,8)
    for k in range(3): a=pi/2+k*2*pi/3; tube(ru,[(.45*cos(a)+.38*(1-t*.9)*cos(a+pi+t*9),8.7,6.75+.45*sin(a)+.38*(1-t*.9)*sin(a+pi+t*9)) for t in[i/50 for i in range(51)]],.045,8)
    # 受付
    box(wd,(0,5.9,.55),(2.7,.9,1.1)); box(mat('1f4a3e'),(0,5.9,1.14),(2.85,1,.09)); box(gd,(0,5.42,.98),(2.72,.05,.07))
    # 武器屋
    box(wd,(-3.55,3.3,.5),(3.1,1,1)); box(mat('6a2428'),(-3.55,3.3,1.04),(3.25,1.1,.09)); box(ir,(-4.5,3.2,1.25),(.8,.35,.32)); tube(steel,[(-3.4,3.1,1.15),(-2.3,3.0,1.15)],[.07,.03],8)
    for x,c in((-4.4,'24506a'),(-2.7,'7a2a2e')): tube(gd,[(x,2.76,.5),(x,2.7,.5)],[.4,.4],20); tube(mat(c),[(x,2.7,.5),(x,2.64,.5)],[.32,.32],20)
    for i in range(4): x=-4.75+i*.62; tube(steel,[(x,8.75,3.7),(x,8.75,2.1),(x,8.75,1.85)],[.1,.09,.01],8,.4); tube(gd,[(x-.22,8.7,3.72),(x+.22,8.7,3.72)],.05); tube(mat('3a2418'),[(x,8.7,3.72),(x,8.7,4.1)],.045,8)
    # 薬屋
    box(wd,(3.55,3.3,.5),(3.1,1,1)); box(mat('3a2e5e'),(3.55,3.3,1.04),(3.25,1.1,.09))
    for x,c in((2.45,'57c07a'),(2.85,'e0574a'),(4.7,'5aa0e0')): ell(mat(c,1.2,.3),(x,3.0,1.27),.18); tube(mat('cfe0e0',.2),[(x,3.0,1.42),(x,3.0,1.63)],.06,8)
    for z in(1.7,2.6,3.5):
        box(wd,(3.8,8.6,z),(2.3,.6,.1))
        for i in range(7): x=2.85+i*.32; c=('57c07a','e0574a','5aa0e0','e8c050','b070d8')[rng.integers(5)]; r=rng.uniform(.1,.14); ell(mat(c,1,.3),(x,8.4,z+.05+r),r); tube(mat('cfe0e0',.2),[(x,8.4,z+r*2),(x,8.4,z+r*2+.14)],.04,6)
    # 依頼板
    for s in(1.75,2.95): tube(wd,[(s,6.9,0),(s,6.9,2.75)],.07,8)
    box(wd,(2.35,6.9,1.95),(1.5,.12,1.3))
    for x,z,t in((1.95,2.2,.1),(2.5,2.25,-.08),(2.05,1.65,-.06),(2.65,1.65,.05)): box(mat(('d8caa4','e6dab8')[int(x*10)%2]),(x,6.8,z),(.38,.03,.46),Matrix.Rotation(t,3,'Y'))
    # 敷物
    box(gd,(0,.9,.012),(2.9,7.4,.02)); box(mat('6a1e24'),(0,.9,.02),(2.6,7.1,.03))
    for x,y,z in((-5.1,2.2,3.6),(5.1,2.2,3.6),(-2.35,8.6,4.2),(2.35,8.6,4.2)): tube(ir,[(x*1.1,y,z-.5),(x,y-.1,z-.3),(x,y-.1,z)],[.05,.05,.17],8); fire(x,y-.1,z,.75); area((x*.94,y-.4,z+.35),150,.15,col=(1,.5,.2),t='POINT')
    for x,y in((-3.9,-3.4),(4.1,-3.9)): tube(wd,[(x,y,0),(x,y,.9)],.16,10); tube(wd,[(x,y,.9),(x,y,1.03)],[1,1],20); ell(mat('ffc062',12),(x+.2,y,1.38),.08); tube(mat('e6dcc0'),[(x+.2,y,1.03),(x+.2,y,1.3)],.07,8); area((x+.2,y-.1,1.6),50,.1,col=(1,.6,.28),t='POINT')
    for x,y in((-5,6.9),(5.1,6.6)): tube(wd,[(x,y,0),(x,y,.65),(x,y,1.3)],[.44,.54,.44],14); tube(ir,[(x,y,.95),(x,y,1.05)],.53,14); tube(ir,[(x,y,.25),(x,y,.35)],.53,14)
    area((0,6.9,1.7),420,.4,col=(1,.46,.17),t='POINT'); area((-3.5,1.6,3.8),110,.6,(0,.6,-1),(1,.75,.5)); area((3.5,1.6,3.8),110,.6,(0,.6,-1),(1,.75,.5)); area((0,3.9,3.6),80,.6,(0,.7,-1),(1,.75,.5))
    l=bpy.data.lights.new('sp','SPOT'); l.energy=12000; l.color=(.72,.95,1); l.spot_size=rd(15); l.spot_blend=.4; l.shadow_soft_size=.25; o=bpy.data.objects.new('sp',l); bpy.context.collection.objects.link(o); o.location=(3.6,3.5,14); o.rotation_euler=(Vector((0,.7,0))-Vector(o.location)).to_track_quat('-Z','Y').to_euler()
    world((.08,.11,.14),.6); mist((0,3,7),(12.4,19,15),.013,(.9,.93,1))
    w=camera((0,-15.2,5.4),(0,3.2,2.5),40,.13); print('PX',{k:[round(w(p)[0]*900),round((1-w(p)[1])*1500)] for k,p in dict(hero=(0,.7,0),guide=(0,6.6,0),gtop=(0,6.4,1.18),smith=(-3.55,4.1,0),stop=(-3.55,3.85,1.08),herb=(3.55,4.1,0),board=(2.35,6.8,1.95),fire=(0,7.9,1),ring=(0,8.7,6.75),t1=(-5.1,2.1,3.9),t2=(-2.35,8.5,4.5)).items()}, 'unit',(w((.5,.7,0))[0]-w((-.5,.7,0))[0])*900,(w((.5,4.1,0))[0]-w((-.5,4.1,0))[0])*900,(w((.5,6.6,0))[0]-w((-.5,6.6,0))[0])*900)
    bpy.context.scene.view_settings.exposure=.5; bpy.context.scene.render.filepath=f'{O2}/hraw.png'; go()
