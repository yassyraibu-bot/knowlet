"""名所と遊技場と雨雲。city.py から読み込む。名所は2区画四方(48m)、遊技場は3区画四方(72m)"""
def gnd(T,inner='pave',road=True):
    h=T/2; box('asphalt',-h,h,-h,h,-.01,0)
    for s in(-1,1):
        for k in range(int(T/4)): a=-h+1+k*4; box('white',a,a+2,s*h-(.09 if s>0 else 0),s*h+(.09 if s<0 else 0),0,.012); box('white',s*h-(.09 if s>0 else 0),s*h+(.09 if s<0 else 0),a,a+2,0,.012)
    q=h-2; box('curb',-q,q,-q,q,0,.14); box('walk',-q+.2,q-.2,-q+.2,q-.2,.1,.15); q-=1.6; box(inner,-q,q,-q,q,.1,.17)
def ring(T,step,fn):
    q=T/2-2.8; n=int(2*q/step)
    for i in range(n+1): u=-q+2*q*i/n; fn(u,-q); fn(q,u) if i else 0
def jet(x,y,z,h,r=.35,n=500):
    def f(): t=R.random()**.7; a=R.uniform(0,2*pi); q=r*(.25+t)*R.random(); return x+q*cos(a),y+q*sin(a),z+t*h,.5
    leaves(n,f,.13,('spray',)*3)
def arcjet(x0,y0,x1,y1,z,h,n=260):
    def f(): t=R.random(); e=.12*(1+2*t); return x0+(x1-x0)*t+R.uniform(-e,e),y0+(y1-y0)*t+R.uniform(-e,e),z+4*h*t*(1-t)+R.uniform(-e,e),.5
    leaves(n,f,.12,('spray',)*3)
def bar(m,a,b,r=.1,n=6):
    a,b=Vector(a),Vector(b); d=(b-a).normalized(); u=d.orthogonal().normalized()*r; v=d.cross(u)
    c=[u*cos(2*pi*i/n)+v*sin(2*pi*i/n) for i in range(n)]
    for i in range(n): p,q=c[i],c[(i+1)%n]; face(m,[tuple(a+p),tuple(a+q),tuple(b+q),tuple(b+p)],True)
def ball(m,x,y,z,r,n=14): lathe(m,x,y,[(r*sin(pi*i/8),z-r*cos(pi*i/8)) for i in range(9)],n)
def word(t,m,x,y,z,s,face_='y',ex=.15):
    """正面(y側)か右側(x側)を向いた文字。x,y,z は文字の中心"""
    TEXTS.append((t,m,x,y,z,s,face_,ex))
def bulbs(P,u0,u1,z0,z1,n,step=1,r=.2):
    """ふちどりの電球。交互に点滅させるため2組に分ける"""
    W,H=u1-u0,z1-z0; L=2*(W+H); k=int(L/step/2)*2
    for i in range(k):
        s=L*i/k
        u,z=(u0+s,z0) if s<W else (u1,z0+s-W) if s<W+H else (u1-(s-W-H),z1) if s<2*W+H else (u0,z1-(s-2*W-H)); x,y,q=P(u,z,n); ball('blA' if i%2 else 'blB',x,y,q,r,8)
def sweep(m,x0,x1,y0,y1,z,h,ov,top):
    """反りのある四方の屋根。下は ov だけ張り出し、上は top だけ内側"""
    n=6; L=[]
    for i in range(n+1): t=i/n; e=ov-(ov+top)*t; L.append((x0-e,x1+e,y0-e,y1+e,z+h*t**1.7))
    for a,b in zip(L,L[1:]):
        A_=[(a[0],a[2],a[4]),(a[1],a[2],a[4]),(a[1],a[3],a[4]),(a[0],a[3],a[4])]; B=[(b[0],b[2],b[4]),(b[1],b[2],b[4]),(b[1],b[3],b[4]),(b[0],b[3],b[4])]
        for i in range(4): j=(i+1)%4; face(m,[A_[i],A_[j],B[j],B[i]])
    a=L[-1]; face(m,[(a[0],a[2],a[4]),(a[1],a[2],a[4]),(a[1],a[3],a[4]),(a[0],a[3],a[4])]); a=L[0]; box('white',a[0]+.1,a[1]-.1,a[2]+.1,a[3]-.1,z-.35,z)
def palm(x,y,h=7,z=.17):
    for i in range(6): lathe('bark',x+.05*i*i*.4,y,[(.24-.02*i,z+h*i/6),(.2-.02*i,z+h*(i+1)/6)],7)
    x+=.7
    for i in range(11):
        a=2*pi*i/11+R.uniform(-.2,.2); q=[(x+cos(a)*d,y+sin(a)*d,z+h+e) for d,e in((0,0),(1,.55),(2,.45),(2.8,-.3),(3.2,-1.2))]
        for j,(p,s) in enumerate(zip(q,q[1:])): w=(.18,.5,.5,.3,.03); ux,uy=-sin(a),cos(a); face(('leaf1','leaf2')[i%2],[(p[0]-ux*w[j],p[1]-uy*w[j],p[2]-.15),(p[0]+ux*w[j],p[1]+uy*w[j],p[2]-.15),(s[0]+ux*w[j+1],s[1]+uy*w[j+1],s[2]-.15),(s[0]-ux*w[j+1],s[1]-uy*w[j+1],s[2]-.15)])
def spot(x,y,z,p,c): LAMPS.append((x,y,z,p,c))

def m1(F):
    """噴水"""
    gnd(48,'grass'); lathe('pave',0,0,[(17.5,.15),(17.5,.2),(0,.2)],64,False); box('pave',-3,3,-20,20,.1,.19); box('pave',-20,20,-3,3,.1,.19); ring(48,5,lambda x,y:tree(x,y,5,1.6,.15,900))
    for r,z in((15,.5),(14.4,.9)): lathe('stone',0,0,[(r,.15),(r,z),(r-.6,z)],64,False)
    lathe('stone',0,0,[(14.4,.9),(13.6,.9),(13.6,.5)],64,False); lathe('pool',0,0,[(13.7,.7),(0,.7)],64)
    lathe('stone',0,0,[(6,.6),(6,2),(5.5,2)],40,False); lathe('pool',0,0,[(5.6,1.8),(0,1.8)],40)
    lathe('marble',0,0,[(1.6,1.5),(1.1,3),(.8,5),(1,5.6),(4,6.6),(4.2,7),(3.9,7)],32); lathe('pool',0,0,[(3.95,6.9),(0,6.9)],32); lathe('marble',0,0,[(.7,6.8),(.5,9),(.6,9.6),(2.1,10.2),(2.2,10.5),(0,10.4)],28); lathe('gold',0,0,[(.5,10.4),(.35,11.6),(.8,12.2),(.5,13),(0,13.3)],20)
    jet(0,0,13,7,.8,1500)
    for i in range(16): a=2*pi*i/16; arcjet(4.1*cos(a),4.1*sin(a),5.4*cos(a),5.4*sin(a),1.8 if 0 else 3.6,3.4,160)
    for i in range(16): a=2*pi*i/16; arcjet(13*cos(a),13*sin(a),6.8*cos(a),6.8*sin(a),.9,5,420)
    for i in range(8): a=2*pi*(i+.5)/8; x,y=10*cos(a),10*sin(a); jet(x,y,.7,5.5,.35,420); spot(x,y,2,500,(.35,.7,1) if i%2 else (1,.45,.8))
    for i in range(8): a=2*pi*(i+.5)/8; spot(7.5*cos(a),7.5*sin(a),4,350,(1,.8,.5))
    for a in range(4): g=pi/4+a*pi/2; x,y=18.5*cos(g)*1.0,18.5*sin(g); cbox('stone',x,y,2,2,.17,1.6); lathe('gold',x,y,[(.6,1.6),(.3,2.2),(.9,3),(.6,4),(.35,4.4),(0,4.9)],16)
    for s in(-1,1): flowers(-16+16*(s>0),-3+17*(s>0),-18.8,-16.8); flowers(16.8,18.8,-15+18*(s>0),-3+18*(s>0))
def m2(F):
    """時計塔"""
    gnd(48,'grass'); lathe('pave',0,0,[(14,.15),(14,.2),(0,.2)],48,False); box('pave',-3,3,-20,20,.1,.19); box('pave',-20,20,-3,3,.1,.19); [tree(a*13.5,b*13.5,7,2.6,.17,1500) for a,b in((-1,-1),(1,1),(-1,1))]; ring(48,5.5,lambda x,y:tree(x,y,5,1.6,.15,900)); z=.17
    box('stone',-9,9,-9,9,z,1.2); w=6.2; a=1.2
    t=block(-w,w,-w,w,a,1,8,3,3,'sand',ww=.42,wh=5.5,sill=1.2,fr='gold',trans=3,lintel='stone'); cornice('gold',-w,w,-w,w,t,.5,.5); w=5.2; b=t+.5
    t=block(-w,w,-w,w,b,6,4,4,4,'sand',ww=.4,wh=2.6,sill=.8,fr='dark',trans=1)
    for P in(side('y',-w,w,-w,w),side('x',-w,w,-w,w)): [hexa('stone',P,u-.3,u+.3,b,t,0,.4) for u in(.3,2.6,5.2,7.8,10.1)]
    cornice('gold',-w,w,-w,w,t,.6,.7); q=t+.6; w=6; box('sand',-w,w,-w,w,q,q+12)
    for P in(side('y',-w,w,-w,w),side('x',-w,w,-w,w)):
        for r,m,n in((5.6,'gold',.12),(5,'clock',.24)): face(m,[P(6+r*cos(i*pi/32),q+6+r*sin(i*pi/32),n) for i in range(64)])
        for i in range(12): g=i*pi/6; c,s=cos(g),sin(g); d=.22 if i%3 else .36; face('dark',[P(6+c*p-s*e,q+6+s*p+c*e,.3) for p,e in((3.7,-d),(4.7,-d),(4.7,d),(3.7,d))])
        for g,l,d in((pi/2+pi/3,2.9,.36),(pi/2-pi/3,4.3,.24)): c,s=cos(g),sin(g); face('dark',[P(6+c*p-s*e,q+6+s*p+c*e,.4) for p,e in((-.6,-d),(l,-d),(l,d),(-.6,d))])
    cornice('gold',-w,w,-w,w,q+12,.7,.7); q+=12.7; t=block(-4.6,4.6,-4.6,4.6,q,1,4.4,3,3,'sand',ww=.6,wh=3,sill=.6,fr='gold'); sweep('copper0',-4.6,4.6,-4.6,4.6,t,13,1.1,4.4); lathe('gold',0,0,[(.5,t+12.6),(.7,t+14),(.12,t+14.6),(.05,t+18),(0,t+18)],12)
    for x in(-5.6,5.6):
        for y in(-5.6,5.6): cbox('sand',x,y,1.6,1.6,q,q+2.4); lathe('copper0',x,y,[(1.3,q+2.4),(.1,q+6),(0,q+6.4)],4,False,pi/4)
    for s in(-1,1): spot(s*7,-10,3,900,(1,.75,.42)); spot(10,s*7,3,900,(1,.75,.42)); flowers(5,10,-18,-16) if s>0 else flowers(-10,-5,-18,-16); flowers(16,18,s*7.5-2.5,s*7.5+2.5)
def m3(F):
    """橋"""
    T=24; box('sea',-T,T,-T,T,-.3,.1)
    for s in(-1,1): box('stone',s*T if s<0 else 19,-19 if s<0 else T,-T,T,-.3,3); box('grass',s*T if s<0 else 19.4,-19.4 if s<0 else T,-T,T,3,3.1)
    for s in(-1,1):
        for y in(-19,-12,12,19): tree(s*21.6,y,6,2,3.1,1000)
    zd=8; box('asphalt',-T,T,-3.4,3.4,zd,zd+.5); box('red0',-T,T,-3.9,-3.4,zd-.7,zd+.9); box('red0',-T,T,3.4,3.9,zd-.7,zd+.9)
    for i in range(12): box('white',-23+i*4,-21+i*4,-.1,.1,zd+.5,zd+.52)
    X=12; H=33; yy=(-3.9,3.9)
    for s in(-1,1):
        cbox('stone',s*X,0,5,12,-.3,3.5)
        for y in yy: cbox('red0',s*X,y,1.5,1.5,3.5,H); cbox('red0',s*X,y,1.9,1.9,H,H+.7); ball('blA',s*X,y,H+1.3,.55); spot(s*X-1.5,y,zd+4,500,(1,.5,.3))
        for z in(15,22,29.5): box('red0',s*X-.55,s*X+.55,-3.9,3.9,z,z+1.6)
    for y in yy:
        zc=lambda x:zd+2.2+(H-zd-2.5)*(x/X)**2 if abs(x)<=X else H-.3-(H-zd-1.2)*(abs(x)-X)/(T-X); xs=[-T+i*1.2 for i in range(41)]
        for a,b in zip(xs,xs[1:]): bar('red0',(a,y,zc(a)),(b,y,zc(b)),.24)
        for i,x in enumerate(xs): bar('metal',(x,y,zd+.8),(x,y,zc(x)),.07,4); ball('blA' if i%2 else 'blB',x,y,zc(x)+.25,.24,8)
    for i in range(3): car((-9,1,14)[i],(-1.7,1.7,-1.7)[i],('car1','car0','car2')[i],'x',zd+.5)
    hull=[(-5,0),(-4.4,-1.6),(2.5,-1.7),(5.4,0),(2.5,1.7),(-4.4,1.6)]; T_=lambda p,z,k:(3+p[0]*k,-14+p[1]*k,z)
    for i in range(6): a,b=hull[i],hull[(i+1)%6]; face('white',[T_(a,0,.85),T_(b,0,.85),T_(b,1.5,1),T_(a,1.5,1)])
    face('planks',[T_(p,1.4,1) for p in hull]); box('white',-.6,4,-15,-13,1.4,2.9); box('awn',-.8,4.2,-15.2,-12.8,2.9,3.1); box('shopg',-.3,3.7,-15.03,-15,1.8,2.6)
    for x,y in((-9,-17),(12,15),(-4,14)): face('white',[(x,y,.6),(x+2.6,y,.9),(x+.3,y,6)]); hexa('wood',XYZ,x-1.4,x+2.8,y-.6,y+.6,.1,.7)
def m4(F):
    """図書館。本の背表紙が並ぶ壁と、屋根の開いた本"""
    gnd(48); ring(48,5.5,lambda x,y:tree(x,y,5,1.6,.15,900)); box('stone',-17.5,17.5,-15.5,17,.1,1.2); steps(side('y',-7,7,-15.5,0),0,14,.17,1.03,5,.4)
    x0,x1,y0,y1,z=-15,15,-11,14,1.2; core('sand',x0,x1,y0,y1,z,z+15.6); cs=('bk0','bk1','bk2','bk3','bk4','bk5'); 
    for ax in 'yx':
        P=side(ax,x0,x1,y0,y1); W=30 if ax=='y' else 25; u=0; i=0
        while u<W-.5:
            w=min(R.uniform(2.1,3.1),W-u); w=W-u if W-u-w<1.6 else w; h=R.uniform(12.6,16.6); c=cs[(i*5+(ax=='x')*2)%6]; mid=ax=='y' and abs(u+w/2-15)<4.2
            lo=6.4 if mid else 0; n=9; 
            for k in range(n):
                a,b=pi*k/n,pi*(k+1)/n; p,q=u+w/2-cos(a)*w/2*.98,u+w/2-cos(b)*w/2*.98; face(c,[P(p,z+lo,.9*sin(a)),P(q,z+lo,.9*sin(b)),P(q,z+h,.9*sin(b)),P(p,z+h,.9*sin(a))],True)
                for e in(.08,.16,.8,.88):
                    if z+h*e>z+lo+.3: face('gold',[P(p,z+h*e,.9*sin(a)+.04),P(q,z+h*e,.9*sin(b)+.04),P(q,z+h*e+.35,.9*sin(b)+.04),P(p,z+h*e+.35,.9*sin(a)+.04)])
            hexa('page',P,u+.12,u+w-.12,z+h-.25,z+h-.05,-2.4,.3); hexa(c,P,u,u+.12,z+lo,z+h,-2.6,.1); hexa(c,P,u+w-.12,u+w,z+lo,z+h,-2.6,.1)
            hexa('g1',P,u+w/2-.35,u+w/2+.35,z+h*.4,z+h*.62,.86,.95); u+=w; i+=1
    box('bitumen',x0,x1-.3,y0+.3,y1,z+15.6,z+15.7)
    P=side('y',-4.2,4.2,y0,0); hexa('dark',P,.4,8,z,z+6,0,.3); hexa('shopg',P,.8,7.6,z,z+5.6,.3,.35); hexa('gold',P,0,8.4,z+5.9,z+6.7,0,2.8)
    for u in(.5,7.9): column('marble',-4.2+u,y0-2.3,z,z+5.9,.42)
    # 開いた本
    q=z+15.6; cx,cy=0,1.5; box('stone',-7,7,-4.5,7.5,q,q+1.6)
    B=lambda s,d,v,h:(cx+s*d,cy+v,h)
    for s in(-1,1):
        n=10; pr=[(11*i/n,q+3+3.1*sin(pi*(i/n)**.62)*(1-.25*i/n)+2.4*i/n) for i in range(n+1)]
        for (a,za),(b,zb) in zip(pr,pr[1:]):
            face('page',[B(s,a,-7.5,za),B(s,b,-7.5,zb),B(s,b,7.5,zb),B(s,a,7.5,za)],True); face('page',[B(s,a,-7.5,za),B(s,b,-7.5,zb),B(s,b,-7.5,zb-1.3),B(s,a,-7.5,za-1.3)]); face('bk0',[B(s,a,-7.9,za-1.3),B(s,b,-7.9,zb-1.3),B(s,b,-7.9,zb-1.8),B(s,a,-7.9,za-1.8)]); face('bk0',[B(s,a,-7.9,za-1.3),B(s,b,-7.9,zb-1.3),B(s,b,7.9,zb-1.3),B(s,a,7.9,za-1.3)])
        a,za=pr[-1]; face('page',[B(s,a,-7.5,za),B(s,a,7.5,za),B(s,a,7.5,za-1.3),B(s,a,-7.5,za-1.3)]); face('bk0',[B(s,a+.05,-7.9,za-1.2),B(s,a+.05,7.9,za-1.2),B(s,a+.05,7.9,za-1.8),B(s,a+.05,-7.9,za-1.8)])
        for k in range(8):
            v=-5.8+k*1.6
            for (a,za),(b,zb) in list(zip(pr,pr[1:]))[2:9-(k==7)*4]: face('dark',[B(s,a,v,za+.06),B(s,b,v,zb+.06),B(s,b,v+.5,zb+.06),B(s,a,v+.5,za+.06)])
    for x in(-5,5): spot(x,-6,q+13,2500,(1,.82,.55))
    for x in(-12,12): spot(x,-15,3,900,(1,.75,.42)); spot(19,x,3,900,(1,.75,.42))
def m5(F):
    """観覧車"""
    gnd(48,'pave'); ring(48,5.5,lambda x,y:tree(x,y,4.6,1.5,.15,800)); e=Vector((1,1,0)).normalized(); n=Vector((1,-1,0)).normalized(); C=Vector((-3,3,25.5)); r=21.5
    pt=lambda q,a,s:tuple(C+e*(q*cos(a))+Vector((0,0,q*sin(a)))+n*s); N=48; cs=('car0','ylw','blu','grn','prp','org')
    for s in(-1.3,1.3):
        for i in range(N): a,b=2*pi*i/N,2*pi*(i+1)/N; bar('white',pt(r,a,s),pt(r,b,s),.3); bar('white',pt(r*.86,a,s),pt(r*.86,b,s),.18); bar('white',pt(r*.86,a,s),pt(r,b if i%2 else a,s),.1,4)
        for i in range(16): a=2*pi*i/16; bar('white',tuple(C+n*s*1.6),pt(r*.86,a,s),.13); [ball('blA' if (i+k)%2 else 'blB',*pt(r*.86*k/7,a,s+.3),.3,8) for k in range(2,7)] if s>0 else 0
        for g in(-1,1): f=C+e*g*11+n*s*4.2; bar('blu',tuple(C+n*s*2),(f.x,f.y,.2),.75,10)
    for i in range(N): a=2*pi*i/N; ball(('neP','neC','neY')[i//2%3],*pt(r+.1,a,1.65),.42,8)
    for i in range(16): a=2*pi*i/16; x,y,z=pt(r+.2,a,0); m=cs[i%6]; bar('metal',pt(r,a,-1.3),pt(r,a,1.3),.12); lathe(m,x,y,[(.6,z-3.6),(1.5,z-3.3),(1.6,z-2.2)],14); lathe('shopg',x,y,[(1.5,z-2.2),(1.5,z-1.2)],14); lathe(m,x,y,[(1.75,z-1.2),(1.3,z-.6),(.15,z-.2),(0,z)],14)
    a=C+n*3; b=C-n*3; bar('gold',tuple(a),tuple(b),1.6,20); a=C+n*3.05; face('gold',[tuple(a+e*2.6*cos(k*pi/12)+Vector((0,0,2.6*sin(k*pi/12)))) for k in range(24)])
    cbox('white',3,-3,9,9,.17,1); box('stone',-12,-1,8,17,.1,.2)
    for x,y,m,s in((-13,-14,'awn',3.4),(13.5,-14,'blu',4.2),(14,12,'ylw',3.4)):
        lathe('white',x,y,[(s,.2),(s,3)],12,False)
        for i in range(12): g,h=2*pi*i/12,2*pi*(i+1)/12; face(m if i%2 else 'white',[(x+(s+.5)*cos(g),y+(s+.5)*sin(g),3),(x+(s+.5)*cos(h),y+(s+.5)*sin(h),3),(x,y,6.6)])
        lathe('gold',x,y,[(.15,6.4),(.1,7.6),(.4,8),(0,8.4)],10); spot(x,y-s-1,2,350,(1,.7,.4))
    for x in(-6,6): spot(x+3,-3+x,3,1500,(.6,.7,1))
def m6(F):
    """城"""
    T=24; box('sea',-T,T,-T,T,-.4,.1); box('stone',-T,T,-T,-22.6,-.4,.8); box('stone',22.6,T,-T,T,-.4,.8)
    def taper(m,a,b,c,d,z0,z1,k):
        L=[]
        for i in range(6): t=i/5; e=k*(1-t)**1.7; L.append((a-e,b+e,c-e,d+e,z0+(z1-z0)*t))
        for p,q in zip(L,L[1:]):
            A_=[(p[0],p[2]),(p[1],p[2]),(p[1],p[3]),(p[0],p[3])]; B=[(q[0],q[2]),(q[1],q[2]),(q[1],q[3]),(q[0],q[3])]
            for i in range(4): j=(i+1)%4; face(m,[(*A_[i],p[4]),(*A_[j],p[4]),(*B[j],q[4]),(*B[i],q[4])])
    taper('sand0',-17,17,-16,17,-.3,6,1.8); box('grass',-17,17,-16,17,5.9,6)
    for x0,x1,y0,y1 in((-17,17,-16,-15.2),(16.2,17,-16,17)): box('white',x0,x1,y0,y1,6,8); hip('kawara',x0,x1,y0,y1,8,.6,.35,.2)
    taper('sand0',-10.5,10.5,-8,12,6,13,2.6); w=[(9.6,-7.2,11.2,5),(8,-5.6,9.6,4.6),(6.3,-4,8,4.4),(4.6,-2.3,6.3,4.4)]; z=13; c=2
    for i,(a,y0,y1,h) in enumerate(w):
        core('white',-a,a,y0,y1,z,z+h); n=max(3,round(a*.75)); 
        for S,W,k in((side('y',-a,a,y0,y1),2*a,n),(side('x',-a,a,y0,y1),y1-y0,n)): facade(S,W,z,1,h,k,'white',ww=.42,sill=1.6,wh=1.7,fr='wood',mull=3,st='wood'); hexa('wood',S,0,W,z+.4,z+1,0,.06)
        z+=h; last=i==3; nx=w[i+1] if not last else None; ov=2.1
        if not last: sweep('kawara',-a,a,y0,y1,z,3,ov,a-nx[0]-.1); 
        else: sweep('kawara',-a,a,y0,y1,z,2.6,ov,1.6); gable('kawara','white',-a+1.4,a-1.4,y0+1.2,y1-1.2,z+2.2,3.6,.6)
        if i in(0,2): # 千鳥破風
            b=3.6 if i==0 else 2.6; gable('kawara','white',-b,b,y0-1.7,y0+2.4,z+.5,b*.75,.35,'y'); P=side('y',-b,b,y0-1.7,0); hexa('gold',P,b-.35,b+.35,z+.5+b*.3,z+.5+b*.52,.55,.7)
        if i==1: gable('kawara','white',a-2.4,a+1.7,c-3,c+3,z+.5,2.4,.35)
        for sx in(-1,1):
            for sy in(y0-ov,y1+ov): ball('gold',sx*(a+ov),sy,z+.25,.36,8)
        if not last: z+=2.2
    for s in(-1,1): # 金のしゃちほこ
        x=s*3; q=z+6.1; [ball('gold',x+s*.35*k*(k-2.2)*.45,c,q+k*.75,.75-.13*k,10) for k in range(5)]; face('gold',[(x+s*1.2,c,q+3),(x+s*.2,c,q+4.6),(x+s*1.4,c,q+4.1),(x+s*2.4,c,q+4.7),(x+s*2,c,q+3)])
    for x,y in((-14,-13),(-8,-13.2),(8,-13.2),(14,-12.6),(14.2,-5),(14.3,2),(14.2,9),(13.5,15),(-14,3),(-14,14)): tree(x,y,5.6,2.1,6,1300,'pk')
    box('red0',-2.2,2.2,-24,-16.5,2.4,2.9); [box('red0',s*2.2-.15,s*2.2+.15,-24,-16.5,3.5,3.8) for s in(-1,1)]; [cbox('red0',s*2.2,-23.6+k*1.7,.35,.35,-.3,4) for s in(-1,1) for k in range(5)]
    cbox('white',0,-15,7,3,2.8,9); box('wood',-1.7,1.7,-16.62,-16.5,2.9,6.6); sweep('kawara',-3.5,3.5,-16.5,-13.5,9,2.2,1,1.2)
    for x,y in((-9,-11),(9,-11),(13,-3),(13,8)): spot(x,y,8,2200,(1,.72,.42))
    for x in(-12,12): spot(x,-12.5,9,500,(1,.5,.7))
def m7(F):
    """灯台"""
    T=24; box('sea',-T,T,-T,T,-.3,.1); rr=random.Random(5); 
    for z0,z1,q in((-.3,3.2,17),(3.2,6.2,13.6)):
        n=26; o=[1+rr.uniform(-.1,.1) for _ in range(n)]; p=[1+rr.uniform(-.07,.05) for _ in range(n)]; a=lambda i,k,z,e:((q-e)*k[i%n]*cos(2*pi*i/n)-1,(q-e)*k[i%n]*sin(2*pi*i/n)+1,z)
        for i in range(n): face('rock',[a(i,o,z0,-1.6),a(i+1,o,z0,-1.6),a(i+1,p,(z0+z1)/2,0),a(i,p,(z0+z1)/2,0)]); face('rock',[a(i,p,(z0+z1)/2,0),a(i+1,p,(z0+z1)/2,0),a(i+1,o,z1,1),a(i,o,z1,1)])
        face('grass',[a(i,o,z1+.02,.9) for i in range(n)])
    leaves(1500,lambda:(lambda g,d:(-1+d*cos(g),1+d*sin(g),R.uniform(.1,1.1),.5))(R.uniform(0,2*pi),R.uniform(17.5,20.5)),.16,('spray',)*3)
    x,y,z=-1,2,6.2; lathe('stone',x,y,[(6.2,z),(6.2,z+1.6),(5.6,z+1.6)],32,False); prof=lambda t:5-2.3*t; H=33; b=z+1.6
    for i in range(7): lathe('white' if i%2 else 'red0',x,y,[(prof(i/7),b+H*i/7),(prof((i+1)/7),b+H*(i+1)/7)],40)
    for i in(1,3,5): g=-pi/4; u=prof((i+.5)/7)+.04; h=b+H*(i+.5)/7; cx,cy=x+u*cos(g),y+u*sin(g); face('g1',[(cx-.6*sin(-g),cy-.6*cos(g),h-1.1),(cx+.6*sin(-g),cy+.6*cos(g),h-1.1),(cx+.6*sin(-g),cy+.6*cos(g),h+1.1),(cx-.6*sin(-g),cy-.6*cos(g),h+1.1)])
    t=b+H; lathe('white',x,y,[(2.7,t-.8),(4.3,t),(4.3,t+.5),(0,t+.5)],32,False); lathe('railg',x,y,[(4.1,t+.5),(4.1,t+1.8)],32); lathe('dark',x,y,[(4.15,t+1.8),(4.15,t+1.95),(4,t+1.95)],32)
    lathe('white',x,y,[(2.6,t+.5),(2.6,t+1.6)],24); lathe('lens',x,y,[(1.5,t+1.6),(1.9,t+3.2),(1.5,t+5)],20); [bar('dark',(x+2.5*cos(k*pi/5),y+2.5*sin(k*pi/5),t+1.6),(x+2.5*cos(k*pi/5),y+2.5*sin(k*pi/5),t+5.4),.1) for k in range(10)]; lathe('red0',x,y,[(3.1,t+5.4),(2.4,t+6.8),(.8,t+7.8),(.5,t+8.4),(0,t+8.8)],24); lathe('gold',x,y,[(.12,t+8.6),(.05,t+11),(0,t+11)],8)
    h0=6.3; box('white',4.5,11,-5,0,h0,h0+3.4); gable('red0','white',4.5,11,-5,0,h0+3.4,2.4,.5); P=side('y',4.5,11,-5,0); [window(lambda u,w,n:P(u,w,n+.24),u,u+1.2,h0+1.1,h0+2.5,'dark',1,1) for u in(.8,4.4)]; hexa('wood',P,2.6,3.7,h0,h0+2.2,0,.08)
    spot(5,-7,9,600,(1,.7,.4)); spot(x+4,y-6,9,1600,(1,.75,.5)); spot(x+7,y-3,9,1200,(1,.75,.5))
    for a,c in((-9,-6),(-11,4),(7,8),(-4,-9)): tree(a,c,4.2,1.5,4 if abs(a)>10 else 5.6,700)
    face('white',[(15,-18,.8),(18.4,-18,1.1),(15.4,-18,8)]); hexa('wood',XYZ,13.4,18.8,-18.8,-17.2,.1,.9)
def m8(F):
    """遊技場（ネオンの大きな館）"""
    gnd(72,'pave'); ring(72,6.5,lambda x,y:palm(x,y,7.5)); Y=lambda a,b,c:side('y',a,b,c,0); X=lambda a,b,c:side('x',0,a,b,c)
    # 奥の高い館（弓なりの金色の塔）
    n=16; cx,cy=-32,32
    for f in range(17):
        z0=6+f*3; 
        for i in range(n):
            a,b=-pi/2+pi/2*(.02+.96*i/n),-pi/2+pi/2*(.02+.96*(i+1)/n); P=lambda r,g,z:(cx+r*cos(g),cy+r*sin(g),z); r=36
            face('gdgl' if (i+f*3)%5 else 'gdg2',[P(r,a,z0),P(r,b,z0),P(r,b,z0+2.4),P(r,a,z0+2.4)]); face('gold',[P(r+.25,a,z0+2.4),P(r+.25,b,z0+2.4),P(r+.25,b,z0+3),P(r+.25,a,z0+3)]); face('gold',[P(r+.25,a,z0+2.4),P(r+.25,b,z0+2.4),P(r,b,z0+2.4),P(r,a,z0+2.4)])
    for i in range(n):
        a,b=-pi/2+pi/2*(.02+.96*i/n),-pi/2+pi/2*(.02+.96*(i+1)/n)
        face('goldf',[P(r,a,57),P(r,b,57),P(24,b,57),P(24,a,57)]); face('neP',[P(r+.3,a,57),P(r+.3,b,57),P(r+.3,b,58.4),P(r+.3,a,58.4)])
    for a in(-pi/2+.03,-.03): bar('neP',P(r+.4,a,6),P(r+.4,a,58),.55); face('white',[P(r,a,6),P(24,a,6),P(24,a,57),P(r,a,57)])
    # 正面の館
    box('prpw',-28,14,-14,10,.17,11); box('prpw',-6,28,-14,26,.17,11); box('goldf',-28,14,-14,10,11,11.2); box('goldf',-6,28,-14,26,11,11.2)
    A,B=Y(-28,28,-14),X(28,-14,26)
    for P,W in((A,56),(B,40)):
        for z,m in((10.6,'neP'),(9.6,'neC'),(5.6,'neY')): hexa(m,P,0,W,z,z+.45,0,.35)
        k=int(W/4)
        for i in range(k): u=W*(i+.5)/k; hexa('shopg',P,u-1.5,u+1.5,.5,5,0,.12); hexa('gold',P,u-1.9,u-1.6,.3,5.5,0,.4); hexa(('neR','neG','neB')[i%3],P,u-1.2,u+1.2,6.8,8.9,.02,.15)
        hexa('gold',P,0,W,5.1,5.6,0,2.4); [ball('blA' if i%2 else 'blB',*P(W*(i+.5)/(k*3),5.3,2.5),.26,8) for i in range(k*3)]
    # 大きな回胴（7が3つ）
    s0,s1,q=-15,15,-17; box('red0',s0,s1,q,-5,.17,30); lathe
    n=12
    for i in range(n): a,b=pi*i/n,pi*(i+1)/n; m=(s0+s1)/2; rr=(s1-s0)/2; f=lambda g,y:(m-rr*cos(g),y,30+7*sin(g)); face('red0',[f(a,q),f(b,q),f(b,-5),f(a,-5)],True); face('red0',[f(a,q),f(b,q),(m,q,30)]); ball('blA' if i%2 else 'blB',*f(a,q-.2),.45,8)
    D=Y(s0,s1,q); hexa('gold',D,1.4,28.6,12,25.6,0,.7)
    for i in range(3): u=2.4+i*8.6; hexa('reel',D,u,u+7.8,12.9,24.7,.7,.9); word('7','neR7',s0+u+3.9,q-1.05,18.8,11.5)
    bulbs(D,1.1,28.9,11.6,26,.9,1.25,.34); hexa('dark',D,3,27,5.5,10.4,0,.5); word('JACKPOT','neY',0,q-.7,7.9,4.3); hexa('gold',D,8,22,.2,4.6,0,.3); hexa('shopg',D,9,21,.2,4.2,.3,.4); word('LUCKY','neW',0,q-.4,31.4,5)
    E=X(s1,q,-5); hexa('gold',E,3.6,8.4,13,17,0,1); bar('metal',(17,-11,15),(18.6,-11,25),.5,10); ball('neR',18.8,-11,26.4,2)
    for z,m in((3,'neC'),(8,'neP'),(22,'neC'),(27,'neP')): hexa(m,E,.5,11.5,z,z+.5,0,.2)
    # 塔の上の大きな看板(まっすぐこちらを向く)
    H=lambda u,z,k:(-7+(u+k)/math.sqrt(2),7+(u-k)/math.sqrt(2),z); hexa('dark',H,-25,25,59.5,76.5,-1.2,0); [bar('metal',H(u,57,-.6),H(u,60,-.6),.5) for u in(-18,-6,6,18)]; bulbs(H,-24.3,24.3,60.2,75.8,.2,1.6,.5); word('遊技場','neP',*H(0,68,.5),14.5,'c',.4)
    # サイコロ
    for x,y,s,g in((22,-22,5.4,.4),(28.5,-25.6,4.4,.1)):
        U=lambda a,b,c:(x+(a*cos(g)-b*sin(g))*s/2,y+(a*sin(g)+b*cos(g))*s/2,.2+(c+1)*s/2); hexa('white',U,-1,1,-1,1,-1,1)
        for fn,ps in((lambda a,b:U(a,b,1.012),((-.5,-.5),(.5,.5),(0,0),(-.5,.5),(.5,-.5))),(lambda a,b:U(a,-1.012,b),((-.45,.45),(0,0),(.45,-.45))),(lambda a,b:U(1.012,a,b),((-.45,-.45),(.45,.45)))):
            for a,b in ps: face('red0',[fn(a+.2*cos(k*pi/8),b+.2*sin(k*pi/8)) for k in range(16)])
    # 右の円い館と、コインの山、縦の看板
    lathe('prpw',19,14,[(8.6,11),(8.6,17),(9,17.2)],36,False); [lathe(m,19,14,[(8.8,z),(8.8,z+.6)],36) for z,m in((12,'neP'),(14.4,'neC'),(16.6,'neY'))]
    for i in range(24): a,b=2*pi*i/24,2*pi*(i+1)/24; face('red0' if i%2 else 'dark',[(19+9*cos(a),14+9*sin(a),17.2),(19+9*cos(b),14+9*sin(b),17.2),(19+5*cos(b),14+5*sin(b),19.4),(19+5*cos(a),14+5*sin(a),19.4)])
    lathe('gold',19,14,[(5,19.4),(4.4,20),(1.4,21),(.8,24),(1.6,24.6),(0,25.6)],28)
    for x,y,k in((-23,-23,7),(-19.4,-25,4),(-26.4,-25.4,3)): [lathe('gold',x+R.uniform(-.2,.2),y+R.uniform(-.2,.2),[(0,.2+i*.8),(2.1,.2+i*.8),(2.1,.9+i*.8),(0,.9+i*.8)],22,False) for i in range(k)]
    sx=-25; box('dark',sx-3.2,sx+3.2,-18,-16.4,.17,38); S=Y(sx-3.2,sx+3.2,-18); bulbs(S,.35,6.05,5,37.6,.15,1.2,.3); [word(c,m,sx,-18.35,z,5.6) for c,m,z in(('大','neY',32),('当','neP',25),('り','neC',18),('7','neR7',10.6))]; lathe('neY',sx,-17.2,[(0,38),(1.8,40),(0,42)],4,False)
    for x,y,p,c in((-12,-24,2600,(1,.35,.75)),(0,-25,3000,(1,.75,.35)),(14,-24,2600,(.3,.75,1)),(33,-6,2200,(1,.35,.8)),(33,10,2200,(.3,.8,1)),(4,-26,1500,(1,.6,.3)),(-20,2,2500,(1,.7,.3))): spot(x,y,8,p,c)
    box('awn',-3.5,3.5,-30,-17,.17,.24)
    for i in range(4): car(-22+i*14,-34.9,('car0','car1','car2','ylw')[i]); car(34.9,-18+i*13,('car1','ylw','car3','car0')[i],'y')
def cloud(F):
    rr=random.Random(8)
    for x,y,z,r in((0,0,3.2,2.7),(-2.7,-1.4,2.6,2),(2.7,1.6,2.7,2.1),(-4.4,-2.6,2,1.35),(4.5,3,2,1.4),(.9,-1.5,2.2,2),(-1.2,1.4,2.7,2),(1.6,.3,4.2,1.7),(-1.5,-.9,4,1.6)):
        ball('cloudm',x,y,z,r,28)
        for _ in range(9): a,b=rr.uniform(0,2*pi),rr.uniform(-.2,1); q=r*.86; ball('cloudm',x+q*cos(a)*math.sqrt(1-b*b),y+q*sin(a)*math.sqrt(1-b*b),z+q*b,r*rr.uniform(.28,.45),16)
def goods(P,u0,u1,z,n0,n1,k=26):
    """棚に並んだ品物"""
    for _ in range(k):
        u=R.uniform(u0,u1-.5); w=R.uniform(.3,.6); h=R.uniform(.3,.95); n=R.uniform(n0,n1-.3); hexa(R.choice(('bk0','bk1','bk2','bk3','bk4','ylw','org','white')),P,u,u+w,z,z+h,n,n+.35)
def stall(x,y,m):
    P=side('y',x-2.6,x+2.6,y,0); hexa('wood',P,0,5.2,.17,1.3,-2.6,0); goods(P,.2,5,1.3,-2.5,-.1,34)
    for u in(.1,5.0):
        for n in(-2.6,-.1): hexa('wood',P,u,u+.14,.17,4 if n<-1 else 3.4,n,n+.14)
    for i in range(8):
        a,b=-.3+i*.725,-.3+(i+1)*.725; c=m if i%2 else 'white'; face(c,[P(a,3.3,.7),P(b,3.3,.7),P(b,4.2,-2.9),P(a,4.2,-2.9)]); face(c,[P(a,2.9,.7),P(b,2.9,.7),P(b,3.3,.7),P(a,3.3,.7)])
    spot(x,y-.2,2.8,160,(1,.75,.42))
def m9(F):
    """お店。1階は明るい売り場、屋根の上に大きな買い物袋"""
    gnd(48); ring(48,5.5,lambda x,y:tree(x,y,5,1.6,.15,900)); z=.17; x0,x1,y0,y1=-14,13,-8,15; Y,X=side('y',x0,x1,y0,y1),side('x',x0,x1,y0,y1)
    core('brick',x0,x1,y0,y1,z,z+6); shop(Y,27,z,6,6,'woodg','gold','awn','woodg',door=2); shop(X,23,z,6,5,'woodg','gold','awn','woodg')
    for P,W,n in((Y,27,6),(X,23,5)):
        for b in range(n):
            if P is Y and b==2: continue
            for q in(.55,2,3.4): goods(P,b*W/n+.5,(b+1)*W/n-.5,z+q,-.16,.16,9)
    box('brick',x1-.5,x1+.03,y0-.03,y0+.5,z,z+6); cornice('gold',x0,x1,y0,y1,z+6,.35,.3); a=z+6.35
    t=block(x0,x1,y0,y1,a,2,4.2,7,6,'brick',ww=.44,wh=2.5,sill=.9,fr='white',trans=1,lintel='trim'); cornice('trim',x0,x1,y0,y1,t,.6,.7); hip('rfB',x0,x1,y0,y1,t+.6,4.4,.3,.55); q=t+5
    # 大きな買い物袋
    cx,cy=-.5,3.5; s=6.2; d=3.6; H=12; e=lambda f:s+.7*f
    G_=lambda a,b,c:(cx+a*(1+.1*c/H),cy+b*(1+.1*c/H),q+c); hexa('red0',G_,-s,s,-d,d,0,H); hexa('dark',G_,-s+.25,s-.25,-d+.25,d-.25,H-.05,H+.03)
    for v in(-d,d):
        L=[(cx+3.1*cos(pi*i/14)*1.1,cy+v*1.08,q+H-.6+5*sin(pi*i/14)) for i in range(15)]; [bar('gold',p,r,.34,8) for p,r in zip(L,L[1:])]
    f=lambda r,g,n:(cx+r*cos(g),cy-d*1.06-n,q+6+r*sin(g)); face('gold',[f(4,pi*i/24,.1) for i in range(48)]); face('goldf',[f(3.3,pi*i/24,.2) for i in range(48)]); K=lambda a,b,c:(cx+a,cy-d*1.06-c,q+6+b)
    # 袋のしるし（ブロック3つ）
    for a,b in((-1.5,-1.6),(.1,-1.6),(-.7,0)): hexa('white',K,a,a+1.4,b,b+1.4,.2,.75)
    g=lambda r,h,n:(cx+s*1.06+n,cy+r*cos(h),q+6+r*sin(h)); face('gold',[g(2.7,pi*i/24,.1) for i in range(48)])
    for x in range(-5,6): bar('metal',(x*2.6-.5,-8.1,z+7),(x*2.6-.5,-13,z+6.4),.03,4) if 0 else None
    for k,(p,r) in enumerate((((-14,-8.6),(-14,-17)),((13,-8.6),(13,-17)))):
        bar('dark',(r[0],r[1],z),(r[0],r[1],z+6.6),.13,8)
    L=[(-14+27*i/18,-17,z+6.5-1.1*sin(pi*i/18*1)) for i in range(19)]; [bar('dark',p,r,.04,4) for p,r in zip(L,L[1:])]; [ball('blA' if i%2 else 'blB',*(p[0],p[1],p[2]-.3),.3,8) for i,p in enumerate(L)]
    stall(-9.5,-12.2,'grn'); stall(8.6,-12.2,'org'); flag(x0+.8,y0+.8,t+.7,5,'gold'); flag(x1-.8,y0+.8,t+.7,5,'gold')
    for x in(-11,-3,5,11): spot(x,-10.5,4,420,(1,.76,.45))
    for y in(-4,4,11): spot(16,y,4,420,(1,.76,.45))
    spot(cx-3,cy-d-6,q+4,1500,(1,.82,.6)); spot(cx+s+6,cy,q+4,1100,(1,.82,.6)); planters(-4,4,-10.4,2)
def balloon(F):
    x=y=0; cs=('red0','white'); n=16; pr=[(.5,2.2),(1.6,3.6),(2.7,5.2),(3.2,6.8),(3,8.3),(2.2,9.6),(1.1,10.3),(0,10.5)]
    for i in range(n):
        for (r0,z0),(r1,z1) in zip(pr,pr[1:]): a,b=2*pi*i/n,2*pi*(i+1)/n; face(cs[i%2],[(r0*cos(a),r0*sin(a),z0),(r0*cos(b),r0*sin(b),z0),(r1*cos(b),r1*sin(b),z1),(r1*cos(a),r1*sin(a),z1)],True)
    lathe('gold',0,0,[(3.24,6.5),(3.26,7.1)],32); cbox('wood',0,0,1,1,0,.8); cbox('gold',0,0,1.1,1.1,.8,.92); [bar('dark',(a*.45,b*.45,.9),(a*.42,b*.42,2.3),.03,4) for a in(-1,1) for b in(-1,1)]; ball('blA',0,0,1.6,.18,8); spot(0,0,2.6,90,(1,.6,.25))
DEF.update({'balloon':balloon,'m9':m9,'m1':m1,'m2':m2,'m3':m3,'m4':m4,'m5':m5,'m6':m6,'m7':m7,'m8':m8,'cloud':cloud})
SIZE.update({**{f'm{i}':48. for i in range(1,10)},'m8':72.,'cloud':12.,'balloon':12.})
