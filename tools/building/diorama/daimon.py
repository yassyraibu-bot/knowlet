# 大昔の人たちが作った、街を囲む巨大な水門と壁。hd.py と kodougu.py の中で exec して使う（box、tube、add、T などを借りる）
# 座標: x=壁にそう向き y=外（海）の向き z=上。正面は -y。門の口の幅6、高さ12、塔の高さ約22 を、行列 M で置く
class Dai:
    def __init__(s,sc=1.,light=0,moss=16,far=0):
        s.st=T(bricks(['c4b798','b5a88a','d0c4a6'],'857a62',64,64,16,8,moss),'da',sc); s.dk=T(bricks(['8f876f','827a64','9c947c'],'575140',64,64,16,8,moss+10),'db',sc); s.tp=T(noisy(['cfc4a8','c0b498','dacfb4'],64,64,cl=2),'dc',sc)
        s.br=T(noisy(['3f7f78','4b8f84','367068','5a9c8c'],64,64,cl=3),'dd',sc*.8,.55); s.bd=mat('28524e',0,.6,.3); s.go=mat('d9b050',.10,.34,.75); s.sh=mat('4a473e'); s.li=mat('ffd890',light or 6); s.gl=mat('8fe8e0',light*.8 or 1.6)
    def P(s,M,p): return M@Vector(p)
    def bx(s,M,m,c,z,top=None):
        """下の面が z の大きさ、上の面が top 倍の箱。c=下の面の中心"""
        t=top or (1,1); V=[M@Vector((c[0]+x*z[0]/2*(t[0] if k else 1),c[1]+y*z[1]/2*(t[1] if k else 1),c[2]+(z[2] if k else 0))) for x in(-1,1) for y in(-1,1) for k in(0,1)]; return add(V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,False)
    def tu(s,M,m,P,r,n=10):
        k=M.to_scale()[0]; return tube(m,[M@Vector(p) for p in P],[q*k for q in r] if hasattr(r,'__len__') else r*k,n)
    def rg(s,M,m,c,r,t,n=48,a0=0,a1=2*pi): return s.tu(M,m,[(c[0]+r*cos(a0+(a1-a0)*i/n),c[1],c[2]+r*sin(a0+(a1-a0)*i/n)) for i in range(n+1)],t,8)
    def ds(s,M,m,c,r,d=.2,n=40):
        V=[M@Vector((c[0]+r*cos(2*pi*i/n),c[1]+q,c[2]+r*sin(2*pi*i/n))) for q in(0,d) for i in range(n)]; return add(V,[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,False)
    def tk(s,M,m,c,r,t):
        """三つの渦"""
        for k in range(3): a=pi/2+k*2*pi/3; s.tu(M,m,[(c[0]+.5*r*cos(a)+.42*r*(1-q*.9)*cos(a+pi+q*9),c[1],c[2]+.5*r*sin(a)+.42*r*(1-q*.9)*sin(a+pi+q*9)) for q in[i/36 for i in range(37)]],t,6)
    def gate(s,M,op=0,detail=1):
        """op=0 下りている 1 いちばん上"""
        for e in(-1,1):
            X=e*5.4
            s.bx(M,s.dk,(X,0,-2),(5.2,5.6,4.2),(.94,.94)); s.bx(M,s.st,(X,0,2.2),(4.6,4.9,13),(.84,.84)); s.bx(M,s.tp,(X,0,15.2),(4.5,4.8,.7)); s.bx(M,s.st,(X,0,15.9),(3.5,3.8,3.6),(.86,.86)); s.bx(M,s.tp,(X,0,19.5),(3.5,3.8,.5)); s.bx(M,s.br,(X,0,20.0),(2.7,2.9,1.7),(.3,.3)); s.rg(M,s.go,(X,0,22.6),.95,.16,32); s.ds(M,s.li,(X,-.1,22.6),.42,.2,20)
            s.bx(M,s.go,(X,0,6.0),(4.56,4.86,.3)); s.bx(M,s.go,(X,0,14.6),(3.98,4.24,.25))
            s.bx(M,s.sh,(X,-2.3,7.0),(1.5,.35,4.4)); s.ds(M,s.sh,(X,-2.3,11.4),.75,.35,24); [s.bx(M,s.li,(X,-2.52,7.3+q*1.35),(.34,.06,.8)) for q in range(3)] # 灯りのともる縦長の窓
            s.rg(M,s.go,(X,-2.05,17.7),1.05,.1,32); s.tk(M,s.go,(X,-2.08,17.7),.9,.08)
            for q in(-1,1): s.bx(M,s.dk,(X+q*1.9,-2.35,-2),(.7,.9,9.5),(.7,.5))
        # 上の橋。口の上は丸い
        s.bx(M,s.st,(0,.4,13.2),(7.4,3.6,3.0)); s.bx(M,s.tp,(0,.4,16.2),(7.4,4.0,.5)); n=16; V=[]
        for y in(-1.45,2.2):
            for i in range(n+1): a=pi*i/n; V+=[(3.25*cos(a),y,10.2+2.9*sin(a)),(3.25*cos(a),y,13.3)]
        k=2*(n+1); add([M@Vector(v) for v in V],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]+[(k+2*i+2,k+2*i+3,k+2*i+1,k+2*i) for i in range(n)]+[(2*i,2*i+2,k+2*i+2,k+2*i) for i in range(n)],s.st,False)
        s.rg(M,s.go,(0,-1.5,10.2),3.12,.13,32,0,pi)
        # 大きな輪（歯車）
        c=(0,-1.9,15.0); s.ds(M,s.bd,(0,-1.75,15.0),2.0,.2); s.rg(M,s.go,c,2.25,.2,56); s.rg(M,s.go,c,1.0,.1,32); s.tk(M,s.go,c,.95,.1)
        for i in range(12): a=i*pi/6; s.tu(M,s.go,[(2.3*cos(a),-1.9,15+2.3*sin(a)),(2.72*cos(a),-1.9,15+2.72*sin(a))],.17,6)
        for i in range(6): a=i*pi/3; s.tu(M,s.go,[(1.0*cos(a),-1.9,15+1.0*sin(a)),(2.2*cos(a),-1.9,15+2.2*sin(a))],.09,6)
        # 一枚の大きな板。渦の浮き彫り
        z=op*9.6-(.6 if op else 3); s.bx(M,s.br,(0,.5,z),(6.5,.7,16 if op<.3 else 13.2-z-.2)); H=min(16,13.0-z)
        for i in range(int(H/2.6)+1):
            if z+.1+i*2.6<12.6: s.bx(M,s.bd,(0,.1,z+.1+i*2.6),(6.5,.22,.28))
        for x in(-2.2,2.2): s.bx(M,s.bd,(x,.1,z),(.28,.2,max(.5,H-.5)))
        if op<.3: s.rg(M,s.go,(0,.0,5.6),1.75,.16,40); s.tk(M,s.go,(0,-.05,5.6),1.55,.14); [s.rg(M,s.go,(x,.0,q-.6),.5,.08,20) for x in(-1.2,1.2) for q in(2.0,10.4)]
    def wall(s,F,a0,a1,n,h,t=1.,k=1.,lamp=6,tiers=1):
        """輪になった壁。F(a)=(位置,外向きの単位ベクトル) h=高さ t=厚み k=飾りの大きさ inner=こちらを向く側"""
        L=[a0+(a1-a0)*i/n for i in range(n+1)]; sec=[(1.25,-3),(.8,h*.9),(1.15,h*.9),(1.15,h),(-1.15,h),(-1.15,h*.9),(-.8,h*.9),(-1.25,-3)]
        V=[];q=len(sec)
        for a in L: p,e=F(a); V+=[p+e*(x*t)+Vector((0,0,z)) for x,z in sec]
        f=lambda J:[(i*q+j,i*q+(j+1)%q,(i+1)*q+(j+1)%q,(i+1)*q+j) for i in range(n) for j in J]; add(V,f([0,6,7]),s.st,False); add(V,f([1,2,3,4,5]),s.tp,False); add(V[:q]+V[-q:],[tuple(range(q)),tuple(range(q,2*q))[::-1]],s.st,False)
        for j,z,r,m in((0,h*.34,.09,s.tp),(0,h*.8,.07,s.go)):
            for sd in(-1,1): tube(m,[F(a)[0]+F(a)[1]*(sd*t*(1.25-.45*z/(h*.9)+.02))+Vector((0,0,z)) for a in L],r*k*1.6,6)
        p0,_=F(a0); p1,_=F(a1); ln=sum((F(L[i+1])[0]-F(L[i])[0]).length for i in range(n)); B=max(2,int(ln/(5.2*k)))
        for i in range(B+1):
            a=a0+(a1-a0)*i/B; p,e=F(a); u=Vector((-e.y,e.x,0)); M=Matrix.Translation(p)@Matrix(((u.x,e.x,0,0),(u.y,e.y,0,0),(0,0,1,0),(0,0,0,1)))
            for sd in(-1,1): s.bx(M,s.st,(0,sd*t*1.25,-3),(1.0*k,1.1*t,h*.78+3),(.8,.35)) # 控えの柱
            s.bx(M,s.tp,(0,0,h),(1.3*k,2.6*t,.5*k))
            if lamp and i%lamp==0: s.bx(M,s.tp,(0,0,h+.5*k),(.9*k,.9*k,1.1*k),(.7,.7)); ell(s.li,M@Vector((0,0,h+2.0*k)),.42*k,None,12)
            if i<B: # 柱の間の、くぼんだ弓形の窓。段を重ねるほど、大きな壁に見える
                a=a0+(a1-a0)*(i+.5)/B; p,e=F(a); u=Vector((-e.y,e.x,0))
                for sd in(-1,1):
                    for ti in range(tiers):
                        w=1.25*k; zb=h*(.40 if tiers==1 else .08+ti*.72/tiers); zt=h*(.74 if tiers==1 else .08+(ti+.78)*.72/tiers)-w*.5; g=lambda x,z:p+u*x+e*(sd*t*(1.25-.45*z/(h*.9)+.03))+Vector((0,0,z)); Q=[g(-w,zb),g(w,zb)]+[g(w*cos(b),zt+w*.9*sin(b)) for b in[pi*j/10 for j in range(11)]]; add(Q,[tuple(range(len(Q)))],s.sh,False)
