"""お店の中と店主の梟と品物。python keeper.py -- 素材 出力 名前 サンプル 高さ
名前: room counter owl_n owl_b owl_h owl_q owl_t / i_saku i_snow i_ball i_fire i_lens i_rest i_owl"""
src=open('castle.py',encoding='utf8').read().split("r.resolution_y=RES\n")[0]; exec(compile(src,'castle.py','exec'))
from mathutils import Matrix
r.resolution_y=RES; r.resolution_x=RES
W=WHAT; K=W.split('_')[1] if '_' in W else ''
def ell(m,c,q,n=48,rot=None,cut=None):
    v=[];f=[];H_=n//2
    for i in range(H_+1):
        a=pi*i/H_
        for k in range(n): b=2*pi*k/n; v.append(Vector((q[0]*sin(a)*cos(b),q[1]*sin(a)*sin(b),q[2]*cos(a))))
    f=[(i*n+k,(i+1)*n+k,(i+1)*n+(k+1)%n,i*n+(k+1)%n) for i in range(H_) for k in range(n)]
    if cut: f=[t for t in f if cut(sum((v[j] for j in t),Vector())/4)]
    M_=rot or Matrix(); return obj('e',[tuple(M_@p+Vector(c)) for p in v],f,m,True)
def sss(n,c,rr=.6): 
    t=mat(n,c,rr); return t
F=[]   # 羽: (材質, 位置, 法線, 向き, 長さ, 幅)
def feathers():
    G_={}
    for m,p,n,d,L,w in F:
        n=n.normalized(); d=(d-n*d.dot(n)).normalized(); s=n.cross(d); V,Fc=G_.setdefault(m,([],[])); b=len(V)
        for t,ww,lift in((0,.35,0),(.3,.95,.1),(.65,1,.13),(.9,.62,.1),(1,.0,.06)):
            for u in(-1,0,1): V.append(tuple(p+d*L*t+s*u*w*ww*.5+n*(L*lift*.55+(0 if u else w*.16))))
        for i in range(4):
            for j in(0,1): q=b+i*3+j; Fc.append((q,q+1,q+4,q+3))
    for m,(V,Fc) in G_.items():
        o=obj('fe',V,Fc,mat(m),True)
def cover(c,q,step,L,w,pick,keep=lambda p:True,rot=None,jit=.12):
    M_=rot or Matrix(); a=.12
    while a<pi-.1:
        rr=max(q[0],q[1])*sin(a); n=max(6,int(2*pi*rr/step)); off=R.random()
        for k in range(n):
            b=2*pi*(k+off)/n; e=Vector((sin(a)*cos(b),sin(a)*sin(b),cos(a))); p=Vector((q[0]*e.x,q[1]*e.y,q[2]*e.z)); nn=Vector((e.x/q[0],e.y/q[1],e.z/q[2])).normalized(); dn=Vector((q[0]*cos(a)*cos(b),q[1]*cos(a)*sin(b),-q[2]*sin(a)))
            if not keep(p): continue
            j=1+R.uniform(-jit,jit); m=pick(p); 
            if m: F.append((m,M_@p+Vector(c),M_.to_3x3()@nn,M_.to_3x3()@(dn.normalized()+Vector((R.uniform(-.1,.1),0,0))),L*j,w*j))
        a+=step*.8/q[2]
def owl(K):
    for n,c,rr in(('fb0','5b3a22',.75),('fb1','74502f',.75),('fb2','93693f',.75),('fb3','3d2616',.75),('fc0','efdcb8',.8),('fc1','dcc193',.8),('fw','fbf1dc',.8),('fd','2a1910',.7)): mat(n,c,rr)
    tl={'n':0,'b':0,'h':-.05,'q':.2,'t':.03}[K]
    # 胴
    B=(1.0,.82,1.25); C=(0,0,1.15); ell(mat('fb0'),C,[x*.96 for x in B]); 
    cover(C,B,.11,.24,.15,lambda p:(R.choice(('fc0','fc0','fc1')) if (int(p.z*7)%2 or R.random()<.35) else R.choice(('fb2','fb1'))) if p.y<-.2 and abs(p.x)<.66 else R.choice(('fb0','fb1','fb1','fb2','fb3')),lambda p:p.y<.35)
    # 頭
    H0=Vector((0,-.1,2.45)); M_=Matrix.Rotation(tl,4,'Y')@Matrix.Rotation(-.05 if K=='h' else .03,4,'X'); hq=(1.0,.84,.82); T=lambda x,y,z:tuple(M_@Vector((x,y,z))+H0)
    ell(mat('fb0'),H0,[x*.95 for x in hq],rot=M_); cover(H0,hq,.085,.17,.11,lambda p:R.choice(('fb0','fb1','fb2','fb1','fb3')),lambda p:p.y<.4 and not any((p.x-s*.4)**2+(p.z+.02)**2<.13 for s in(-1,1) if p.y<0),M_)
    # 顔の羽の輪
    for s in(-1,1):
        cx,cz=s*.41,-.02
        for ring_,rad,L,w,ms in((0,.47,.17,.1,('fd','fb3')),(1,.40,.2,.09,('fc1','fb2')),(2,.32,.2,.08,('fc0','fw')),(3,.24,.18,.07,('fw','fw'))):
            n=int(2*pi*rad/.045)
            for k in range(n):
                a=2*pi*k/n+R.uniform(-.05,.05); x,z=cx+rad*cos(a)*.62,cz+rad*sin(a)*.62; yy=-hq[1]*math.sqrt(max(.02,1-(x/hq[0])**2-(z/hq[2])**2))-.03-ring_*.022
                F.append((R.choice(ms),Vector(T(x,yy,z)),M_.to_3x3()@Vector((x*.35,-1,z*.3)),M_.to_3x3()@Vector((cos(a),-.05,sin(a))),L*R.uniform(.85,1.1),w))
        # 目
        ex,ey,ez=cx*.98,-.80,cz; R_=.215
        ell(mat('eyer','1a0f08',.35),T(ex,ey+.03,ez),(R_*1.12,.12,R_*1.12))
        if K in('n','t','q'):
            ball=mat('iris','c25f06',.08); I=next(x for x in ball.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs; I['Coat Weight'].default_value=1; I['Coat Roughness'].default_value=.02; I['Emission Color'].default_value=lin('ff8a10'); I['Emission Strength'].default_value=.05
            ell(ball,T(ex,ey,ez),(R_,.17,R_)); pu=mat('pupil','040302',.04); dx,dz={'q':(.05,.07)}.get(K,(0,-.015)); ell(pu,T(ex+dx,ey-.118,ez+dz),(.118,.075,.118)); ell(mat('hi','ffffff',.2,0,'ffffff',3),T(ex+dx-.055,ey-.19,ez+dz+.06),(.027,.012,.027),16)
            lid={'q':.42 if s>0 else .72,'t':.86}.get(K,.8); ell(mat('lid','7a5430',.7),T(ex,ey-.005,ez),(R_*1.07,.185,R_*1.07),64,M_@Matrix.Rotation(-s*.16,4,'Y'),lambda p,lid=lid:p.z>R_*1.07*lid-.02)
        else:
            ell(mat('lid','7a5430',.7),T(ex,ey,ez),(R_*1.05,.165,R_*1.05)); sg=1 if K=='h' else -1
            tube(mat('lash','160c06',.6),[T(ex+R_*.86*u,ey-.165*math.sqrt(max(.05,1-(u*.86)**2-.02))-.012,ez+sg*(.11*(1-u*u)-.04)) for u in[-1+i/8 for i in range(17)]],[.012+.013*(1-abs(-1+i/8)) for i in range(17)])
        # 眼鏡
        tube(brass,[T(ex+.3*cos(2*pi*i/48),ey-.225+.02*abs(cos(2*pi*i/48)),ez+.3*sin(2*pi*i/48)) for i in range(49)],.017); tube(brass,[T(ex+s*.3,ey-.2,ez+.03),T(s*.86,-.55,.06),T(s*1.02,-.1,.1)],.013)
        # 耳羽
        for i in range(16): u=R.random(); F.append((R.choice(('fb0','fb3','fb1','fd')),Vector(T(s*(.42+.2*u),-.42+R.uniform(-.09,.05),.56-.08*u)),M_.to_3x3()@Vector((0,-1,.25)),M_.to_3x3()@Vector((s*(.55+.3*u),R.uniform(-.1,.1),1-.2*u)),.5-.14*abs(u-.5)*2,.12))
        # まゆの羽
        for i in range(12): u=i/11; F.append(('fw' if i%3 else 'fc0',Vector(T(s*(.1+.42*u),-.86+.12*u,.13+.18*u)),M_.to_3x3()@Vector((s*.2,-1,.3)),M_.to_3x3()@Vector((s*1,0,.55+(.25 if K=='h' else 0)-(.35 if K=='q' and s<0 else 0))),.24,.085))
    tube(brass,[T(-.12,-1.0,.03),T(0,-1.03,.075),T(.12,-1.0,.03)],.015)
    bk=mat('beak','3b3029',.25); op=.1 if K in('t','h') else 0
    tube(bk,[T(0,-.8,-.05),T(0,-1.0,-.1),T(0,-1.1,-.2),T(0,-1.1,-.31),T(0,-1.045,-.4)],[.1,.105,.085,.05,.012],16)
    if op: tube(mat('tong','8d2f2a',.5),[T(0,-.86,-.27),T(0,-.97,-.33)],[.07,.05],12)
    tube(bk,[T(0,-.8,-.22-op),T(0,-.95,-.29-op*1.2),T(0,-1.0,-.37-op*1.3)],[.08,.06,.015],14)
    # 首巻きと前掛け
    sc_=mat('scarf','8f1f1c',.85,bump=30)
    for q,z,t in((.93,1.86,.13),(.9,1.74,.12)): tube(sc_,[(q*cos(2*pi*i/60),-.04+q*.88*sin(2*pi*i/60),z+.03*sin(6*pi*i/60)) for i in range(61)],t,12)
    tube(sc_,[(.34,-.84,1.78),(.4,-.98,1.6),(.46,-.98,1.3),(.44,-.95,1.05)],[.1,.13,.15,.16],10)
    # 翼
    for s in(-1,1):
        up=K=='h'and s>0
        A_=[(s*.9,-.1,1.62),(s*1.2,-.32,1.2),(s*1.02,-.78,.78),(s*.66,-1.02,.66)] if not up else [(s*.9,-.1,1.6),(s*1.28,-.4,1.62),(s*1.5,-.6,2.0),(s*1.56,-.66,2.4)]
        if K=='q'and s>0: A_=[(s*.9,-.1,1.6),(s*1.22,-.5,1.2),(s*.85,-.98,1.35),(s*.42,-1.12,1.72)]
        P=[Vector(p) for p in A_]
        def bz(t): return P[0]*(1-t)**3+P[1]*3*t*(1-t)**2+P[2]*3*t*t*(1-t)+P[3]*t**3
        tube(mat('fb0'),[bz(i/12) for i in range(13)],[.3-.012*i for i in range(13)],14)
        for i in range(26):
            t=i/25; p=bz(t); d=(bz(min(1,t+.03))-bz(max(0,t-.03))).normalized()
            for k in range(12):
                a=2*pi*k/12+i*.3; u=d.orthogonal().normalized(); v=d.cross(u); n=u*cos(a)+v*sin(a); F.append((R.choice(('fb0','fb1','fb2','fb3')) if t<.75 else R.choice(('fb3','fb0','fd')),p+n*(.29-.13*t),n,d+Vector((0,0,-.25 if not up else 0)),.3+.1*t,.15))
        d=(P[3]-P[2]).normalized()
        for k in range(9): a=(k-4)*.15; sd=d.cross(Vector((0,-1,.2))).normalized(); F.append((('fb3','fd','fb0')[k%3],P[3]-d*.12+sd*a*.32,Vector((0,-1,.6)),d+sd*a,.5-.06*abs(a)*4,.15))
    feathers()
def mini(K):
    if K=='saku':
        lathe(mat('vase','23406b',.12),[(0,0),(.22,0),(.26,.05),(.36,.3),(.34,.52),(.16,.72),(.14,.86),(.19,.92),(.15,.92),(.1,.8)]); bk=mat('bark','3a261b',.9,bump=14)
        def br(p,d,L,w,k):
            P=[p]; 
            for i in range(6): d=(d+Vector((R.uniform(-.3,.3),R.uniform(-.2,.2),R.uniform(-.12,.2)))).normalized(); P.append(P[-1]+d*L/6)
            tube(bk,P,[w*(1-.1*i) for i in range(7)],7)
            for q in P[2 if k else 4:]:
                for _ in range(5 if k<2 else 7): tips.append(q+Vector((R.uniform(-.1,.1),R.uniform(-.1,.06),R.uniform(-.08,.1))))
            if k<2: [br(P[i],(d+Vector((R.choice((-1,1))*R.uniform(.6,1.1),R.uniform(-.4,.2),.3))).normalized(),L*.62,w*.55,k+1) for i in(2,3,5,6)]
        tips=[]; br(Vector((0,0,.8)),Vector((.18,0,1)),1.0,.045,0); br(Vector((0,0,.8)),Vector((-.6,0,1)),.8,.035,1); V={}
        for q in tips:
            n=Vector((R.uniform(-.7,.7),-1,R.uniform(-.5,.8))).normalized(); a=n.orthogonal().normalized(); b=n.cross(a); m=R.choice(('ffd9e6','fbb6cd','f590b0','ffe9f0')); v,f=V.setdefault(m,([],[])); o0=R.random()
            for k in range(5):
                an=2*pi*(k+o0)/5; d=a*cos(an)+b*sin(an); s=n.cross(d); z=len(v); v+=[tuple(q),tuple(q+d*.045+s*.03+n*.012),tuple(q+d*.082+s*.018+n*.02),tuple(q+d*.074+n*.02),tuple(q+d*.082-s*.018+n*.02),tuple(q+d*.045-s*.03+n*.012)]; f.append(tuple(range(z,z+6)))
        for m,(v,f) in V.items(): obj('fl',v,f,mat('p'+m,m,.6),False)
        return 2.95,1.3
    if K=='card':
        # 図書館の貸出カード: 本の山に立てかけたカード。開いた本の紋と、日付の欄
        for i,(c,w,h) in enumerate((('1d3a55',1.5,.2),('6e1a1c',1.36,.17),('1f4634',1.42,.15))):
            z=sum((.2,.17,.15)[:i]); o=box(mat('b'+c,c,.5,bump=18),-w/2,w/2,-.42,.42,z,z+h,.025); a=R.uniform(-.1,.1); o.rotation_euler=(0,0,a); o=box(mat('pg','e9dcbc',.85),-w/2+.03,w/2+.006,-.43,.4,z+.03,z+h-.03,0); o.rotation_euler=(0,0,a)
        P=lambda x0,x1,z0,z1,m,d=.0: C.append(box(m,x0,x1,-.022-d,.02,z0,z1,.012 if d==0 else .002)); C=[]; cm=mat('cream','f6ead0',.6); gr=mat('gre','1f5a44',.45); ink=mat('ink','6b5a45',.8); rd_=mat('stp','b3302a',.6)
        P(-.62,.62,0,1.5,cm); P(-.62,.62,1.06,1.5,gr,.004); [P(-.52,.52,z,z+.014,ink,.004) for z in(.2,.42,.64,.86)]; P(.05,.064,.2,.87,ink,.004); [P(x,x+.26,z,z+.05,rd_,.005) for x,z in((-.4,.7),(-.38,.49),(.2,.7))]
        for q in(-1,1):
            o=obj('pgs',[(0,-.03,1.17),(q*.17,-.05,1.2),(q*.32,-.03,1.17),(q*.32,-.03,1.38),(q*.17,-.05,1.41),(0,-.03,1.38)],[(0,1,4,5) if q>0 else (5,4,1,0),(1,2,3,4) if q>0 else (4,3,2,1)],gold); C.append(o)
        from mathutils import Matrix
        for o in C: o.matrix_world=Matrix.Translation((.06,-.56,.42))@Matrix.Rotation(-.12,4,'Y')@Matrix.Rotation(-.16,4,'X')@o.matrix_world
        return 2.35,.98
    if K=='inv':
        # 蒼炎の招待状: 紺の封筒、金の縁、梟の顔の青い封蝋、のぞく招待状
        nv=mat('nv','101c3c',.5,bump=22); nl=mat('nl','1a2b57',.5,bump=22); wx=mat('wx','1f6fe0',.22,0,'1a5fff',.5); pap=mat('pap','f4e8cb',.7); from mathutils import Matrix; C=[]
        C.append(box(pap,-.7,.7,-.01,.01,.35,1.42,.004)); C.append(box(gold,-.62,.62,-.016,.0,1.3,1.315,0)); [C.append(box(mat('bl2','2a62c8',.5),-.3+i*.22,-.16+i*.22,-.016,0,1.18,1.24,0)) for i in range(3)]
        C.append(box(nv,-.86,.86,-.05,.05,0,1.1,.02)); C.append(obj('flap',[(-.85,-.062,1.09),(.85,-.062,1.09),(0,-.085,.42),(-.85,-.05,1.09),(.85,-.05,1.09),(0,-.05,.42)],[(0,2,1),(0,3,5,2),(2,5,4,1)],nl))
        C.append(tube(gold,[(-.85,-.066,1.085),(0,-.09,.42),(.85,-.066,1.085)],.011,8)); C.append(tube(gold,[(-.85,-.052,.012),(.85,-.052,.012),(.85,-.052,1.09),(-.85,-.052,1.09),(-.85,-.052,.012)],.011,8))
        o=lathe(wx,[(.25,0),(.24,.035),(.2,.05),(.19,.036),(0,.036)],40); o.rotation_euler=(pi/2,0,0); o.location=(0,-.085,.5); C.append(o)
        for q in(-1,1): C.append(ell(gold,(q*.066,-.126,.53),(.055,.018,.055),24)); C.append(ell(mat('pu','04102a',.1),(q*.066,-.142,.53),(.026,.012,.026),16)); C.append(tube(gold,[(q*.03,-.124,.585),(q*.1,-.124,.605),(q*.135,-.122,.655)],[.012,.016,.003],8))
        C.append(tube(gold,[(0,-.13,.51),(0,-.14,.455)],[.018,.002],8)); 
        bpy.context.view_layer.update()
        for o in C: o.matrix_world=Matrix.Rotation(-.1,4,'Y')@Matrix.Rotation(-.12,4,'X')@o.matrix_world
        bl=mat('blu','2f8fff',.4,0,'1673ff',1.6)
        point((0,-.7,.2),10,(.2,.55,1)); return 2.05,.74
    if K in('tree0','tree1'):
        # 街に植える桜。tree0 はつぼみ、tree1 は満開。見下ろした向き
        bk=mat('bark','3a261b',.9,bump=14); tips=[]
        def br(p,d,L,w,k):
            P=[p]
            for i in range(5): d=(d+Vector((R.uniform(-.25,.25),R.uniform(-.25,.25),R.uniform(-.05,.15)))).normalized(); P.append(P[-1]+d*L/5)
            tube(bk,P,[w*(1-.12*i) for i in range(6)],6); tips.extend(P[3:] if k else P[5:])
            if k<3:
                for i in(3,4,5): a=R.uniform(0,6.28); br(P[i],(d*.6+Vector((cos(a),sin(a),.25))).normalized(),L*.62,w*.5,k+1)
        br(Vector((0,0,0)),Vector((0,0,1)),.8,.075,0); V={}
        for q in tips:
            for _ in range(16 if K=='tree1' else 3):
                c=q+Vector((R.gauss(0,.1),R.gauss(0,.1),R.gauss(0,.08))); n=Vector((R.uniform(-1,1),R.uniform(-1,.3),R.uniform(-.2,1))).normalized(); a=n.orthogonal().normalized(); b=n.cross(a); m=R.choice(('ffe1ec','fcc0d4','f79fbd','ffeef4') if K=='tree1' else('b9647c','8fa06a','a8788a')); q_=.05 if K=='tree1' else .022; v,f=V.setdefault(m,([],[])); z=len(v); v+=[tuple(c+a*q_*cos(2*pi*k/5)+b*q_*sin(2*pi*k/5)) for k in range(5)]; f.append(tuple(range(z,z+5)))
        for m,(v,f) in V.items(): obj('fl',v,f,mat('p'+m,m,.7),False)
        return 2.3,.95
    if K=='snow':
        lathe(mat('base','4a2a18',.35,bump=8),[(0,0),(.62,0),(.64,.06),(.56,.12),(.56,.3),(.6,.36),(.5,.4),(0,.4)]); lathe(gold,[(.565,.18),(.585,.2),(.585,.26),(.565,.28)])
        ell(mat('snw','f4f8ff',.8),(0,0,.47),(.5,.5,.16)); gl=mat('glas','ffffff',.0); q=next(x for x in gl.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs; q['Transmission Weight'].default_value=1; q['IOR'].default_value=1.12; ell(gl,(0,0,.98),(.66,.66,.66),64)
        box(plas,-.17,.17,-.13,.13,.55,.82,.01); obj('rf',[(-.23,-.2,.79),(.23,-.2,.79),(.23,0,1.02),(-.23,0,1.02),(-.23,.2,.79),(.23,.2,.79)],[(0,1,2,3),(3,2,5,4)],mat('snw')); box(fire,-.05,.05,-.14,-.13,.6,.72,0)
        for x,y,h in((-.32,.05,.42),(.33,-.02,.5),(.2,.25,.4)): [lathe(mat('fir','1f4a33',.8),[(.15-.035*k,.55+h*k*.24),(.0,.55+h*(k*.24+.42))],12).__setattr__('location',(x,y,0)) for k in range(3)]
        for _ in range(110): 
            p=Vector((R.uniform(-.58,.58),R.uniform(-.58,.3),R.uniform(-.3,.58)))
            if p.length<.6: ell(mat('snw'),p+Vector((0,0,.98)),(.012,)*3,6)
        return 1.95,.82
    if K=='ball':
        cs=('b8322e','f1e3c0','b8322e','f1e3c0','23507f','f1e3c0'); n=72; prof=[(.17,.72),(.32,.9),(.55,1.15),(.68,1.45),(.66,1.75),(.48,2.0),(.22,2.13),(0,2.16)]
        for j in range(12):
            v=[];f=[]
            for i,(q,z) in enumerate(prof):
                for k in range(7): a=2*pi*(j+k/6)/12; b=1+.035*sin(pi*k/6); v.append((q*b*cos(a),q*b*sin(a),z))
            f=[(i*7+k,i*7+k+1,(i+1)*7+k+1,(i+1)*7+k) for i in range(len(prof)-1) for k in range(6)]; o=obj('g',v,f,mat('b'+cs[j%6],cs[j%6],.5),True); s=o.modifiers.new('s','SUBSURF'); s.render_levels=2
        bs=mat('bsk','8a5a2c',.8,bump=40); box(bs,-.16,.16,-.16,.16,.08,.34,.03); tube(gold,[(.17*(1 if i in(0,3,4) else -1),.17*(1 if i in(0,1,4) else -1),.35) for i in range(5)],.018); [rod(bs,(sx*.15,sy*.15,.34),(sx*.13,sy*.13,.76),.008) for sx in(-1,1) for sy in(-1,1)]
        return 2.5,1.12
    if K=='fire':
        for x,y,q,c in((-.36,0,.4,'8c2320'),(.4,-.1,.32,'274b7d'),(.08,-.42,.22,'c08a2c')):
            ell(mat('sh'+c,c,.7,bump=20),(x,y,q),(q,q,q)); [tube(mat('tape','d9c49a',.8),[(x+q*1.012*cos(2*pi*i/60)*(cos(a)),y+q*1.012*cos(2*pi*i/60)*sin(a),q+q*1.012*sin(2*pi*i/60)) for i in range(61)],.022,6) for a in(0,1.05,2.1)]; tube(mat('tape'),[(x+q*1.012*cos(2*pi*i/60),y+q*1.012*sin(2*pi*i/60),q) for i in range(61)],.022,6); tube(mat('fuse','c9b48c',.9),[(x,y,q*2),(x+.03,y,q*2+.12),(x+.1,y,q*2+.2)],.02)
        lathe(mat('tub','1d1a19',.35,.6),[(.17,0),(.19,0),(.19,1.25),(.2,1.28),(.17,1.28),(.16,.3)]).location=(.02,.45,0); [lathe(gold,[(.195,z),(.205,z+.02),(.205,z+.06),(.195,z+.08)]).__setattr__('location',(.02,.45,0)) for z in(.1,.6,1.1)]
        return 1.75,.66
    if K=='lens':
        gl=mat('glas','dff0ff',.0); q=next(x for x in gl.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs; q['Transmission Weight'].default_value=.93; q['IOR'].default_value=1.2
        ell(gl,(0,0,1.25),(.5,.07,.5),64); tube(brass,[(.53*cos(2*pi*i/72),0,1.25+.53*sin(2*pi*i/72)) for i in range(73)],.06,16); d=Vector((.62,0,-.78)).normalized(); p=Vector((0,0,1.25))
        tube(brass,[p+d*.56,p+d*.74],[.065,.055],16); tube(mat('hnd','4a1d14',.25,bump=6),[p+d*(.74+.1*i) for i in range(8)],[.06,.075,.085,.088,.088,.085,.08,.05],20); tube(brass,[p+d*1.42,p+d*1.5],[.07,.03],16)
        return 2.4,.98
    if K=='rest':
        le=mat('lea','6b2b1c',.45,bump=22); box(le,-.62,.62,-.09,.09,0,.86,.05); box(le,-.64,.64,-.14,-.07,.42,.9,.04); tube(mat('st','d8b070',.7),[(-.58,-.146,.86),(-.58,-.146,.47),(.58,-.146,.47),(.58,-.146,.86)],.008,6); lathe(gold,[(.085,0),(.08,.03),(0,.05)],24).__setattr__('rotation_euler',(pi/2,0,0)); bpy.data.objects[-1]
        for o in bpy.data.objects:
            if o.name.startswith('l') and o.type=='MESH' and o.data.materials and o.data.materials[0].name=='gold': o.location=(0,-.14,.56)
        for i,(x,a) in enumerate(((-.3,.09),(-.05,.02),(.2,-.05),(.36,-.13))): o=box(mat('tk','f2e4bf',.8),-.24,.24,-.05+i*.03,-.045+i*.03,.3,1.22+.03*i,.003); o.location=(x*.7,0,0); o.rotation_euler=(0,a,0); o=box(mat('tr','a8332a',.7),-.2,.2,-.052+i*.03,-.046+i*.03,1.06+.03*i,1.1+.03*i,0); o.location=(x*.7,0,0); o.rotation_euler=(0,a,0)
        return 1.6,.62
    if K=='owl':
        st=mat('jade','16262f',.22,.7,bump=8); bl=mat('blu','2f8fff',.4,0,'1673ff',1.5); lathe(mat('ped','2a2422',.3,.3),[(0,0),(.5,0),(.5,.08),(.42,.14),(.42,.2),(0,.2)]); ell(st,(0,0,.66),(.4,.34,.5)); ell(st,(0,-.03,1.22),(.4,.35,.33))
        for s in(-1,1): ell(st,(s*.36,-.02,.66),(.12,.26,.42)); tube(st,[(s*.24,-.05,1.42),(s*.33,-.06,1.6),(s*.36,-.05,1.78)],[.1,.06,.01]); ell(brass,(s*.16,-.31,1.25),(.13,.06,.13)); ell(bl,(s*.16,-.35,1.25),(.09,.05,.09)); ell(mat('pupil','020406',.05),(s*.16,-.392,1.25),(.035,.02,.05))
        tube(brass,[(0,-.33,1.18),(0,-.43,1.12),(0,-.41,1.03)],[.05,.04,.006]); 
        for i in range(5):
            for k in range(5-(i%2)): ell(brass,((k-(4-(i%2))/2)*.12,-.33+.02*abs(k-2),.92-i*.13),(.05,.02,.07),16)
        for i in range(11):
            a=2*pi*i/11; h=R.uniform(.5,1.0); x,y=.52*cos(a),.38*sin(a)+.1; tube(bl,[(x,y,.12),(x*1.12,y,.12+h*.35),(x*.98+.04,y,.12+h*.7),(x*1.08,y,.12+h)],[.05,.075,.045,.004],10)
        point((0,-.9,.5),26,(.2,.55,1)); return 2.05,.92
if W.startswith('owl_'):
    owl(K); r.resolution_x=int(RES*1.16); cam.type='ORTHO'; cam.sensor_fit='VERTICAL'; cam.ortho_scale=3.45; co.location=(0,-9,2.0); co.rotation_euler=(pi/2,0,0)
    area((-3.2,-4,4.6),(0,0,1.9),1.6,1.6,330,(1,.8,.56)); area((3.4,-3.2,2.2),(0,0,1.7),1.4,2.4,130,(1,.56,.28)); area((0,3.5,4.2),(0,0,2.2),3,1.4,300,(1,.7,.42)); area((0,-6,1),(0,0,1.8),3,2,60,(.8,.85,1)); bg[0].default_value=(1,.75,.5,1); bg[1].default_value=.16
elif W.startswith('i_'):
    sz,cz=mini(K); cam.type='ORTHO'; cam.sensor_fit='VERTICAL'; cam.ortho_scale=sz; co.location=(0,-9,cz+(5.2 if 'tree' in K else 1.7)); co.rotation_euler=(Vector((0,-9,cz+(5.2 if 'tree' in K else 1.7)))-Vector((0,0,cz))).to_track_quat('Z','Y').to_euler()
    area((-3,-3.5,4),(0,0,cz),1.8,1.8,230,(1,.84,.64)); area((3.2,-3,1.6),(0,0,cz),1,2.4,90,(1,.6,.34)); area((1,3.5,3.5),(0,0,cz),3,1.4,150,(.8,.85,1)); area((0,-6,1),(0,0,cz),3,2,40,(1,1,1)); bg[0].default_value=(1,.85,.7,1); bg[1].default_value=.28
else:
    cam.type='PERSP'; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; cam.lens=36*9/4.4; co.location=(0,-9,2.35); co.rotation_euler=(pi/2,0,0); r.resolution_x=int(RES*2.6); wd=mat('wd',tex='weathered_brown_planks',sc_=.7,dark='8a5533'); wl=mat('wl',tex='weathered_brown_planks',sc_=.45,dark='5a3520')
    cam.shift_y=-.24 if W=='counter' else -.02
    if W=='counter':
        box(wd,-8,8,-2.3,-.95,.42,.56,.04); box(mat('edge','4a2413',.3,bump=6),-8,8,-2.36,-2.26,.38,.58,.03); box(wl,-8,8,-2.1,-1.1,-1.5,.42,.0); [box(wd,-6.4+i*1.6-.05,-6.4+i*1.6+.05,-2.16,-2.08,-1.5,.38,.02) for i in range(9)]
        o=lathe(gold,[(.17,.56),(.19,.58),(.05,.6),(.03,.66),(.03,.68)]); o.location=(1.62,-1.6,0); o=lathe(brass,[(.15,.6),(.145,.68),(.09,.75),(.03,.78),(.03,.82),(0,.83)]); o.location=(1.62,-1.6,0)
        for i,(w,h) in enumerate(((.5,.09),(.46,.08),(.42,.1))): z=.56+sum((.09,.08,.1)[:i]); box(mat('bk%d'%i,('5a1d1a','1d3a55','2f4a2c')[i],.55),-2.2,-2.2+w,-1.75,-1.35,z,z+h,.012); box(mat('pg','e7d9b8',.8),-2.19,-2.2+w+.004,-1.756,-1.36,z+.014,z+h-.014,0)
        [lathe(gold,[(0,0),(.085,0),(.088,.012),(.085,.022),(0,.022)],28).__setattr__('location',(-1.45+R.uniform(-.012,.012),-1.7,.56+.023*k)) for k in range(7)]; [lathe(gold,[(0,0),(.085,0),(.088,.012),(.085,.022),(0,.022)],28).__setattr__('location',(x,-1.85,.56)) for x in(-1.62,-1.2)]
        area((-2.5,-4.5,4),(0,-1.6,.3),5,2,620,(1,.78,.5)); area((3,-5,2.5),(0,-1.6,.4),2,2,90,(1,.6,.32)); bg[0].default_value=(1,.7,.45,1); bg[1].default_value=.08
    else:
        r.film_transparent=False; box(wl,-9,9,2.2,2.4,-1.5,6,0); [box(wd,-9+i*.62,-9+i*.62+.6,2.12,2.2,-1.5,6,.012) for i in range(30)]
        cols=('6e1a1c','1c3454','1f4634','8a5a22','3a2748','b7a684','20484c'); liq=('2f8f5a','a3302a','2f62a8','b9822a','7a3f96')
        def jar(x,z,y):
            c=R.choice(liq); h=R.uniform(.22,.36); q=R.uniform(.09,.13); o=lathe(mat('lq'+c,c,.06,0,c,.35),[(0,0),(q,0),(q*1.02,h*.5),(q*.8,h*.72),(q*.36,h*.84),(q*.36,h)],24); o.location=(x,y,z); o=lathe(mat('crk','9a7046',.9),[(q*.38,h),(q*.42,h+.05),(0,h+.05)],16); o.location=(x,y,z)
        for s in(-1,1):
            for cx,cw in((s*2.25,1.55),(s*4.0,1.55),(s*5.75,1.55)):
                x0,x1=cx-cw/2,cx+cw/2; [box(wd,a-.05,a+.05,1.5,2.15,-1.5,4.55,.015) for a in(x0,x1)]
                for z in(.4,1.15,1.95,2.75,3.55,4.4):
                    box(wd,x0,x1,1.42,2.15,z-.05,z,.012); u=x0+.12
                    if z>4: continue
                    while u<x1-.15:
                        t=R.random()
                        if t<.42:
                            for _ in range(R.randint(2,5)):
                                w=R.uniform(.05,.1); h=R.uniform(.38,.58)
                                if u+w>x1-.1: break
                                c=R.choice(cols); box(mat('c'+c,c,.55,bump=20),u,u+w-.005,1.55,2.0,z,z+h,.01); [box(gold,u-.001,u+w-.004,1.546,1.6,z+h*e,z+h*e+.014,0) for e in(.14,.8)]; u+=w
                        elif t<.75: jar(u+.12,z,1.75); u+=.29
                        elif t<.88: c=R.choice(cols); box(mat('c'+c,c,.55,bump=20),u,u+.34,1.55,2.0,z,z+.24,.02); box(gold,u+.15,u+.19,1.54,1.56,z,z+.24,0); u+=.42
                        else: ell(brass,(u+.14,1.75,z+.18),(.13,.13,.13)); lathe(brass,[(0,0),(.09,0),(.03,.05),(.03,.06)],20).location=(u+.14,1.75,z); u+=.36
        # 奥の丸窓と、垂れ下がる灯り
        nt_=mat('nt','16284f',.5,0,'2a4c8f',.5); ell(nt_,(0,2.1,3.1),(.95,.03,.95)); tube(wd,[(1.0*cos(2*pi*i/64),2.05,3.1+1.0*sin(2*pi*i/64)) for i in range(65)],.09,12); [box(wd,-.04,.04,2.0,2.1,2.1,4.1,.01),box(wd,-1,1,2.0,2.1,3.06,3.14,.01)]
        for z in(4.55,): box(wl,-9,9,-1.5,2.2,z,z+.3,.03)
        for x in(-1.45,1.45,-4.6,4.6): rod(iron,(x,.4,4.5),(x,.4,3.98),.015); lathe(brass,[(.05,3.98),(.22,3.86),(.24,3.82),(.05,3.92)],32).location=(x,.4,0); ell(mat('blb','ffd9a0',.4,0,'ffb050',9),(x,.4,3.78),(.09,.09,.11)); point((x,.1,3.6),95,(1,.62,.3),.12)
        area((0,-3,4.2),(0,2,2),9,1,420,(1,.72,.45)); bg[0].default_value=(1,.6,.35,1); bg[1].default_value=.05; sc.view_settings.exposure=1.0
r.filepath=f'{OUT}/{W}.png'; bpy.ops.render.render(write_still=True)
