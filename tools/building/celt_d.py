"""毎日の建物の残り8種類。celt.py から読み込む"""
def yard(y=-7.9,g0=7,g1=10.2,h=.85):
    Q=side('y',-8.6,8.6,y,0); drywall(Q,0,g0,h); drywall(Q,g1,17.2,h); drywall(side('x',0,8.6,y,8.6),0,8.6-y-.1,h)
def cone(x,y,r,z,h,roof='thatch',o=.9,th=.5,n=40):
    """丸い茅の屋根。軒は厚く、てっぺんに結び目"""
    k=h/r; e=r+o; b=z-o*k*.8; rev('beam',x,y,[(r*.9,b),(e,b)],n); rev(roof,x,y,[(e-.1,b),(e,b+th),(e*.72,b+th+(h+o*k*.8)*.31),(e*.4,b+th+(h+o*k*.8)*.63),(.5,b+th+(h+o*k*.8)*.95),(0,b+th+(h+o*k*.8))],n)
    q=b+th+(h+o*k*.8); rev('oldg',x,y,[(.5,q-.35),(.55,q-.1),(.2,q+.1),(.3,q+.5),(.08,q+.9),(0,q+1.5)],12)
def c3a(F):
    """石の長屋。三軒が並び、一軒ずつ高さが違う"""
    grnd(); z=.2; y0,y1=-3,3.8
    for i,(a,b,h,wl) in enumerate(((-8,-2.8,5.2,'rub'),(-2.8,2.6,6.4,'lime'),(2.6,7.8,5.6,'rub'))):
        d=(0,-.7,0)[i]; Y,X=hall(a,b,y0+d,y1,z,z+h,wl); W=b-a; archdoor(Y,W*.32,z,1.25,2.4,True); arch(Y,W*.72,z+.9,1.2,1.6,ptd=False,mull=1,bars=2); [arch(Y,W*u,z+h-2.2,.85,1.4,mull=1,bars=1) for u in(.3,.72)]
        groof('slate' if i!=1 else 'thatch',wl,a,b,y0+d,y1,z+h,4.4,.35 if i!=1 else .55,th=.2 if i!=1 else .5,step=i!=1,sag=0 if i!=1 else .3); climb(Y,W,z,z+h-.6); path(a+W*.32-.6,a+W*.32+.6,-9.7,y0+d)
        lantern(*Y(W*.52,z+2.7,.4),None)
    S=side('x',2.6,7.8,y0,y1); [arch(S,u,z+1,.95,1.6,mull=1,bars=2) for u in(1.7,5)]; arch(S,3.4,z+5.2,1,2,mull=1,bars=2,glass='stain'); climb(S,6.8,z,z+5)
    [chim(x,1.2,z+8,z+t) for x,t in((-7.2,11.4),(-2.8,12.2),(2.7,12.6),(6.9,11.8))]
    Q=side('y',-8.6,8.6,-7.9,0); [drywall(Q,a,b) for a,b in((0,1.5),(3.2,6.6),(8.3,12.1),(13.8,17.2))]; drywall(side('x',0,8.6,-7.9,8.6),0,16.4); [heath(x,-6.2,.7) for x in(-4.6,1.4,6.2)]; barrel(-7.4,-3.8); oak(-6,7.4,6,2.1); flowers(-3,-1.4,-6,-4.6); zone()
def c3c(F):
    """丸屋根の集会所"""
    grnd(); z=.2; r=6.1; rev('dry',0,.6,[(7.3,.1),(7.2,.5),(0,.5)],40); z=.5; rev('rub',0,.6,[(r*1.05,z),(r,z+1),(r,z+3.9)],48); rev('ash',0,.6,[(r,z+3.5),(r+.22,z+3.6),(r+.22,z+3.9)],48)
    for i in range(16):
        a=2*pi*i/16+CAM; P=PL(r*cos(a),.6+r*sin(a),a)
        if i==14: archdoor(P,0,z,1.9,3.1,True,n0=.02)
        elif i%2: hexa('ash',P,-.25,.25,z,z+3.5,-.1,.35)
        else: arch(P,0,z+1,1.15,2.1,mull=1,bars=2,glass='stain',n0=.02)
        if LV in(2,3): climb(P,2.2,z,z+3.4)
    cone(0,.6,r,z+4.1,7.4); a=CAM-pi/4; P=PL((r+1)*cos(a),.6+(r+1)*sin(a),a)
    for s in(-1,1): x,y,_=P(s*1.7,0,1.1); slab_(x,y,3.3,1.1,CAM,True,z=.3)
    path(-1,1,-9.7,-6.3); yard(); oak(-7.2,7.2,5.6,2); oak(7.6,7.4,5.2,1.8); heath(-6.8,-6.2,1); heath(6.6,-6.2,1); barrel(6.4,-4); zone()
def c4b(F):
    """石の風車"""
    grnd(); z=.3; box('rock',-6.6,6.6,-5.4,6.8,.1,.5); T=13; cx,cy=.6,1
    rev('rub',cx,cy,[(5,z),(4.6,z+2),(3.5,T)],44); rev('ash',cx,cy,[(3.5,T-.5),(3.85,T-.1),(3.85,T+.2),(0,T+.2)],44); rev('ash',cx,cy,[(4.7,4.9),(5.6,5.1),(5.6,5.35),(4.2,5.35)],44)
    for i in range(22): a=2*pi*i/22; x,y=cx+5.4*cos(a),cy+5.4*sin(a); bar('beam',(x,y,5.3),(x,y,6.3),.07,5); b=a+2*pi/22; bar('beam',(x,y,6.25),(cx+5.4*cos(b),cy+5.4*sin(b),6.25),.07,5); c=PL(cx+4.4*cos(a),cy+4.4*sin(a),a); bar('beam',c(0,3.4,0),c(0,5.05,1),.1,5)
    q=lambda h:4.6-(h-2)/(T-2)*1.1
    for a,h,w,t in((-pi/2-.3,7,1,2),(-pi/2-.3,10.2,.8,1.6),(-.15,7,1,2),(-.15,10.2,.8,1.6),(-.15,2,1,1.9)): arch(PL(cx+q(h)*cos(a),cy+q(h)*sin(a),a),0,h,w,t,mull=1,bars=2,n0=.05)
    a=-pi/2; archdoor(PL(cx+4.9*cos(a),cy+4.9*sin(a),a),0,z+.1,1.8,3.1,True,n0=.0); [climb(PL(cx+4.65*cos(a),cy+4.65*sin(a),a),2,z,7) for a in(-2.1,-1.1,-.7,-.3,.1)]
    rev('slate',cx,cy,[(4.1,T+.15),(3.5,T+1.6),(2.2,T+3.6),(.1,T+6)],40); rev('oldg',cx,cy,[(.2,T+5.7),(.3,T+6.2),(.1,T+6.7),(.07,T+10.6),(0,T+11.2)],10)
    P=PL(cx+4.3*cos(CAM),cy+4.3*sin(CAM),CAM); hz=T+1.3; bar('beam',P(0,hz,-2),P(0,hz,1),.35,10); rev('oldg',*P(0,0,1.1)[:2],[(.01,hz-.5),(.5,hz),(.01,hz+.5)],12)
    for k in range(4): # 羽根
        t=k*pi/2+.6; D=lambda s,w,n=0:P(s*cos(t)-w*sin(t),hz+s*sin(t)+w*cos(t),.9+n); bar('beam',D(0,0),D(9,0),.17,6)
        for i in range(9): bar('beam',D(1.8+i*.88,0),D(1.8+i*.88,1.9),.05,4)
        for w in(1.0,1.9): bar('beam',D(1.8,w),D(8.85,w),.05,4)
        face({2:'leaf2',3:'he2',4:'sl4',5:'oldg'}.get(LV,'lime'),[D(1.8,.08,-.06),D(8.85,.08,-.06),D(8.85,1.86,-.06),D(1.8,1.86,-.06)])
    Y,X=hall(-8,-3.2,-1.6,4.6,.2,3.2); arch(Y,2,1.2,1,1.4,ptd=False,mull=1,bars=1); groof('thatch','rub',-8,-3.2,-1.6,4.6,3.2,3,.5,'y',.45,sag=.25)
    path(-.4,1.6,-9.7,-3.8); yard(-8.2,7.8,10.6); [barrel(4.8+i*.9,-5) for i in range(2)]; oak(-7,7.4,5.6,2); heath(-6.6,-6,1); heath(6.8,-6.4,1); zone()
def c4c(F):
    """写本の館。直角に折れた館と、角の丸い塔"""
    grnd(); z=.3; H=7.4; A=(-7.6,.6,.2,6.4); B=(.2,7.2,-5.4,6.4)
    Y,_=hall(*A,z,H); P,Q=hall(*B,z,H+1.2); [arch(Y,u,z+1.1,1.25,4.6,mull=1,bars=4,glass='stain') for u in(1.6,3.9)]; [buttress(Y,u,z,H-.3,.7,.9) for u in(.5,2.75,5)]
    [arch(Q,u,z+1.2,1.3,2.4,mull=1,bars=2) for u in(1.7,4.6,7.5,10.2)]; [arch(Q,u,z+4.9,1.1,2.4,mull=1,bars=2) for u in(1.7,4.6,7.5,10.2)]; [buttress(Q,u,z,H+.6,.7,.9) for u in(.4,3.15,6.05,8.9,11.4)]
    arch(P,3.5,z+4.7,2.6,5.6,mull=2,bars=4,glass='stain'); archdoor(P,3.5,z,1.8,3.3,True); climb(Y,8,z,H); climb(Q,11.8,z,H); climb(P,7,z,H-1)
    groof('slate','rub',*A,H,6,.4,step=True); groof('slate','rub',*B,H+1.2,7.4,.4,'y',step=True); spiral(P,3.5,H+5.6,.9,'oldg',.2)
    tower(-.2,-4.2,2.2,z,14.6,7,wins=((-pi/2-.3,2,.8,1.7),(CAM,10.4,.9,2.1),(-pi/2-.4,10.4,.9,2.1),(-pi/2-.3,6.2,.8,1.8)))
    rev('verd',3.7,2.4,[(.8,H+8),(.8,H+9.3),(1.1,H+9.4),(.5,H+10.5),(.08,H+12.4),(0,H+12.4)],8); path(2.8,4.6,-9.7,-5.4); drywall(side('y',-8.6,8.6,-8,0),0,10.6); drywall(side('y',-8.6,8.6,-8,0),13.6,17.2); oak(-5.4,-4.2,5.6,2.1); slab_(-2.8,-5.6,2.4,1.1,CAM,True); heath(-7.4,-6.6,.9); oak(-7.6,8,5.2,1.8); zone()
def c5a(F):
    """見張りの塔。高い丸い塔と、足もとの館"""
    grnd(); z=.3; rev('rock',-.6,1.4,[(7,.1),(6.4,.9),(0,.9)],24); T=23; X0,Y0=-1.2,1.6
    A=(-.6,6.8,-2.8,4.4); Y,X=hall(*A,z,6.4); [arch(X,u,z+1.4,1.2,3,mull=1,bars=3,glass='stain') for u in(1.7,5.5)]; archdoor(Y,4.7,z,1.7,3.1,True); arch(Y,6.6,z+3.4,.8,1.5); groof('slate','rub',*A,6.4,5.8,.4,step=True); arch(X,3.6,7,1.1,2.2,mull=1,bars=2); climb(X,7.2,z,6); climb(Y,7,z,5)
    tower(X0,Y0,3.5,z,T,9,wins=[(a,h,.95,2.1) for h in(4,8.5,13,17.4) for a in((-pi/2-.35+(h>9)*.15,) if h<9 else (-pi/2-.3,-.25))]+[(CAM,15,.95,2.1),(CAM,20,1.1,2.4),(-pi/2-.3,20,1.1,2.4),(-.25,20,1.1,2.4)])
    [rev('ash',X0,Y0,[(3.55,h),(3.75,h+.15),(3.75,h+.4),(3.55,h+.5)],44) for h in(7.4,12,19)]
    if LV in(2,3): [climb(PL(X0+3.6*cos(a),Y0+3.6*sin(a),a),2,z,15) for a in(-2.5,-2,-1.5)]
    tower(-5.6,-1.6,1.7,z,8.6,4.6,wins=((-pi/2,4.8,.7,1.5),(CAM,5.6,.7,1.5))); drywall(side('y',-5.4,-1.2,-2.2,0),0,4,2.6)
    path(3.1,5.1,-9.7,-2.8); yard(-7.9,11,14.4); oak(-7.2,7.4,6,2.1); slab_(-3.6,-6,2.8,1.2,CAM,True); heath(-6.8,-6.4,1); heath(1,-6.4,.9); oak(7.6,7.6,5,1.7); zone()
def c5b(F):
    """市の館。1階は開いた石のアーチ、上は木組み"""
    grnd(); z=.3; x0,x1,y0,y1=-7.6,7.4,-4.8,6; box('cob',-8.2,8,-5.4,6.6,.1,.35); Y,X=hall(x0,x1,y0,y1,z,z+5)
    for P,W,n in((Y,15,5),(X,10.8,4)):
        for i in range(n):
            u=W*(i+.5)/n; arch(P,u,z,W/n-.95,4.2,glass='shopg',t=.35,n=.3,mull=2,bars=3) if not(P is Y and i==2) else archdoor(P,u,z,2.1,4,True)
            if not(P is Y and i==2):
                a,b=u-W/n/2+.3,u+W/n/2-.3; c={1:('grnp','lime'),2:('leaf2','lime'),3:('he1','lime'),4:('sl4','lime'),5:('wine','oldg')}[LV or 1]
                for k in range(6): s,t=a+(b-a)*k/6,a+(b-a)*(k+1)/6; face(c[k%2],[P(s,z+3.5,.3),P(t,z+3.5,.3),P(t,z+2.7,1.7),P(s,z+2.7,1.7)]); face(c[k%2],[P(s,z+2.7,1.7),P(t,z+2.7,1.7),P(t,z+2.35,1.7),P(s,z+2.35,1.7)])
    a,b,c,d=x0-.5,x1+.5,y0-.5,y1+.5; t=z+5; box('beam',a,b,c,d,t,t+.3); box('lime',a,b,c,d,t+.3,t+4.4); P,Q=side('y',a,b,c,d),side('x',a,b,c,d); timber(P,b-a,t+.2,t+4.4,10,(1,4,5,8)); timber(Q,d-c,t+.2,t+4.4,7,(1,3,5))
    for p,W,n,L in((P,(b-a)/10,10,(1,4,5,8)),(Q,(d-c)/7,7,(1,3,5))): [window(lambda u,v,k,p=p:p(u,v,k+.24),W*(i+.5)-.55,W*(i+.5)+.55,t+1.2,t+3.3,'beam',1,2) for i in L]
    h=t+4.4; groof('slate','lime',a,b,c,d,h,7,.6)
    for u,w in((-5,3.6),(0,4.6),(5,3.6)): # 正面の三つの破風
        e=(u-w/2,u+w/2,c-.25,c+4.6); D=side('y',*e); box('lime',*e,h-.3,h+1.4); timber(D,w,h-.2,h+1.4,2,(0,1)); arch(D,w/2,h,1.1,1.9 if u else 2.4,ptd=False,mull=1,bars=2); groof('slate','lime',*e,h+1.4,w*.85,.35,'y',.16); 
        if not u: spiral(D,w/2,h+3.2,.75,'oldg',.12)
    arch(Q,(d-c)/2,h+1,1.6,3,mull=1,bars=3,glass='stain'); climb(X,10.8,z,z+4.8); climb(Q,d-c,t,t+4.2) if LV==2 else 0; chim(-6.4,3.6,h+2,h+8.4); chim(6,3.6,h+2,h+8.4)
    rev('verd',0,.6,[(1.1,h+6),(1.1,h+8.6),(1.5,h+8.7),(.6,h+10.2),(.08,h+12.6),(0,h+12.6)],8); path(-1.2,1.2,-9.7,-5.4); [barrel(x,-6.6) for x in(-3.4,-2.4,3.2)]; [cbox('oakd',x,-7.2,2,1.1,.8,.95) or [cbox('beam',x+s*.8,-7.2,.14,.9,.15,.8) for s in(-1,1)] for x in(-6,6)]; [[cbox('wine' if i%2 else 'gorse',x-.7+i*.35,-7.2+.2*(i%3-1),.26,.26,.95,1.18) for i in range(5)] for x in(-6,6)]; oak(-8,8,5.4,1.8); zone()
def c6a(F):
    """双子塔の館"""
    grnd(); z=.4; box('rock',-8,8,-6,7.2,.1,.5); T=22
    A=(-5.4,5.4,-1.6,5.6); Y,X=hall(*A,z,11.5); arch(Y,5.4,z+4.6,3,6,mull=3,bars=5,glass='stain'); archdoor(Y,5.4,z,2.3,3.9,True); [arch(X,u,h,1.1,2.4,mull=1,bars=2) for u in(5.2,) for h in(2,6.6)]; groof('slate','rub',*A,11.5,7,.4,step=True); climb(X,7.2,z,10)
    for s in(-1,1): tower(s*5.4,-2.6,2.75,z,T+(s<0)*1.2,8.6,wins=[(a,h,.95,2.2) for h in(3,7.4,11.8) for a in((-pi/2,CAM+.45) if s>0 else (-pi/2,))]+[(a,T-4.4,1.1,2.6) for a in(-pi/2-.4,CAM,.0)]); [rev('ash',s*5.4,-2.6,[(2.8,h),(2.98,h+.15),(2.98,h+.4),(2.8,h+.5)],36) for h in(6.4,11,16)]
    if LV in(2,3): [climb(PL(s*5.4+2.85*cos(a),-2.6+2.85*sin(a),a),1.8,z,12) for s in(-1,1) for a in(-1.9,-1.2,-.5)]
    B=(-3.2,3.2,-3.8,-1.6); D=side('y',*B); zb=13.6; box('rub',*B,zb,zb+3.6); box('ash',-3.3,3.3,-3.95,-1.5,zb-.3,zb); [arch(D,u,zb+.6,1,2.4,mull=1,bars=2) for u in(1.3,3.2,5.1)]; crenrow(D,6.4,zb+3.6); [bar('ash',(s*3,-3.7,zb-2.4),(s*1.2,-3.7,zb-.2),.3,4) for s in(-1,1)]
    tower(5,5,1.9,z,15,6,wins=((CAM,11.4,.8,1.9),(.0,11.4,.8,1.9),(.0,6,.7,1.6))); banner(Y,2.9,10.4,1.1,2.4); spiral(D,3.2,zb+4.1,.5,'oldg',.2)
    steps(side('y',-1.5,1.5,-1.6,0),0,3,.15,.45,3,.42); path(-1.4,1.4,-9.7,-4); yard(-8.3,7,10.2,1.1); oak(-7.8,8,5.4,1.8); heath(-3.2,-7,.9); heath(3.4,-7,.9); slab_(-8,-7,2,1,CAM,True); zone()
def c6b(F):
    """星見の塔。段々に細くなる塔の上に、緑青の丸天井"""
    grnd(); z=.4; rev('rock',0,.8,[(8.6,.1),(8,1),(0,1)],26); z=1
    L=((6.6,1,8),(5.2,8,16.4),(3.9,16.4,24)); cy=.8
    for j,(r,a,b) in enumerate(L):
        rev('rub',0,cy,[(r*1.05,a),(r,a+1.4),(r,b)],52); rev('ash',0,cy,[(r,b-.9),(r+.45,b-.4),(r+.45,b),(0,b)],52); k=int(r*2.5)
        for i in range(k): P=PL((r+.45)*cos(2*pi*i/k),cy+(r+.45)*sin(2*pi*i/k),2*pi*i/k); hexa('rub',P,-.42,.42,b,b+1,-.4,0); hexa('ash',P,-.47,.47,b+1,b+1.12,-.45,.05)
        n=(12,10,8)[j]
        for i in range(n):
            a_=-pi/2+2*pi*i/n; P=PL(r*cos(a_),cy+r*sin(a_),a_)
            if j==0 and i==0: archdoor(P,0,z,2,3.8,True,n0=.06); arch(P,0,a+4.6,1,1.8,bars=1,n0=.04)
            else: arch(P,0,a+(1.6 if j==0 else 2.2),1.35,4.3,mull=1,bars=4,glass='stain',n0=.06)
            a_+=pi/n; P=PL(r*cos(a_),cy+r*sin(a_),a_); buttress(P,0,a,b-.5,.6,.9)
            if j<2: climb(P,2.6,a,b-1)
    r=3; t=24; rev('ash',0,cy,[(3.1,t),(3.1,t+1.6),(3.5,t+1.7),(3.5,t+2)],44); D=[(3.4*cos(i*pi/16),t+2+3.6*sin(i*pi/16)) for i in range(9)]; m={2:'leaf1',3:'he1',4:'loch',5:'oldg'}.get(LV,'verd'); rev(m if LV not in(4,) else 'sl4',0,cy,D,44,True)
    for i in range(12): a=2*pi*i/12; [bar('oldg',((p+.05)*cos(a),cy+(p+.05)*sin(a),q),((u+.05)*cos(a),cy+(u+.05)*sin(a),v),.06,4) for (p,q),(u,v) in zip(D,D[1:])]
    P=PL(0,cy,CAM+1.25); q=t+4.2; bar('oldg',P(0,q,1.2),P(0,q+3.2,5.2),.42,14); bar('beam',P(0,q+2.2,4),P(0,q+2.5,4.35),.5,14); rev('oldg',0,cy,[(.35,t+5.5),(.2,t+6.4),(.4,t+6.8),(.06,t+7.2),(0,t+8.4)],12)
    for h in(.0,.8): O=[(1.35*cos(i*pi/14),1.35*sin(i*pi/14)) for i in range(28)]; [bar('oldg',(u*(1 if h else .3),cy+u*(0 if h else .95),t+8.6+v),(p*(1 if h else .3),cy+p*(0 if h else .95),t+8.6+w),.07,4) for (u,v),(p,w) in zip(O,O[1:]+O[:1])]
    path(-1.2,1.2,-9.7,-6.4); yard(-8.6,7,10.2,1); oak(-8,8,5,1.7); slab_(-7.6,-6.6,2.6,1.2,CAM,True); slab_(6.6,-7.4,2.2,1.1,CAM,True); heath(-4.8,-7.8,.8); heath(4,-7.8,.8); zone()
DEF.update({'3a':c3a,'3c':c3c,'4b':c4b,'4c':c4c,'5a':c5a,'5b':c5b,'6a':c6a,'6b':c6b})
