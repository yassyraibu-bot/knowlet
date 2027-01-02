# 泉の広場。地面 z=0。やわらかい昼の光。カメラは高さ7.5m
K_=WHAT.split('_')[1]; CZ,CD=7.5,58
BAS=[(6.6,1.35),(3.9,3.7),(2.1,6.0)] # 皿の半径と水面の高さ
def fountain():
    cs=carved('fst','a7a294',.42); st=stone('fwal','98948a',1.1,.35); bz=mat('fbz','c79a45',.42,1,bump=4); wt=mat('fw','173c42',.04,.0)
    lath(st,[(8.6,0),(8.6,.35),(7.6,.36),(7.6,.7),(7.0,.7),(7.0,1.1)]); lath(cs,[(7.0,1.05),(7.35,1.15),(7.4,1.5),(7.2,1.62),(6.7,1.6),(6.55,1.45),(6.5,.6),(0,.6)])
    braid(cs,lambda t,s,o:((7.08+.05*o)*cos(t),(7.08+.05*o)*sin(t),.9+.13*s),30,.045,1500)
    lath(cs,[(1.5,.6),(1.6,1.2),(1.1,1.6),(.85,2.2),(1.0,2.7),(1.6,3.0),(3.0,3.2),(3.9,3.55),(4.15,3.85),(4.1,3.95),(3.85,3.92),(3.6,3.6),(0,3.5)]); braid(bz,lambda t,s,o:((4.02+.05*o)*cos(t),(4.02+.05*o)*sin(t),3.62+.13*s),18,.045,1080)
    lath(cs,[(.8,3.4),(.75,4.1),(.5,4.6),(.6,5.1),(1.1,5.4),(1.8,5.65),(2.2,5.9),(2.3,6.12),(2.05,6.16),(1.85,5.95),(0,5.85)]); braid(bz,lambda t,s,o:((2.16+.04*o)*cos(t),(2.16+.04*o)*sin(t),5.94+.09*s),12,.035,720)
    lath(cs,[(.42,5.8),(.36,6.6),(.5,6.9),(.62,7.0),(.45,7.1),(.2,7.15)]); lath(bz,[(.22,7.05),(.26,7.25),(.12,7.5),(.1,7.6)])
    for i in range(8):
        t=2*pi*i/8+pi/8; a=set(sc.objects); spiral3(bz,0,-.02,0,.5,.045); cyl(cs,.56,0,.25); parent([o for o in sc.objects if o not in a],(4.35*cos(t)*.9,4.35*sin(t)*.9,3.1),t+pi/2,.0001)
    for i in range(12): t=2*pi*i/12+pi/12; o=lath(cs,[(0,.6),(.42,.45),(.5,0),(.42,-.45),(0,-.6)],7.25*cos(t),7.25*sin(t),1.75,24); o.scale=(.5,.5,.5)
    for q,z in BAS: lath(wt,[(0,z),(q,z)])
def spst(x,y,h,a=0):
    """渦巻きを彫った立石"""
    m=carved('men','8e8c82',.45); s=h/5; b=set(sc.objects); prism(m,[(-1.1*s,-.6*s),(1.15*s,-.6*s),(1.0*s,2.6*s),(.75*s,4.6*s),(.2*s,5*s),(-.5*s,4.8*s),(-.95*s,3.2*s)],[],-.35*s,.35*s,.16*s); spiral3(carved('sp','c9c4b2',.1),0,-.37*s,2.9*s,.95*s,.06*s); spiral3(carved('sp','c9c4b2',.1),0,-.37*s,1.2*s,.6*s,.045*s); parent([o for o in sc.objects if o not in b],(x,y,0),a)
def arch(x,w_,h,y,st,cs,brk=0):
    P=[(x-w_/2,0),(x-w_/2,h)]; n=14; 
    q=[(x-w_/2+w_*(1-cos(t)),h+w_*sin(t)) for t in[pi/3*i/n for i in range(n+1)]]; q2=[(2*x-a,b) for a,b in q[::-1]]; hole=[(x+w_/2,-.2),]+q2[:0]+[(x-w_/2,-.2)]+q+q2[1:]; return hole
def scene():
    st=stone('wall','a39c8c',.95,.45); cs=carved('trim','aba594',.35); pav=stone('pav','a29d8f',.62,.2,str_=.7)
    f=lambda x,y:-.12
    ground(grassm('gd','6f7f3a','3f5222','8a5e86',.5),-200,200,-56,47,f,60,40); lath(pav,[(0,.02),(24,.02),(24.3,-.3)],0,0,0,128); box(pav,-3.4,3.4,-60,-20,-.3,.03,.03)
    for a,b in((10.2,9.7),(17.5,17.1)): lath(carved('ring','8b8678',.2),[(b,.0),(b,.06),(a,.06),(a,.0)])
    for k in range(9): t=pi*.08+pi*.84*k/8; x,y=20.5*cos(t),20.5*sin(t); spst(x,y,4.6 if k%2 else 5.6,t-pi/2)
    # 街を囲む、大昔の巨大な水門と壁。手前は内側の海（入口の箱庭 hd.py の fountain と同じ景色。形は ../diorama/daimon.py）
    y0=44; box(st,-170,170,y0,y0+3,-1,.9,.05); box(cs,-170,170,y0-.3,y0+3.3,.9,1.3,.05)
    import sys as S_,os as O_; B_=O_.environ['BUILD_DIR']; S_.path[:0]=[B_+'/guild']; A_=S_.argv; S_.argv=['x','x','1']; import bg as G_; S_.argv=A_; D_={**vars(G_)}; exec("T=lambda a,n,sc=1.5,r=.9:tmat(a,n,sc,rough=r)\n"+open(B_+'/diorama/daimon.py',encoding='utf8').read(),D_); from mathutils import Matrix as M_
    DM=D_['Dai'](.6,light=3,moss=14); R0=260; F_=lambda a:(Vector((R0*sin(a),R0*cos(a)-110,0)),Vector((sin(a),cos(a),0))); ga=.172; gw=.066
    def at_(a,k): p,e=F_(a); return M_.Translation(p)@M_(((e.y,e.x,0,0),(-e.x,e.y,0,0),(0,0,1,0),(0,0,0,1)))@M_.Scale(k,4)
    DM.wall(F_,-.95,ga-gw,90,21,4,1.7,7,2); DM.wall(F_,ga+gw,.95,70,21,4,1.7,7,2); DM.gate(at_(ga,2.2),0)
    for a in(-.62,-.45,-.28,-.11,.36,.52,.68): M=at_(a,1.32); DM.bx(M,DM.st,(0,0,-2),(4.5,5,19.5),(.84,.84)); DM.bx(M,DM.tp,(0,0,17.5),(4.4,5,.7)); DM.bx(M,DM.br,(0,0,18.2),(3.2,3.2,2),(.25,.25)); DM.rg(M,DM.go,(0,0,21.2),.9,.16,28)
    sea=mat('sea','2f9ab4',.25); obj('sea',[(-900,y0+3,-.4),(900,y0+3,-.4),(900,400,-.4),(-900,400,-.4)],[(0,1,2,3)],sea)
    RR=random.Random(9); wv=mat('wave','cfeaea',.6)
    for k in range(200): y=y0+6+90*RR.random()**1.3; q=(y+58)/100; x=RR.uniform(-95,95)*q; w_=RR.uniform(.8,3.4)*q; box(wv,x,x+w_,y,y+.5*q*q,-.4,-.3,0)
    for i,(x,y,a) in enumerate(((-47,34,.5),(-62,30,.3),(50,35,-.5),(66,31,-.3),(-82,35,.6),(84,35,-.6))): house(x,y,-.1,8,11,4.6,a,.0,i,thatch if i%2 else None)
    for i,(x,y,h) in enumerate(((-36,33,9),(38,31,10),(-72,37,9),(74,38,10),(-94,30,10),(96,31,10))): tree(x,y,-.1,h,i,('5a6a28','6f7f3a','47561f'),420)
    hea=[mat('hea'+c_,c_,.9) for c_ in('8a5e86','7a4f7c','6f7f3a')]
    for k in range(70):
        t=RR.uniform(0,pi); q=RR.uniform(25,31); x,y=q*cos(t)*1.15,q*sin(t)*.9; V=[];F=[]
        for j in range(260): a=RR.random()*6.28; d=RR.random()**.5*1.3; p=Vector((x+d*cos(a),y+d*sin(a),RR.random()*(1.1-d*.45))); e=Vector((RR.gauss(0,1),RR.gauss(0,1),RR.gauss(0,1))).normalized()*.12; g=e.orthogonal()*1.0; i=len(V); V+=[tuple(p-e),tuple(p+g),tuple(p+e),tuple(p-g)]; F.append((i,i+1,i+2,i+3))
        obj('hb',V,F,hea[k%3])
    [fog(y,-5,h,a,'dfe6e4',1500,y,.012,.95) for y,h,a in((300,12,.3),(900,34,.45))]
if K_=='fo': fountain(); o=obj('sc',[(-60,-30,0),(60,-30,0),(60,40,0),(-60,40,0)],[(0,1,2,3)],mat('scm','a29d8f',.9)); o.is_shadow_catcher=True; frame(-11,11,-2.6,8.4,72,CZ,CD)
if K_=='far': scene(); frame(-75,75,-9,84,13,CZ,CD,False)
if K_=='nea': scene(); frame(-24,24,-7,20,40,CZ,CD,False)
nt=w.node_tree; e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(TEX+'/kloofendal_48d_partly_cloudy_puresky_2k.hdr'); tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.radians(150)); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],e.inputs[0]); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[0].default_value=.12; mx.inputs[7].default_value=(.8,.9,1,1); nt.links.new(e.outputs[0],mx.inputs[6]); nt.links.new(mx.outputs[2],bgn.inputs[0]); bgn.inputs[1].default_value=.7
sun((-.62,-.35,.5),3.6,(1,.83,.6),.03); sc.view_settings.exposure=.15; done()
