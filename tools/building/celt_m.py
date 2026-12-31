"""名所の外観。celt.py から読み込む。名所は48m四方、遊技場は72m四方"""
def mg(water=False):
    grnd() if not water else box('sea',-24,24,-24,24,-.3,.1)
def rnd(m,x,y,z0,z1,r0,r1,n=28,j=.07,top='turf'):
    """でこぼこの岩の台"""
    o=[1+R.uniform(-j,j) for _ in range(n)]; p=[1+R.uniform(-j,j) for _ in range(n)]; Z=(z0+z1)/2; f=lambda i,q,r,z:(x+r*q[i%n]*cos(2*pi*i/n),y+r*q[i%n]*sin(2*pi*i/n),z)
    for i in range(n): face(m,[f(i,o,r0,z0),f(i+1,o,r0,z0),f(i+1,p,(r0*.6+r1*.4),Z),f(i,p,(r0*.6+r1*.4),Z)]); face(m,[f(i,p,(r0*.6+r1*.4),Z),f(i+1,p,(r0*.6+r1*.4),Z),f(i+1,o,r1,z1),f(i,o,r1,z1)])
    face(top,[f(i,o,r1+.02,z1) for i in range(n)])
def mix(k=1):
    """区画のすみの、木とヒースとランタン"""
    for a,b in((-1,-1),(1,-1),(1,1)): lantern(a*20.4,b*20.4,.15,5,500)
    for a,b in((-18.5,17),(17.5,18),(18.5,-2),(-18.5,-3)): oak(a+R.uniform(-1,1),b+R.uniform(-1,1),8.5*k,3.3*k,.15,2600)
    for _ in range(16): u,v=R.uniform(-20,20),R.uniform(17.5,20.5)*R.choice((-1,-1,1)); x,y=(u,v) if R.random()<.5 else (-v,u); heath(x,y,R.uniform(.9,1.5),260,k=R.choice(('he','he','gorse')))
def m1(F):
    """泉。渦を彫った立石の輪"""
    mg(); mix(); rev('cob',0,0,[(16,.12),(16,.22),(0,.22)],48); rev('rub',0,0,[(9.6,.2),(9.6,1.5),(8.4,1.5),(8.4,.6)],48); rev('ash',0,0,[(9.8,1.5),(9.8,1.85),(8.2,1.85),(8.2,1.5)],48); rev('loch',0,0,[(8.4,1.35),(0,1.35)],48)
    rnd('rock',0,0,.8,3,4.2,2.8,18,.12); rnd('rock',0,0,3,4.6,2.7,1.5,14,.12,'rock'); slab_(0,0,11.5,3.4,CAM,True,4)
    for i in range(12): a=2*pi*i/12+.26; arcjet(2.2*cos(a),2.2*sin(a),7.2*cos(a),7.2*sin(a),1.4,1.9,340)
    jet(0,0,3,2.4,2.6,1500)
    for i in range(10):
        a=2*pi*(i+.5)/10; h=6.4 if sin(a)-cos(a)>-.2 else 4.6; slab_(13.4*cos(a),13.4*sin(a),h+R.uniform(-.6,.6),2.3,a+pi if h>5 else CAM,True)
    [slab_(13.4*cos(a),13.4*sin(a),1.4,1.4,CAM) for a in(-.5,-1.1)]; path(-1.5,1.5,-21,-15.5); path(15.5,21,-1.5,1.5); [spot(8*cos(a),8*sin(a),3,700,(.45,.85,1)) for a in(-2.4,-1.5,-.8,0,.8)]; spot(6,-6,9,900,(1,.7,.35))
def m2(F):
    """時計塔"""
    mg(); mix(); rnd('rock',0,0,.1,1.4,14.5,13,30,.05); z=1.3; w=6; Y,X=hall(-w,w,-w,w,z,34)
    for P in(Y,X):
        for u in(.4,11.6): hexa('rub',P,u-1,u+1,z,24,0,1.1); hexa('rub',P,u-.8,u+.8,24,33,0,.6); face('ash',[P(u-1.05,24,1.15),P(u+1.05,24,1.15),P(u+1.05,25.4,.5),P(u-1.05,25.4,.5)])
        for h in(11.5,20.6): hexa('ash',P,-.2,12.2,h,h+.5,0,.4)
        arch(P,6,13,3,6.6,'stain',mull=2,bars=5,t=.35,n=.3); [arch(P,u,6.8,1.1,2.8,mull=1,bars=2) for u in(3.4,8.6)]; knot(P,1.4,10.6,21.4,1.1)
        c=(6,28); r=4.3; face('oldg',[P(c[0]+(r+.45)*cos(i*pi/24),c[1]+(r+.45)*sin(i*pi/24),.25) for i in range(48)]); face('clk',[P(c[0]+r*cos(i*pi/24),c[1]+r*sin(i*pi/24),.4) for i in range(48)]); spiral(lambda u,v,n:P(u,v,n+.4),*c,1.5,'oldg',.08)
        for i in range(12): g=i*pi/6; a,b=cos(g),sin(g); d=.17 if i%3 else .3; face('iron',[P(c[0]+a*p-b*e,c[1]+b*p+a*e,.46) for p,e in((3,-d),(3.9,-d),(3.9,d),(3,d))])
        for g,l,d in((pi/2+pi/3,2.4,.3),(pi/2-pi/3,3.5,.2)): a,b=cos(g),sin(g); face('iron',[P(c[0]+a*p-b*e,c[1]+b*p+a*e,.58) for p,e in((-.5,-d),(l,-d*.4),(l,d*.4),(-.5,d))])
    archdoor(Y,6,z,2.6,4.6,True); T=34; box('ash',-w-.6,w+.6,-w-.6,w+.6,T-.5,T+.2); cren(-w-.6,w+.6,-w-.6,w+.6,T+.2)
    for x in(-1,1):
        for y in(-1,1): tower(x*(w+.2),y*(w+.2),1.5,T-3,T+4.4,5,wins=((CAM,T+1.4,.7,1.7),),n=24)
    q=4.9; Y2,X2=hall(-q,q,-q,q,T,T+5.4); [arch(P,u,T+1.2,1.7,3.6,'glow',mull=1,bars=0) for P in(Y2,X2) for u in(2.3,4.9,7.5)]; o=q*1.18*math.sqrt(2); rev('slate',0,0,[(0,0)]*0+[(o,T+5.3),(o*.72,T+8.5),(o*.32,T+15),(.1,T+23)],4) if 0 else None
    for i in range(4): # 四角い、とがった屋根
        a,b=pi/4+i*pi/2,pi/4+(i+1)*pi/2; pr=[(o,T+5.3),(o*.7,T+8.6),(o*.34,T+15),(.05,T+23)]; L=0
        for (r0,h0),(r1,h1) in zip(pr,pr[1:]): s=math.hypot((r0-r1)*.707,h1-h0); face('slate',[(r0*cos(a),r0*sin(a),h0),(r0*cos(b),r0*sin(b),h0),(r1*cos(b),r1*sin(b),h1),(r1*cos(a),r1*sin(a),h1)],False,[(-r0*.707,L),(r0*.707,L),(r1*.707,L+s),(-r1*.707,L+s)]); L+=s
    rev('oldg',0,0,[(.3,T+22),(.2,T+23),(.6,T+23.7),(.2,T+24.4),(.06,T+27),(0,T+27)],12); path(-1.6,1.6,-21,-13); [slab_(x,y,h,1.6,CAM,g) for x,y,h,g in((-10,-14,4,1),(12,-10,3.2,0),(-13.5,-9,2.8,0))]
    spot(4,-12,4,1500,(1,.68,.35)); spot(12,-4,4,1500,(1,.68,.35)); spot(5,-13,30,1700,(1,.75,.42)); spot(13,-5,30,1700,(1,.75,.42))
def m3(F):
    """橋。両わきに丸い塔のある、石のアーチ橋"""
    T=24; mg(True); zd=8.5; wd=4.2
    for s in(-1,1):
        rr=random.Random(3+s); n=16; ed=[s*(17.5+rr.uniform(-1,1)) for _ in range(n+1)]
        for i in range(n): y0,y1=-T+48*i/n,-T+48*(i+1)/n; q=[(ed[i],y0,-.3),(ed[i+1],y1,-.3),(ed[i+1]+s*1.6,y1,4),(ed[i]+s*1.6,y0,4)]; face('rock',q); face('turf',[q[3],q[2],(s*T,y1,.2),(s*T,y0,.2)]); [face('rock',[(ed[k]+0*s,yy,-.3),(ed[k]+s*1.6,yy,4),(s*T,yy,.2),(s*T,yy,-.3)]) for k,yy in((0,-T),(n,T))]
        for y in(-19,-12,12,19): oak(s*21,y,6.4,2.3,2,1500); heath(s*20.4,y*.72,1.3,240,2.6)
        box('rub',s*T if s<0 else 17,-17 if s<0 else T,-wd,wd,0,zd)
    # アーチ
    AR=((-11.5,5),(0,6),(11.5,5)); xs=[-T+i*.4 for i in range(121)]
    def low(x):
        for c,r in AR:
            if abs(x-c)<r: return min(zd-1.1,.3+math.sqrt(r*r-(x-c)**2)*((zd-1.6)/r))
        return -.3
    top=lambda x:zd+2.2*(1-(x/T)**2)
    for a,b in zip(xs,xs[1:]):
        for s in(-1,1): face('rub',[(a,s*wd,low(a)),(b,s*wd,low(b)),(b,s*wd,top(b)+1.1),(a,s*wd,top(a)+1.1)]); face('rub',[(a,s*(wd-.5),top(a)),(b,s*(wd-.5),top(b)),(b,s*(wd-.5),top(b)+1.1),(a,s*(wd-.5),top(a)+1.1)]); face('ash',[(a,s*(wd-.55),top(a)+1.1),(b,s*(wd-.55),top(b)+1.1),(b,s*(wd+.1),top(b)+1.15),(a,s*(wd+.1),top(a)+1.15)])
        face('cob',[(a,-wd,top(a)),(b,-wd,top(b)),(b,wd,top(b)),(a,wd,top(a))]); face('rub',[(a,-wd,low(a)),(a,wd,low(a)),(b,wd,low(b)),(b,-wd,low(b))])
    for c,r in AR:
        L=[(c+(r+.0)*cos(pi*i/22),.3+(zd-1.6)*sin(pi*i/22)) for i in range(23)]
        for (a,b),(d,e) in zip(L,L[1:]): k=1.13; f=lambda x,z:(c+(x-c)*k,.3+(z-.3)*k); p,q=f(a,b),f(d,e); face('ash',[(a,-wd-.16,b),(d,-wd-.16,e),(q[0],-wd-.16,q[1]),(p[0],-wd-.16,p[1])]); face('ash',[(p[0],-wd-.16,p[1]),(q[0],-wd-.16,q[1]),(q[0],-wd,q[1]),(p[0],-wd,p[1])])
    spiral(side('y',-T,T,-wd,wd),24,zd+1.1,1.15,'spir',.2)
    for x in(-5.9,5.9):
        for s in(-1,1): rev('rub',x,s*(wd+.6),[(1.6,-.3),(1.5,2),(1.3,zd+1),(1.4,zd+1.4)],18); rev('ash',x,s*(wd+.6),[(1.55,zd+1.4),(1.55,zd+1.7),(0,zd+3)],18)
    for s in(-1,1):
        for t in(-1,1): tower(s*17.2,t*(wd+1.6),2.5,-.3,zd+11,8,wins=((CAM,zd+7,.9,2.2),(-pi/2-.2,zd+3.4,.8,1.8),(0,zd+7,.9,2.2)))
        P=PL(s*17.2,0,0); hexa('rub',P,-wd,-2.4,zd,zd+8,-1.2,1.2); hexa('rub',P,2.4,wd,zd,zd+8,-1.2,1.2); hexa('rub',P,-wd,wd,zd+6.4,zd+9.2,-1.2,1.2)
        for n0 in(1.2,-1.2-.16): arch(P,0,zd+.6,4.6,6.6,'dark' if 0 else 'g3','ash',.4,.2,n0=n0) if n0>0 else None
        crenrow(lambda u,z,n:P(u-wd,z,n+1.2),2*wd,zd+9.2); spiral(P,0,zd+8.2,.8,'oldg',.12) if 0 else None; spot(s*17.2+3.5,-2,zd+3,800,(1,.65,.3)); spot(s*14,-wd-5,zd+4,900,(1,.65,.3))
    for x in(-9,0,9): lantern(x,-wd+.7,top(x),3,260); lantern(x,wd-.8,top(x),3,260)
    for x,y,k in((-3,-15,1),(8,14,.8)): hexa('oakd',lambda a,b,c:(x+a*k,y+b*k,c),-3,3,-.9,.9,0,1); bar('beam',(x,y,.8),(x,y,7*k),.1); face('wine',[(x+.1,y,1.8),(x+2.8*k,y,2),(x+.1,y,6.8*k)]); spot(x,y-1.5,2,120,(1,.65,.3))
def m4(F):
    """図書館。丸天井の閲覧室と、大きなアーチ窓の館"""
    mg(); mix(.9); rnd('rock',0,1,.1,1,17.8,17,34,.02,'cob'); z=.9; x0,x1,y0,y1=-15,14,-4,12; H=13; Y,X=hall(x0,x1,y0,y1,z,H)
    for u in(2.6,6.6,22.4,26.4): arch(Y,u,z+2.6,2.5,8,'stain',mull=2,bars=6,t=.35,n=.3); buttress(Y,u-2,z,H-.2,1,1.4)
    buttress(Y,28.4,z,H-.2,1,1.4)
    for u in(3,8,13): arch(X,u,z+2.6,2.5,8,'stain',mull=2,bars=6,t=.35,n=.3); buttress(X,u+2.5,z,H-.2,1,1.4)
    knot(Y,0,29,H-1.6,1); knot(X,0,16,H-1.6,1); groof('slate','rub',x0,x1,y0,y1,H,10,.6,step=True); arch(X,8,H+1,2.2,4.6,'stain',mull=1,bars=4,n0=.32,t=.3)
    cx,cy=-.5,-4; r=7.6; b=17; rev('rub',cx,cy,[(r+.5,z),(r+.2,z+1.2),(r,z+1.5),(r,b)],56); rev('ash',cx,cy,[(r,b-1.4),(r+.7,b-.8),(r+.7,b)],56); rev('rub',cx,cy,[(r+.6,b),(r+.6,b+1)],56); rev('ash',cx,cy,[(r+.7,b+1),(r+.7,b+1.25),(r-.4,b+1.25)],56)
    A=[(-pi/2-.75,1),(-pi/2-.36,1),(-pi/2,0),(-pi/2+.4,1),(-pi/2+.78,1),(-pi/2+1.16,1)]
    for a,k in A: P=PL(cx+r*cos(a),cy+r*sin(a),a); (arch(P,0,z+3.4,2,8.6,'stain',mull=1,bars=6,t=.3,n=.3) if k else None); hexa('ash',PL(cx+r*cos(a+.19),cy+r*sin(a+.19),a+.19),-.22,.22,z,b-1.2,-.2,.45)
    P=PL(cx,cy-r,-pi/2); arch(P,0,z+.7,3.2,5.6,'oakd','ash',.6,.7,n0=.1); steps(P,-3,3,z-.8,1.4,4,.6); spiral(P,0,z+9.6,1.7,'oldg',.35)
    d=r-.7; k=18.4; rev('ash',cx,cy,[(d,b+1),(d,b+4.6),(d+.5,b+4.9),(d+.5,b+5.3)],48); [arch(PL(cx+d*cos(a),cy+d*sin(a),a),0,b+1.8,1,2.4,'glow',ptd=False,t=.16) for a in(CAM+(i-4.5)*.3 for i in range(10))]
    D=[(d*1.03*cos(i*pi/20),b+5.3+d*.95*sin(i*pi/20)) for i in range(9)]; rev('verd',cx,cy,D,48); [[bar('oldg',(cx+D[j][0]*1.01*cos(g),cy+D[j][0]*1.01*sin(g),D[j][1]+.04),(cx+D[j+1][0]*1.01*cos(g),cy+D[j+1][0]*1.01*sin(g),D[j+1][1]+.04),.09,4) for j in range(8)] for g in(2*pi*i/16 for i in range(16))]
    e=D[-1]; rev('ash',cx,cy,[(e[0],e[1]-.2),(e[0],e[1]+.5)],24); rev('glow',cx,cy,[(e[0]*.8,e[1]+.4),(e[0]*.8,e[1]+2.4)],16); [bar('oldg',(cx+e[0]*.85*cos(i*pi/4),cy+e[0]*.85*sin(i*pi/4),e[1]+.4),(cx+e[0]*.85*cos(i*pi/4),cy+e[0]*.85*sin(i*pi/4),e[1]+2.5),.12) for i in range(8)]; rev('verd',cx,cy,[(e[0]*1.15,e[1]+2.4),(e[0]*.6,e[1]+3.6),(.1,e[1]+6),(0,e[1]+6)],24)
    # 屋根の上の、開いた金の本
    q=e[1]+7.6; K_=PL(cx,cy,CAM); tl=lambda u,h,o:K_(u,q+h*.77+o*.64,-h*.64*-1*.0+o*-.77+h*.5)
    for s in(-1,1):
        for j in range(3):
            L=[(0,0),(1.6,.7),(3.4,.55),(5,.75)]; d=j*.22
            for p,w in zip(L,L[1:]): face('page' if j==0 else 'starm',[tl(s*p[0]*(1+j*.05),p[1]-d,-2.6-j*.15),tl(s*w[0]*(1+j*.05),w[1]-d,-2.6-j*.15),tl(s*w[0]*(1+j*.05),w[1]-d,2.6+j*.15),tl(s*p[0]*(1+j*.05),p[1]-d,2.6+j*.15)])
        [face('beam',[tl(s*(.8+.0*i),.42+.02,1.8-i*.8),tl(s*4.2,.72,1.8-i*.8),tl(s*4.2,.72,1.55-i*.8),tl(s*.8,.44,1.55-i*.8)]) for i in range(5)]
    tower(x0+.4,y0+.4,2.6,z,18,8.5,wins=((CAM,z+7,.9,2.2),(-pi/2-.2,z+13,.9,2.2),(CAM+.2,z+13,.9,2.2))); tower(x1-.4,y0+.4,2.6,z,18,8.5,wins=((CAM,z+7,.9,2.2),(CAM,z+13,.9,2.2),(0.1,z+13,.9,2.2),(-pi/2,z+13,.9,2.2)))
    [spot(cx+(r+5)*cos(a),cy+(r+5)*sin(a),5,900,(1,.68,.35)) for a in(-2.3,-1.5,-.8,0)]; spot(18,4,5,900,(1,.68,.35)); path(-2.4,1.4,-21,-14)
def m5(F):
    """観覧車。木と鉄の輪に、ランタンのかご"""
    mg(); mix(.8); e=Vector((1,1,0)).normalized(); n=Vector((1,-1,0)).normalized(); C=Vector((-3,3,25)); r=20.5; pt=lambda q,a,s:tuple(C+e*(q*cos(a))+Vector((0,0,q*sin(a)))+n*s); N=48; rnd('rock',-2,2,.1,1.2,15.5,14.5,30,.05,'cob')
    for s in(-1.4,1.4):
        for i in range(N): a,b=2*pi*i/N,2*pi*(i+1)/N; bar('beam',pt(r,a,s),pt(r,b,s),.42); bar('iron',pt(r*.84,a,s),pt(r*.84,b,s),.2); bar('oldg',pt(r*.55,a,s),pt(r*.55,b,s),.13)
        for i in range(12):
            a=2*pi*i/12; bar('oakd',tuple(C+n*s*1.3),pt(r,a,s),.34); P=lambda u,z,m:tuple(C+e*u+Vector((0,0,z))+n*(s+m*(1 if s>0 else -1)))
            if s>0: b=a+pi/12; spiral(P,r*.7*cos(b),r*.7*sin(b),2,'oldg',.05,.12,False)
        for g in(-1,1): f=C+e*g*11.5+n*s*4; bar('oakd',tuple(C+n*s*1.8),(f.x,f.y,.6),.85,8); f2=C+e*g*7+n*s*3.1; bar('beam',(C.x+e.x*g*7+n.x*s*3.1,C.y+e.y*g*7+n.y*s*3.1,10),(C.x-e.x*g*1+n.x*s*3.1,C.y-e.y*g*1+n.y*s*3.1,10),.35,6)
    P=lambda u,z,m:tuple(C+e*u+Vector((0,0,z))+n*(2.4+m)); face('grnp',[P(3.6*cos(i*pi/18),3.6*sin(i*pi/18),0) for i in range(36)]); spiral(P,0,0,3.3,'spir',.25,.3); bar('iron',tuple(C-n*2.6),tuple(C+n*2.35),1.5,16)
    for i in range(12): a=2*pi*(i+.5)/12; x,y,z=pt(r+.1,a,0); bar('iron',pt(r,a,-1.5),pt(r,a,1.5),.14); bar('iron',(x,y,z),(x,y,z-1),.1,5); rev('verd' if i%2 else 'wine',x,y,[(1.9,z-1.9),(1.2,z-1.3),(.15,z-.9),(0,z-.8)],8); rev('glow',x,y,[(1.35,z-3.2),(1.35,z-1.9)],8); [bar('iron',(x+1.5*cos(g),y+1.5*sin(g),z-4),(x+1.5*cos(g),y+1.5*sin(g),z-1.9),.09,4) for g in(k*pi/4 for k in range(8))]; rev('oakd',x,y,[(0,z-4.6),(1.2,z-4.4),(1.65,z-3.9),(1.65,z-3.1)],8); spot(x+1.8,y-1.8,z-2.5,240,(1,.65,.3))
    for x,y,s,m in((-14,-13,3.4,'grnp'),(12.5,-13.5,3.8,'wine'),(14.5,8,3.4,'grnp')):
        rev('lime',x,y,[(s,.2),(s,3)],10); rev(m,x,y,[(s+.6,2.8),(s*.45,4.4),(.1,7)],10); rev('oldg',x,y,[(.15,6.8),(.3,7.4),(.05,8.6),(0,8.6)],8); spot(x+3,y-3,2.4,300,(1,.65,.3))
    path(-1.5,1.5,-21,-12); [spot(-3+x,3+x-9,6,900,(1,.68,.35)) for x in(-7,0,7)]
def m6(F):
    """湖に立つ石の城"""
    mg(); o=[21.2+R.uniform(-1,.6) for _ in range(40)]; face('sea',[(o[i]*cos(i*pi/20),o[i]*sin(i*pi/20),.24) for i in range(40)]); [lantern(x,y,.15,5,500) for x,y in((-20.4,-20.4),(20.4,-20.4),(20.4,20.4))]; [oak(x,y,6.5,2.5,.15,1700) for x,y in((-19,19),(19,19),(19.4,-18.6))]; 
    for a in range(26): g=2*pi*a/26; rnd('rock',(21.4+R.uniform(-.6,1.4))*cos(g)*(1.06 if a%2 else 1)*.97,(21.4+R.uniform(-.6,1.4))*sin(g)*.97,.1,R.uniform(.6,1.1),1.3,.7,7,.2,'rock')
    rnd('rock',0,1,-.3,3,18.4,17,34,.06); rnd('rock',0,1.6,3,6,15.6,14.2,30,.06); z=6; W=(-11,11,-9,12); Y,X=hall(*W,z-1,z+7); crenrow(Y,22,z+7); crenrow(X,21,z+7); knot(Y,2,20,z+5.4,1); knot(X,2,19,z+5.4,1)
    hexa('rub',Y,7.4,14.6,z-3,z+10,0,2.4); archdoor(lambda u,h,n:Y(u,h,n+2.4),11,z-.4,3.6,6,True); crenrow(lambda u,h,n:Y(7.4+u,h,n+2.4),7.2,z+10); spiral(lambda u,h,n:Y(u,h,n+2.4),11,z+8.2,1.2,'oldg',.2); [arch(X,u,z+2,1.2,2.8,mull=1,bars=2) for u in(5,10.5,16)]
    K=(-6,6,-1,9.6); P,Q=hall(*K,z,z+20); [arch(p,u,h,1.7,4.6,'stain' if h>z+13 else None,mull=1,bars=4) for p,w in((P,12),(Q,10.6)) for u in(w*.2,w*.5,w*.8) for h in(z+8.6,z+14)]; cren(-6.5,6.5,-1.5,10.1,z+20); box('ash',-6.5,6.5,-1.5,10.1,z+19.5,z+20.1); k=(-4.8,4.8,.4,8.4); box('rub',*k,z+20,z+22.6); groof('slate','rub',*k,z+22.6,8.6,.4,step=True); q=side('x',*k); arch(q,4,z+23.4,1.8,4,'stain',mull=1,bars=3,n0=.32)
    for x,y,r,h,rh in((-11,-9,3,14,8.5),(11,-9,3.3,17,9.4),(11,12,3,14.5,8.5),(-11,12,3,16,8.5)): tower(x,y,r,z-4,z+h,rh,wins=((CAM,z+h-4,1,2.5),(-pi/2-.1,z+h-4,1,2.5),(0,z+h-4,1,2.5),(CAM,z+3.4,.8,2),(-pi/2,z+7,.8,2)))
    tower(-6,9,3.1,z,z+30,12,wins=((CAM,z+25,1.1,2.8),(-pi/2-.3,z+25,1.1,2.8),(.2,z+25,1.1,2.8),(-pi/2-.3,z+20,.9,2.2))); tower(6.2,-1.2,1.9,z+12,z+25,6.6,wins=((CAM,z+22,.8,1.9),)); banner(P,3.6+.0,z+19,1.5,3); banner(P,8.4,z+19,1.5,3)
    # 岸への石橋
    for i in range(20): y=-10.6-i*.7; h=max(1.2,z-.4-i*.21); box('cob',-1.9,1.9,y-.7,y,h-.5,h); [box('rub',s*1.9-.25,s*1.9+.25,y-.7,y,h-.5,h+.8) for s in(-1,1)]
    for y in(-14,-18.5,-23): box('rub',-2.3,2.3,y-.6,y+.6,-.3,z-1.6-(-10.6-y)*.3)
    for a,b in((-13,-4),(13.4,2),(-4,-13),(6,-13.4)): oak(a,b,5.4,2,3,1300); heath(a+2,b-1.4,1.1,220,3)
    [spot(x,y,h,1300,(1,.65,.3)) for x,y,h in((-5,-17,8),(5,-17,8),(17,-4,9),(17,8,9),(4,-6,22),(12,2,22))]
def m7(F):
    """灯台。灰色の石の塔に、橙色の火"""
    mg(True); rnd('rock',-1,1,-.3,3.6,18.6,15.4,30,.11); rnd('rock',-1,1.6,3.6,6.6,13.6,11.4,26,.1); leaves(1700,lambda:(lambda g,d:(-1+d*cos(g),1+d*sin(g),R.uniform(.1,1.1),.5))(R.uniform(0,2*pi),R.uniform(18.4,20.6)),.16,('spray',)*3)
    for i in range(15): g=R.uniform(0,2*pi); rnd('rock',-1+R.uniform(17,20)*cos(g),1+R.uniform(17,20)*sin(g),-.3,R.uniform(.8,2.4),R.uniform(1,2),.6,8,.2,'rock')
    x,y,z=-1,2,6.4; H=32; t=z+H; pf=[(6,z),(5.2,z+3),(4.4,z+10),(3.7,z+20),(3.4,t-2)]; rev('rub',x,y,pf,48); [rev('ash',x,y,[(r_,h),(r_+.25,h+.1),(r_+.25,h+.6),(r_,h+.7)],48) for r_,h in((4.4,z+10),(3.7,z+20))]
    for h,a,rr_ in((z+13,CAM,4.15),(z+23,CAM,3.6),(z+7.6,-pi/2-.2,4.65),(z+17.6,-.2,3.85)): arch(PL(x+rr_*cos(a),y+rr_*sin(a),a),0,h,1,2.4,mull=0,bars=2,t=.3)
    P=PL(x+4*cos(CAM),y+4*sin(CAM),CAM); spiral(PL(x+3.95*cos(CAM),y+3.95*sin(CAM),CAM),0,z+18,1.4,'spir',.2); archdoor(PL(x+5.3*cos(CAM),y+5.3*sin(CAM),CAM),0,z,1.8,3.4,True)
    for i in range(24): a=2*pi*i/24; Q=PL(x+3.4*cos(a),y+3.4*sin(a),a); hexa('ash',Q,-.25,.25,t-2.6,t-.6,-.1,1)
    rev('ash',x,y,[(3.4,t-1),(4.7,t-.6),(4.7,t),(0,t)],40); [hexa('rub',PL(x+4.7*cos(a),y+4.7*sin(a),a),-.5,.5,t,t+1.4,-.5,0) for a in(2*pi*i/16 for i in range(16))]
    rev('rub',x,y,[(2.7,t),(2.7,t+1.6)],24); rev('lens',x,y,[(1.2,t+1.6),(1.9,t+2.8),(1.3,t+4.4),(.3,t+5.6),(0,t+5.6)],14); rev('glow',x,y,[(2.2,t+1.6),(2.2,t+1.9),(0,t+1.9)],20); [bar('iron',(x+2.6*cos(k*pi/5),y+2.6*sin(k*pi/5),t+1.6),(x+2.6*cos(k*pi/5),y+2.6*sin(k*pi/5),t+6.2),.16) for k in range(10)]; rev('verd',x,y,[(3.4,t+6),(2,t+8),(.1,t+12),(0,t+12)],28); rev('oldg',x,y,[(.15,t+11.6),(.4,t+12.4),(.06,t+14.6),(0,t+14.6)],10)
    h0=6.6; hx=(4.8,11,-5.4,-.4); Y,X=hall(*hx,h0-1.4,h0+2.8,'lime'); archdoor(Y,3.1,h0,1.1,2.1); [arch(Y,u,h0+.8,.8,1.2,ptd=False,mull=1,bars=1) for u in(1.2,5)]; arch(X,2.5,h0+.8,.8,1.2,ptd=False,mull=1,bars=1); groof('thatch','lime',*hx,h0+2.8,3.6,.6,th=.5,sag=.3); chim(9.6,-2.9,h0+4,h0+8)
    for a,c in((-10,-5),(-11,5),(6.4,8)): oak(a,c,4.6,1.7,4 if abs(a)>9.9 else 6,900)
    for _ in range(14): g=R.uniform(0,2*pi); q=R.uniform(12.6,14.4); heath(-1+q*cos(g),1+q*sin(g),1,170,3.6,R.choice(('he','he','gorse')))
    spot(6,-8,9,600,(1,.65,.3)); [spot(x+a,y-b,h,1500,(1,.65,.3)) for a,b,h in((5,7,10),(7,5,18),(6,6,30))]

def m8(F):
    """遊技場。大きな丸い館に、金の7とランタン"""
    grnd(); T=36; rnd('rock',0,2,.1,1.6,28,27,44,.02,'cob'); z=1.5; cx,cy=-2,4; r=17; b=21
    rev('rub',cx,cy,[(r+1,z),(r+.4,z+2.4),(r,z+3),(r,b)],72); rev('ash',cx,cy,[(r,z+9.6),(r+.4,z+9.8),(r+.4,z+10.4),(r,z+10.6)],72); rev('ash',cx,cy,[(r,b-2),(r+1.2,b-1),(r+1.2,b)],72)
    for i in range(16):
        a=CAM+(i-7.5)*.23
        if abs(a-CAM)<.62: continue
        P=PL(cx+r*cos(a),cy+r*sin(a),a); arch(P,0,z+2.4,2.3,6.4,'stain',mull=1,bars=4,t=.35,n=.3); arch(P,0,z+12,2.1,5.4,'glow',mull=1,bars=3,t=.35,n=.3)
        hexa('ash',PL(cx+r*cos(a+.115),cy+r*sin(a+.115),a+.115),-.35,.35,z,b-1.4,-.3,.7)
    # 三段の屋根
    rev('slate',cx,cy,[(r+2.2,b-.1),(r*.86,b+3.6),(r*.62,b+8)],72); q=r*.6; rev('rub',cx,cy,[(q,b+7),(q,b+13)],56); rev('ash',cx,cy,[(q,b+12),(q+.7,b+12.6),(q+.7,b+13)],56); [arch(PL(cx+q*cos(a),cy+q*sin(a),a),0,b+8.4,1.7,3.4,'glow',mull=1,bars=2,t=.25,n=.25) for a in(CAM+(i-4.5)*.3 for i in range(10))]
    rev('slate',cx,cy,[(q+1.7,b+12.9),(q*.78,b+17),(q*.4,b+24),(.2,b+34)],56); rev('oldg',cx,cy,[(.5,b+32.6),(.4,b+34),(1.2,b+35.4),(.4,b+36.8),(.1,b+41),(0,b+41)],14)
    # 正面。金の7の門
    P0=PL(cx+(r-3)*cos(CAM),cy+(r-3)*sin(CAM),CAM); P=lambda u,h,n:P0(u,h,n+8); hexa('rub',P0,-11,11,z,z+22,0,8); [quoin(*P(u,0,-.2)[:2],z,z+22) for u in(-11,11)]
    for s in(-1,1): face('slate',[P(s*12,z+21.4,.9),P(0,z+33,.9),P(0,z+33,-9),P(s*12,z+21.4,-9)])
    face('rub',[P(-11,z+22,0),P(11,z+22,0),P(0,z+32.4,0)])
    for i in range(9): w=11*(1-i/9)+.5; hexa('ash',P,-w,w,z+22+10.6*i/9-.2,z+22+10.6*(i+1)/9+.7,-.3,.7)
    hexa('grnp',P,-9.4,9.4,z+11.2,z+20.6,0,.35); knot(lambda u,h,n:P(u,h,n+.35),-9.4,9.4,z+20.6,1.1,'oldg',.1); knot(lambda u,h,n:P(u,h,n+.35),-9.4,9.4,z+10.1,1.1,'oldg',.1)
    for k in(-6.1,0,6.1):
        L=[(-2.1,3.2),(2.1,3.2),(2.1,2),(.1,-3.3),(-1.5,-3.3),(.4,1.8),(-1.2,1.8),(-1.2,1.1),(-2.1,1.1)]; c=[(k+a,z+15.9+b_) for a,b_ in L]; face('starm',[P(u,h,1.1) for u,h in c]); [face('starm',[P(*c[i],.35),P(*c[(i+1)%9],.35),P(*c[(i+1)%9],1.1),P(*c[i],1.1)]) for i in range(9)]
        hexa('oldg',P,k-2.8,k+2.8,z+11.6,z+11.9,.35,.6); hexa('oldg',P,k-2.8,k+2.8,z+20,z+20.3,.35,.6); [hexa('oldg',P,k+s*2.8-.15,k+s*2.8+.15,z+11.6,z+20.3,.35,.6) for s in(-1,1)]
    for j in range(46): # 看板のまわりの灯り。2組が交互にともる
        d=j*56.8/46; u,h=(-9.4+d,9.6) if d<18.8 else (9.4,9.6+d-18.8) if d<28.4 else (28.4+9.4-d,22-2.8+.0) if d<47.2 else (-9.4,19.2-(d-47.2)); x,y,q=P(u,z+h+2,.75); rev('blA' if j%2 else 'blB',x,y,[(0,q-.27),(.27,q),(0,q+.27)],8)
    arch(P,0,z,5.4,9.4,'oakd','ash',.8,.8); [arch(P,s*7,z+1.2,2.4,6.6,'stain',mull=1,bars=4,t=.35,n=.3) for s in(-1,1)]; spiral(P,0,z+26.2,3.4,'spir',.95,.24); steps(P,-5,5,.17,1.4,4,.7)
    for s in(-1,1): x,y,_=P(s*12.4,0,-1.6); tower(x,y,3.4,z,z+27,11,wins=((CAM,z+22,1.2,3),(-pi/2,z+22,1.2,3),(0,z+22,1.2,3),(CAM,z+12,1,2.6),(CAM,z+4,1,2.6))); banner(PL(x+3.45*cos(CAM),y+3.45*sin(CAM),CAM),0,z+20.6,2,4.4,'wine')
    for a in(-2.75,1.2): x,y=cx+(r+2)*cos(a),cy+(r+2)*sin(a); tower(x,y,3,z,b+3,9,wins=((CAM,b-1.4,1,2.6),(-pi/2,b-1.4,1,2.6)))
    # 市の天幕とランタンのひも
    for x,y,s,m in((-24,-21,4,'wine'),(-15,-28,3.6,'grnp'),(27,14,4,'wine'),(28,24,3.4,'grnp'),(-27,-8,3.4,'grnp')): rev('lime',x,y,[(s,.2),(s,3.4)],12); rev(m,x,y,[(s+.8,3.2),(s*.45,5.2),(.1,8.6)],12); rev('oldg',x,y,[(.18,8.4),(.4,9.2),(.05,11),(0,11)],8); spot(x+3.6,y-3.6,3,500,(1,.65,.3))
    PO=[(-30,-31),(-17,-32),(-4,-32),(8,-32),(20,-32),(31,-31),(32,-19),(32,-7),(32,5),(32,18),(32,30)]
    for (a,c),(d,e_) in zip(PO,PO[1:]):
        bar('beam',(a,c,.1),(a,c,7),.17); L=[(a+(d-a)*i/12,c+(e_-c)*i/12,6.9-1.6*sin(pi*i/12)) for i in range(13)]; [bar('iron',p,w,.05,4) for p,w in zip(L,L[1:])]; [(rev('blA' if j%2 else 'blB',p[0],p[1],[(0,p[2]-1),(.36,p[2]-.8),(.36,p[2]-.35),(0,p[2]-.15)],8)) for j,p in enumerate(L[1:-1:2])]; spot((a+d)/2-1,(c+e_)/2+1,5,520,(1,.65,.3))
    bar('beam',(32,30,.1),(32,30,7),.17)
    for a,c in((-30,20),(-31,6),(-20,30),(-6,31),(10,31),(30,-29) if 0 else (22,31)): oak(a,c,9,3.6,.15,2600)
    for _ in range(26): u,v=R.uniform(-32,32),R.uniform(29.5,32.4)*R.choice((-1,1)); x,y=(u,v) if R.random()<.5 else (v,u); heath(x,y,R.uniform(.9,1.6),260,k=R.choice(('he','gorse','he')))
    [spot(*P(u,h,7),3200,(1,.68,.35)) for u,h in((-8,5),(8,5),(0,18),(-8,18),(8,18))]; [spot(cx+(r+6)*cos(a),cy+(r+6)*sin(a),8,2200,(1,.68,.35)) for a in(-2.6,-2,.4,1)]; box('cob',-3,3,-34,-22,.12,.2)
def m9(F):
    """お店。梟の看板と、深い緑の日よけ"""
    mg(); mix(.9); z=.3; x0,x1,y0,y1=-13,12,-6,12; Y,X=hall(x0,x1,y0,y1,z,z+6.4)
    for u in(2.6,6.8,18.2,22.4): arch(Y,u,z+1.1,2.9,4.4,'shopg',ptd=False,mull=2,bars=2,t=.3,n=.25)
    for u in(3.4,9,14.6): arch(X,u,z+1.1,2.9,4.4,'shopg',ptd=False,mull=2,bars=2,t=.3,n=.25)
    for P,W in((Y,((.6,8.8),(16.2,24.4))),(X,((1,17),))):
        for a,b in W:
            k=int((b-a)/.8)
            for i in range(k): u,v=a+(b-a)*i/k,a+(b-a)*(i+1)/k; m='grnp' if i%2 else 'lime'; face(m,[P(u,z+4.9,2.2),P(v,z+4.9,2.2),P(v,z+6,.1),P(u,z+6,.1)]); face(m,[P(u,z+4.4,2.2),P(v,z+4.4,2.2),P(v,z+4.9,2.2),P(u,z+4.9,2.2)])
    a,b,c,d=x0-.6,x1+.6,y0-.6,y1+.6; t=z+6.4; box('beam',a,b,c,d,t,t+.35); box('lime',a,b,c,d,t+.35,t+5.2); P,Q=side('y',a,b,c,d),side('x',a,b,c,d); timber(P,b-a,t+.3,t+5.2,12,(1,3,8,10)); timber(Q,d-c,t+.3,t+5.2,8,(1,3,4,6)); W=(b-a)/12
    [window(lambda u,v,n:P(u,v,n+.24),W*(i+.5)-.75,W*(i+.5)+.75,t+1.5,t+4,'beam',2,2) for i in(1,3,8,10)]; W=(d-c)/8; [window(lambda u,v,n:Q(u,v,n+.24),W*(i+.5)-.75,W*(i+.5)+.75,t+1.5,t+4,'beam',2,2) for i in(1,3,4,6)]
    groof('thatch','lime',a,b,c,d,t+5.2,11,1.1,th=.9,sag=.7); h=t+5.2; arch(Q,(d-c)/2,h+1.4,2.2,4.4,'stain',mull=1,bars=4,t=.3); chim(9,6.5,h+6,h+13,1.8); chim(-10.5,6.5,h+6,h+13,1.8)
    # 梟の塔。入口の上に、大きな金の梟
    cx,cy=-.5,-6; r=4.6; tower(cx,cy,r,z,z+17,0,wins=(),cren=True); D=PL(cx+r*cos(-pi/2),cy-r,-pi/2); archdoor(D,0,z,2.6,4.4,True); [arch(PL(cx+r*cos(a),cy+r*sin(a),a),0,z+9,1.4,3.4,'stain',mull=1,bars=3,t=.28) for a in(-pi/2-.5,-pi/2+.1,CAM+.1,-.1)]; owl(cx,cy,z+18.1,1.55)
    for x,y in((-14.4,-12.6),(8.8,-12.4)):
        S=side('y',x-2.6,x+2.6,y,0); hexa('oakd',S,0,5.2,.17,1.3,-2.6,0); goods(S,.2,5,1.3,-2.5,-.1,30); [hexa('beam',S,u,u+.16,.17,4 if n<-1 else 3.4,n,n+.16) for u in(.1,4.95) for n in(-2.6,-.1)]; [face('wine' if i%2 else 'grnp',[S(-.3+i*.725,3.3,.7),S(.425+i*.725,3.3,.7),S(.425+i*.725,4.2,-2.9),S(-.3+i*.725,4.2,-2.9)]) for i in range(8)]; spot(x,y-.3,2.8,200,(1,.65,.3))
    [barrel(13.4,y,.17,1.5) for y in(-4,-2.6)]; barrel(-15,-4,.17,1.5); path(-2.4,1.4,-21,-11); [spot(x,-11,4.4,520,(1,.68,.35)) for x in(-9,9)]; [spot(17,y,4.4,520,(1,.68,.35)) for y in(-1,7)]; spot(cx+5,cy-6,z+21,900,(1,.75,.45))
def owl(x,y,z,k):
    """正面を向いた金の梟。体、耳、目、くちばし、羽"""
    B=PL(x,y,CAM); E=lambda m,u,h,n,a,b,c,N=14:[face(m,[B((u+a*sin(p)*cos(q))*k,z+(h+b*cos(p))*k,(n+c*sin(p)*sin(q))*k) for p,q in((pi*i/N,2*pi*j/N),(pi*(i+1)/N,2*pi*j/N),(pi*(i+1)/N,2*pi*(j+1)/N),(pi*i/N,2*pi*(j+1)/N))]) for i in range(N) for j in range(N)]
    E('oldg',0,2,0,1.55,2.1,1.35); E('oldg',0,4,.1,1.4,1.15,1.2); [E('oldg',s*1.5,2,-.1,.45,1.6,.95) for s in(-1,1)]
    for s in(-1,1): E('page',s*.62,4.15,1.0,.62,.62,.26); E('iron',s*.6,4.15,1.24,.36,.36,.1); face('oldg',[B(s*.35*k,z+4.9*k,.5*k),B(s*1.25*k,z+4.6*k,.4*k),B(s*1.15*k,z+5.8*k,.3*k)]); face('oldg',[B(s*.35*k,z+4.9*k,-.1*k),B(s*1.25*k,z+4.6*k,-.1*k),B(s*1.15*k,z+5.8*k,.3*k)])
    face('wine',[B(-.14*k,z+3.9*k,1.3*k),B(.14*k,z+3.9*k,1.3*k),B(0,z+3.5*k,1.5*k)]); spiral(lambda u,h,n:B(u,h,n+1.32*k),0,0,.01,'starm',.12) if 0 else [face('starm',[B((q*.55-.42+(.27 if j%2 else 0))*k+d,z+(2.9-j*.5)*k+e,(1.36-.04*j)*k) for d,e in((-.2*k,.12*k),(0,-.22*k),(.2*k,.12*k))]) for j in range(4) for q in range(3-j//3)]
DEF.update({f'm{i}':globals()[f'm{i}'] for i in range(1,10)})
