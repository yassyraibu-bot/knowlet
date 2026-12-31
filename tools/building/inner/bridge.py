"""橋の中の絵。python bridge.py -- - 出力先 名前 サンプル 1mの画素数
名前: girB girF（橋桁の奥、手前）towB towF（塔）clfL clfR（岸）barge（舟）cart w1 w1r w2 w2r（馬車。6コマの横並び）bg（湖と空。最後の数は幅）"""
import sys,os; exec(compile(open(os.path.dirname(os.path.abspath(sys.argv[0]))+'/base.py',encoding='utf8').read(),'base.py','exec'))
K=float(A[4]); TH=math.radians(13); AZ=math.radians(24); r.image_settings.color_mode='RGBA'
def sprite(w_,h,cz,cx=0,cy=0):
    """正投影。右へ行くほど遠い。w_,h は m。画面の中心に (cx,cy,cz) が来る"""
    r.film_transparent=True; cam.type='ORTHO'; cam.ortho_scale=max(w_,h); cam.clip_end=900; r.resolution_x=round(w_*K); r.resolution_y=round(h*K); co.rotation_euler=(pi/2-TH,0,-AZ); d=300; co.location=(cx-d*cos(TH)*sin(AZ),cy-d*cos(TH)*cos(AZ),cz+d*sin(TH))
for q in winl.node_tree.nodes:
    if q.type=='BSDF_PRINCIPLED': q.inputs['Emission Strength'].default_value=1.1
def light(e=3.3): amb((.72,.82,.86),.62); sun((-.62,-.55,.55),e,(1,.88,.7),.06); sc.view_settings.exposure=.1
oakx=wood('oakx','6d4d31','x',.6,.8); oaky=wood('oaky','7d6547','y',.6,.85); oakz=wood('oakz','6a4a2f','z',.6,.8); oakd=wood('oakd','4a3423','x',.6,.8)
def beam(m,p,q,wd=.35,dp=.35,bev=.03):
    p,q=Vector(p),Vector(q); L=(q-p).length; o=box(m,-L/2,L/2,-wd/2,wd/2,-dp/2,dp/2,bev); o.location=(p+q)/2; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(q-p).normalized().to_track_quat('X','Z'); return o
def rail(y):
    """欄干。柱と、交差した木、鉄の帽子"""
    box(oakx,-6,6,y-.14,y+.14,1.28,1.5,.05); box(oakx,-6,6,y-.09,y+.09,.18,.32,.03)
    for i in range(5): x=-6+i*3; e=0 if 0<i<4 else (.2 if i==0 else -.2); box(oakz,x+e-.17,x+e+.17,y-.18,y+.18,-.3,1.75,.05); box(blki,x+e-.21,x+e+.21,y-.22,y+.22,1.72,1.84,.03)
    for i in range(4): a,b=-6+i*3+.2,-3+i*3-.2; beam(oakd,(a,y,.3),(b,y,1.3),.12,.13); beam(oakd,(a,y+.02,1.3),(b,y+.02,.3),.12,.13)
def girder(front):
    if front: rail(-7.05); return
    u=-6
    while u<5.99: w_=min(6-u,R.uniform(.42,.6)); box(oaky,u+.015,u+w_-.015,-6.95+R.uniform(-.08,.08),6.95,-.35,R.uniform(-.03,.02),.03); u+=w_
    for y in(-3.9,-2.1,2.1,3.9): box(oakd,-6,6,y-.14,y+.14,0,.05,.02)
    rail(7.05); bow=lambda x:-1.05-3.5*(1-(x/6)**2)
    for y in(-6.9,6.9):
        box(oakx,-6,6,y-.35,y+.35,-1.15,-.35,.05); P=[(x,y,bow(x)) for x in[-6+i*.5 for i in range(25)]]
        for a,b in zip(P,P[1:]): beam(oakd,a,(b[0]+.03,b[1],b[2]),.5,.42,.04)
        for x in(-4,-2,0,2,4): box(oakz,x-.15,x+.15,y-.17,y+.17,bow(x),-1.05,.03)
        for a,b in((-4,-2),(-2,0),(2,0),(4,2)): beam(oakd,(a,y+.03,-1.15),(b,y+.03,bow(b)+.15),.18,.2)
        for x in(-5.75,5.75): box(blki,x-.25,x+.25,y-.42,y+.42,-1.3,-.28,.03)
    # 横の梁に金の組みひも、まんなかに三つの渦
    plait(gold,-5.4,-.95,-1.05,-.45,14,2,.055,-7.29); plait(gold,.95,5.4,-1.05,-.45,14,2,.055,-7.29)
    o=lathe(oakd,[(.95,0),(.95,.16),(.82,.2),(0,.2)],48); o.rotation_euler=(pi/2,0,0); o.location=(0,-7.2,-.95); ring(gold,0,-.95,-7.42,.84,.05); spiral3(gold,0,-7.45,-.95,.72,.07)
    for x in(-4.5,-1.5,1.5,4.5): box(oakd,x-.2,x+.2,-6.8,6.8,-1.0,-.35,.03)
TX,TY=0,9.2
def tower(front):
    st=stone('tw','9f998a',.62,.4); cs=carved('tc','aaa392',.32); rk=stone('trk','74726a',.16,.55,str_=1)
    def leg(y):
        lath(rk,[(7.4,-40),(7.0,-31),(6.0,-28.5),(4.6,-26.8),(0,-26.5)],0,y,0,48)
        lath(st,[(4.4,-28),(3.9,-24),(3.35,-10),(3.1,10),(2.95,40)],0,y,0); [lath(cs,[(q-.05,z-.3),(q+.3,z-.15),(q+.3,z+.25),(q-.05,z+.4)],0,y,0) for q,z in((3.45,-9),(3.1,11),(3.0,27))]
        lath(cs,[(2.9,39.2),(3.5,40.2),(3.6,41.4),(3.1,41.5)],0,y,0); lath(slate2,[(4.0,41.1),(3.7,41.6),(1.9,45.4),(.6,48.2),(0,49.4)],0,y,0,30); lath(gold,[(.2,48.6),(.16,49.3),(.42,49.8),(.12,50.3),(0,50.9)],0,y,0,20)
        braid(gold,lambda t,s,o:((3.42+.08*o)*cos(t),y+(3.42+.08*o)*sin(t),11.05+.2*s),18,.075,1000); braid(gold,lambda t,s,o:((3.62+.07*o)*cos(t),y+(3.62+.07*o)*sin(t),40.8+.26*s),18,.08,1000)
        for z in(-16,-1,18,32):
            a=set(sc.objects); q=3.0 if z>10 else 3.35 if z>-10 else 3.7; prism(cs,[(-.75,z-.2),(.75,z-.2),(.75,z+1.9),(.45,z+2.6),(0,z+2.95),(-.45,z+2.6),(-.75,z+1.9)],[],-.3,.2,.05); prism(winl,[(-.42,z+.1),(.42,z+.1),(.42,z+1.8),(.25,z+2.2),(0,z+2.45),(-.25,z+2.2),(-.42,z+1.8)],[],-.36,.1,.01)
            for an in(-AZ,): parent([o for o in sc.objects if o not in a],(q*sin(an),y-q*cos(an),0),an)
    slate2=slatem('sl2','586168',.8,.5)
    if front: leg(-9.2); return
    leg(9.2)
    # 2本の塔をつなぐ石の壁。道はとがったアーチをくぐる。面は x の向き
    hw,ac,sp=5.9,1.6,6.5; R_=hw+ac; t1=math.acos(ac/R_); r_=[(-ac+R_*cos(t1*i/20),sp+R_*sin(t1*i/20)) for i in range(21)]; ar=r_+[(-a,b) for a,b in r_[-2::-1]]
    a=set(sc.objects); prism(st,[(-7.2,-6),(7.2,-6),(7.2,21),(-7.2,21)],[([(hw,-7)]+ar+[(-hw,-7)])[::-1]],-1.3,1.3,.06); 
    for q,rad in((0,.42),(.9,.2)): tube(cs,[(p[0]*(1+q/7),-1.35,p[1]+q*.7) for p in ar],rad)
    [box(cs,-7.3,7.3,-1.6,1.6,z,z+.55,.06) for z in(20.8,)]; [box(st,-6.9+i*2.3,-6.9+i*2.3+1.3,-1.3,1.3,21.3,22.8,.05) for i in range(7)]; ring(gold,0,17.6,-1.45,1.35,.1); spiral3(gold,0,-1.5,17.6,1.15,.12)
    parent([o for o in sc.objects if o not in a],(0,0,0),-pi/2)
def rock(side):
    """岸の崖。side=1 で水が右"""
    N,Mz=420,240; v=[]; ex=lambda t:14+9*t**1.2
    for j in range(Mz+1):
        t=j/Mz
        for i in range(N+1):
            s=i/N*110; X=ex(t)
            if s<58: x=-58+X+s; y=-13-15*t**1.2; nx,ny=0,-1
            else: q=(s-58); a=min(q/9,1)*pi/2; x=X+9*sin(a)*.6; y=-13-15*t**1.2+9*(1-cos(a))+max(0,q-9); nx,ny=sin(a),-cos(a)
            p=Vector((x*.09,y*.09,-t*3.2)); vd=noise.voronoi(Vector((x*.085,y*.085,-t*1.7))+noise.noise_vector(p*2)*.22)[0]; d=noise.fractal(p,1,2.2,8)*2.6-(1-min(1,(vd[1]-vd[0])*4))*1.3+noise.fractal(Vector((x*.05,y*.05,-t*7)),1,2,4)*1.6+noise.fractal(p*6,1,2.1,5)*.5
            d*=min(1,t*14+.05); v.append((side*(x+nx*d),y+ny*d,-.35-44*t+noise.noise(p*3)*.6*min(1,t*14)))
    m=carved('rock','7f7c72',.3)
    for q in m.node_tree.nodes:
        if q.type=='BUMP': q.inputs['Strength'].default_value=1; q.inputs['Distance'].default_value=1.0
        if q.type=='TEX_NOISE' and q.inputs['Scale'].default_value>1.2: q.inputs['Scale'].default_value=.35
    obj('rock',v,[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i)[::side] for j in range(Mz) for i in range(N)],m,True)
    gz=lambda y:-.5+max(0,(abs(y)-9)*.13); G=[]; n=60
    for j in range(n+1):
        for i in range(n+1): x=-58+(58+ex(0)+4)*i/n; y=-14+46*j/n; G.append((side*x,y,gz(y)+noise.noise(Vector((x*.12,y*.12,3)))*1.0*(1 if abs(y)>9 else .1)))
    obj('g',G,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i)[::side] for j in range(n) for i in range(n)],grassm('gr','66753a','3f5022','8a5e86',.45),True)
    pav=stone('pv','a89f8c',.9,.02,str_=.7); st=stone('st','9f998a',.85,.4); cs=carved('cs','aaa392',.3)
    box(pav,*sorted((-60*side,12.2*side)),-6.2,6.2,-.6,.0,0)
    # 綱を留める石の台
    for y in(-9.6,9.6):
        prism(st,[(side*a,b) for a,b in((-16,-1),(4,-1),(4,1.5),(-3,7),(-16,7))][::side],[],y-2.2,y+2.2,.12); box(cs,*sorted((-16.5*side,-2.5*side)),y-2.55,y+2.55,6.8,7.4,.08)
        q=set(sc.objects); spiral3(carved('sp','c9c4b2',.05),0,-.05,0,1.7,.13); parent([o for o in sc.objects if o not in q],(-9*side,y-2.25,3.6),0)
    [box(st,*sorted((4*side,12*side)),min(s*6.4,s*7.3),max(s*6.4,s*7.3),-1,1.3,.05) for s in(-1,1)]
    # 石を積んだ低い塀、家、木、立石
    [box(st,*sorted((-58*side,-17*side)),y-.4,y+.4,-1,1.1,.12) for y in(-7.4,7.6)]
    for i,(x,y,h_) in enumerate(((-30,23,7),(-44,19,7.5),(-9,27,6.5),(6,25,6),(9,17,4.2),(-54,28,8),(-19,29,7))): tree(side*x,y,gz(y),h_,i,('5a6a28','6f7f3a','47561f'),420)
    house(side*-20,19,gz(19),7,9,4.2,side*-.5,1,3,thatch); house(side*-36,28,gz(28),7,9,4.2,side*-.2,1,4)
    for x,y,h_ in((2,15,4.6),(-3.5,18,3.8),(7.5,12.5,3.2)): menhir(side*x,y,gz(y),h_)
    hea=[mat('hea'+c_,c_,.9) for c_ in('8a5e86','7a4f7c','6f7f3a')]
    for k in range(46):
        x=-56+R.random()*66; y=R.choice([R.uniform(10.5,31),R.uniform(-13.6,-12.2)]); V=[];F=[]; q0=1.1 if y>0 else .8
        for j in range(220): a=R.random()*6.28; d=R.random()**.5*q0; p=Vector((side*x+d*cos(a),y+d*sin(a),gz(y)+R.random()*(1.0-d*.4))); e=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()*.13; g=e.orthogonal(); i=len(V); V+=[tuple(p-e),tuple(p+g),tuple(p+e),tuple(p-g)]; F.append((i,i+1,i+2,i+3))
        obj('hb',V,F,hea[k%3])
def barge():
    """板を張り重ねた木の舟。舳先と艫は渦を巻く"""
    hl=wood('hull','5d3f28','x',.5,.75); n=60; S_=13
    def sec(u,k):
        q=k/S_*2-1; b=5.6*max(0,1-abs(u)**2.6)**.62+.05; t=pi*(k/S_); sh=.6+3.6*abs(u)**3; bt=-3.0+2.3*abs(u)**3; y=-b*cos(t); z=sh-(sh-bt)*sin(t)**.75; return (u*16.5,y,z)
    for k in range(S_):
        V=[]; o_=.09*(k%2)
        for i in range(n+1):
            u=i/n*2-1; a,b=sec(u,k),sec(u,k+1); V+=[a,b]
        obj('st',V,[(i*2,i*2+1,i*2+3,i*2+2) for i in range(n)],hl)
    for k in range(1,S_): tube(oakd,[sec(i/n*2-1,k) for i in range(n+1)],.07)
    for k in(0,S_): tube(oakx,[(p[0],p[1],p[2]+.08) for p in[sec(i/n*2-1,k) for i in range(n+1)]],.2)
    dk_=[]; [box(oaky,-13.5+i*.6,-13.5+i*.6+.57,-min(5.2,5.6*max(0,1-abs((-13.2+i*.6)/16.5)**2.6)**.62),min(5.2,5.6*max(0,1-abs((-13.2+i*.6)/16.5)**2.6)**.62),.1,.22,.02) for i in range(45)]
    for s in(-1,1):
        P=[(s*(16.3+.5*sin(t*pi/2)),0,3.6+3.2*t) for t in[i/12 for i in range(13)]]; c0=(s*15.6,8.0-.1); Q=[(c0[0]+s*(1.25*(1-t*.8))*cos(-.6+t*3.6*pi),0,c0[1]+(1.25*(1-t*.8))*sin(-.6+t*3.6*pi)) for t in[i/60 for i in range(61)]]; tube(oakx,[(s*15.4,0,1.5),(s*16.2,0,3.0)]+P[2:-1]+Q,.3)
    [box(oakd,x-.5,x+.5,-4.6,4.6,.2,1.5,.06) for x in(-4.5,4.5)]; rod(oakz,(-10.5,0,0),(-10.5,0,8.2),.17); beam(oakx,(-10.5,-3.2,7.2),(-10.5,3.2,7.2),.2,.2); taper(mat('sail','d9cfb4',.9,bump=6),[(-10.5,-3.1,6.9),(-10.5,-1.5,6.7),(-10.5,0,6.75),(-10.5,1.5,6.7),(-10.5,3.1,6.9)],[.2,.42,.38,.42,.2])
    for i in range(7): x=-9+i*3; u=x/16.5; y=-5.6*max(0,1-abs(u)**2.6)**.62-.12; o=lathe(mat('sh'+str(i%2),('1f4a42','6e2b2b')[i%2],.7),[(.85,0),(.8,.12),(0,.26)],32); o.rotation_euler=(pi/2,0,0); o.location=(x,y,.1); ring(gold,x,.1,y-.08,.84,.07); lathe(gold,[(.24,0),(.2,.14),(0,.2)],20).__setattr__('location',(x,y-.2,.1)); bpy.context.scene.collection.objects[-1].rotation_euler=(pi/2,0,0)
def horse(x,y,ph,c='6b4630',m2='2a1d15',s=1.35):
    """だく足の馬。ph は 0〜1"""
    a=set(sc.objects); co_=mat('ho'+c,c,.65,bump=2); dk=mat('hm'+m2,m2,.8,bump=9); bob=.035*cos(4*pi*ph)
    taper(co_,[(-1.02,0,1.32),(-.92,0,1.36),(-.68,0,1.38),(-.35,0,1.33),(.05,0,1.27),(.42,0,1.31),(.72,0,1.36),(.92,0,1.38),(1.02,0,1.4)],[.05,(.28,.24),(.4,.34),(.42,.37),(.44,.39),(.43,.35),(.37,.29),(.25,.2),.05],20)
    taper(co_,[(.62,0,1.45),(.86,0,1.68),(1.08,0,1.94),(1.24,0,2.12),(1.3,0,2.2)],[(.3,.2),(.24,.15),(.19,.12),(.15,.1),.05]); taper(co_,[(1.14,0,2.2),(1.26,0,2.17),(1.42,0,2.03),(1.6,0,1.85),(1.7,0,1.76),(1.73,0,1.73)],[.05,(.16,.115),(.14,.1),(.1,.075),(.085,.07),.03])
    for q in(-1,1): taper(co_,[(1.16,q*.07,2.25),(1.17,q*.09,2.35),(1.2,q*.1,2.44)],[.045,.04,.008],8)
    taper(dk,[(.7,0,1.76),(.92,0,1.98),(1.1,0,2.2),(1.24,0,2.32),(1.32,0,2.24)],[(.08,.05),(.19,.06),(.17,.06),(.1,.05),.01],8); taper(dk,[(-.98,0,1.5),(-1.14,0,1.4),(-1.24,0,1.1),(-1.28,0,.75),(-1.26,0,.55)],[.04,.07,.1,.09,.01],10)
    for hx,q,o_ in((.66,-1,0),(.66,1,.5),(-.72,-1,.5),(-.72,1,0)):
        t=(ph+o_)%1; f=hx>0; 
        if t<.5: k=t/.5; sw=.42*(1-2*k); lf=0
        else: k=(t-.5)/.5; sw=.42*(2*k-1); lf=sin(pi*k)
        top=Vector((hx,q*.17,1.28)); foot=Vector((hx+sw*.9-(0 if f else .06),q*.17,.1+lf*.26)); kn=(top+foot)/2+Vector(((.07+.22*lf) if f else -(.02+.1*lf),0,.02+lf*.06)); fe=foot+Vector((-.03-.12*lf if f else -.03-.1*lf,0,.17)); taper(co_,[top+Vector((0,0,.12)),top,(top+kn)/2,kn,(kn+fe)/2,fe],[.12,(.23,.15) if f else (.3,.18),(.15,.11),.09,.065,.08],12); taper(dk,[fe,foot,foot+Vector((.03,0,-.1))],[.082,.075,.1],10)
    # 馬具
    [ring2(dk,p,q) for p,q in(((.55,0,1.4),(.42,.35)),)]; tube(dk,[(.86,-.2,1.5),(.3,-.36,1.25),(-1.0,-.36,1.05)],.03); tube(dk,[(.86,.2,1.5),(.3,.36,1.25),(-1.0,.36,1.05)],.03); tube(gold,[(1.22,-.12,2.2),(1.42,-.12,1.98)],.018); tube(dk,[(1.6,-.08,1.86),(1.1,-.2,1.75),(-.6,-.12,1.85)],.012)
    parent([o for o in sc.objects if o not in a],(x,y,bob*s),0,s)
def ring2(m,p,q): tube(m,[(p[0]+.12*sin(t),q[1]*sin(t),p[2]+q[0]*cos(t)) for t in[2*pi*i/40 for i in range(40)]],.045,True)
def wheel(x,y,rr,ph,n=10):
    a=set(sc.objects); w_=.09
    prism(oakd,circ(rr,64),[circ(rr*.86,64)[::-1]],-w_,w_,.02); prism(blki,circ(rr+.03,64),[circ(rr,64)[::-1]],-w_*.9,w_*.9,.005); cyl(oakd,rr*.2,-w_*1.8,w_*1.8,0,0,.03); cyl(gold,rr*.1,-w_*2.1,-w_*1.6)
    for i in range(n): t=2*pi*i/n-ph*2*pi/n; rod(oakz,(0,0,0),(rr*.88*cos(t),0,rr*.88*sin(t)),.045,8)
    parent([o for o in sc.objects if o not in a],(x,y,rr),0)
def shafts(x0,y,z): [tube(oakx,[(x0,y+q*.62,z),(x0+2.2,y+q*.62,z+.15),(x0+3.6,y+q*.55,z+.35)],.06) for q in(-1,1)]
def cart(ph):
    [wheel(x,y,.82,ph) for x in(-3.6,-.6) for y in(-1.28,1.28)]; horse(3.3,0,ph,'5a3a28'); shafts(.5,0,1.15)
    for z in(1.15,1.6,2.05): [box(oakx,-4.9,.7,y-.07,y+.07,z,z+.41,.03) for y in(-1.1,1.1)]; [box(oaky,x-.07,x+.07,-1.1,1.1,z,z+.41,.03) for x in(-4.9,.7)]
    box(oakd,-5,.8,-1.1,1.1,1.0,1.2,.04); [box(oakz,x-.09,x+.09,y-.1,y+.1,1.0,2.6,.03) for x in(-4.8,-2.1,.6) for y in(-1.2,1.2)]; RR=random.Random(3); st=carved('ld','6f6c64',.02)
    for k in range(70): x=RR.uniform(-4.5,.3); q=RR.uniform(.28,.5); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=q,location=(x,RR.uniform(-.8,.8),2.35+.5*(1-((x+2.1)/2.7)**2)+RR.uniform(-.2,.1))); o=bpy.context.object; o.data.materials.append(st); o.rotation_euler=(RR.random()*6,RR.random()*6,0); o.scale=(1.15,.9,.8)
def lamp_(x,y,z): lath(winl,[(0,0),(.12,0),(.12,.3),(0,.3)],x,y,z,6); lath(blki,[(.2,.3),(.05,.48),(0,.52)],x,y,z,6); lath(blki,[(0,-.05),(.15,-.05),(.15,0),(0,0)],x,y,z,6)
def w1(ph):
    """幌馬車。深い緑の幌"""
    [wheel(x,y,.8,ph) for x in(-3.7,-.4) for y in(-1.2,1.2)]; horse(3.3,0,ph,'8a8378','4a463f'); shafts(.6,0,1.1); box(oakx,-4.7,.9,-1.15,1.15,1.05,1.9,.06); plait(gold,-4.5,.7,1.3,1.68,14,2,.03,-1.2)
    can=mat('can','1f4a42',.9,0,bump=7); n=24; V=[]; m_=12
    for j in range(m_+1):
        x=-4.95+6.0*j/m_; q=1.22+.05*(j%3==0)
        for i in range(n+1): t=pi*i/n; V.append((x,-q*cos(t),1.85+1.85*sin(t)**.8*(1+.02*(j%3==0))))
    obj('can',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m_) for i in range(n)],can,True); [tube(gold,[(x,-1.28*cos(pi*i/n),1.85+1.9*sin(pi*i/n)**.8) for i in range(n+1)],.04) for x in(-4.95,1.05)]; lamp_(1.15,-1.25,1.9)
def w2(ph):
    """乗合馬車。えんじの車体、灯りのともる窓"""
    [wheel(x,y,q,ph) for x,q in((-3.6,.95),(-.3,.75)) for y in(-1.15,1.15)]; horse(3.3,0,ph,'3c2a20','17100c'); shafts(.7,0,1.15); bd=mat('bd','6e2b2b',.35,0,bump=3); prism(bd,[(-4.4,1.5),(-3.9,1.15),(-.6,1.15),(0,1.5),(.15,3.4),(-4.55,3.4)],[],-1.1,1.1,.08); box(blki,-4.8,.4,-1.25,1.25,3.4,3.56,.05); box(bd,-4.4,0,-.95,.95,3.55,3.72,.06); box(oakd,.1,1.2,-.9,.9,1.5,1.7,.04); box(oakd,.1,.3,-.9,.9,1.6,2.3,.04)
    for x in(-3.75,-2.2,-.65): p=[(x-.42,2.2),(x+.42,2.2),(x+.42,2.8)]+[(x+.42*cos(t),2.8+.36*sin(t)) for t in(pi/6,pi/3,pi/2,2*pi/3,5*pi/6)]+[(x-.42,2.8)]; prism(winl,p,[],-1.14,1.14,.01); tube(gold,[(a,-1.16,b) for a,b in p],.035,True)
    plait(gold,-4.2,-.2,1.62,1.95,11,2,.028,-1.14); lamp_(.35,-1.2,2.3)
SP={'girB':(18,12,-1.6),'girF':(18,12,-1.6),'towB':(30,96,3),'towF':(30,96,3),'clfL':(84,72,-14,-14),'clfR':(84,72,-14,14),'barge':(38,20,2)}
rev=WHAT in('w1r','w2r')
if WHAT in('cart','w1','w1r','w2','w2r'):
    from PIL import Image; F=6; ims=[]; f={'cart':cart,'w1':w1,'w2':w2}[WHAT[:2] if WHAT!='cart' else 'cart']
    keep=set(sc.objects)
    for k in range(F):
        for o in list(sc.objects):
            if o not in keep: bpy.data.objects.remove(o)
        R.seed(5); f(k/F)
        if rev:
            e=bpy.data.objects.new('e',None); sc.collection.objects.link(e); [setattr(o,'parent',e) for o in list(sc.objects) if o.parent is None and o not in keep and o!=e and o.type!='LIGHT']; e.rotation_euler=(0,0,pi)
        sprite(12.6,7,1.9)
        if k==0: light(); keep|={o for o in sc.objects if o.type=='LIGHT'}
        r.filepath=f'{OUT}/_{WHAT}{k}.png'; bpy.ops.render.render(write_still=True); ims.append(Image.open(r.filepath).convert('RGBA'))
    b=Image.new('RGBA',(ims[0].width*F,ims[0].height)); [b.paste(i,(k*i.width,0)) for k,i in enumerate(ims)]; b.save(f'{OUT}/{WHAT}.png')
elif WHAT!='bg':
    {'girB':lambda:girder(0),'girF':lambda:girder(1),'towB':lambda:tower(0),'towF':lambda:tower(1),'clfL':lambda:rock(1),'clfR':lambda:rock(-1),'barge':barge}[WHAT]()
    if WHAT[:3] in('tow','clf','bar'): z=-1.7 if WHAT=='barge' else -32; box(blki,-900,900,-900,900,z-1,z,0).is_holdout=True
    sprite(*SP[WHAT]); light(); r.filepath=f'{OUT}/{WHAT}.png'; bpy.ops.render.render(write_still=True)
else:
    # 霧の湖と丘。遠近のある1枚の絵。水平線は上から 46.9%
    r.film_transparent=False; r.image_settings.color_mode='RGB'; r.resolution_x=int(K); r.resolution_y=int(K)*5//8; cam.lens=32; cam.clip_end=60000; co.location=(0,0,26); co.rotation_euler=(pi/2,0,0); cam.shift_y=-.02
    sea=mat('sea','0d2f33',.1); nt,b,L=nodes(sea); tc=nt.nodes.new('ShaderNodeTexCoord'); hs=[]
    for sc_,de,st_,di in((.012,3,.45,10),(.09,6,.5,1.2),(.6,4,.35,.25)):
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc_; n.inputs['Detail'].default_value=de; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.45,1,1); L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],n.inputs[0]); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=st_; bp.inputs['Distance'].default_value=di; L(n.outputs[0],bp.inputs['Height'])
        if hs: L(hs[-1].outputs[0],bp.inputs['Normal'])
        hs.append(bp)
    L(hs[-1].outputs[0],b.inputs['Normal']); obj('sea',[(-40000,-50,0),(40000,-50,0),(40000,50000,0),(-40000,50000,0)],[(0,1,2,3)],sea)
    def isle(cx,cy,wx,h,sd,c,n=300):
        m=grassm('is'+str(sd),c[0],c[1],c[2],.4); 
        for q in m.node_tree.nodes:
            if q.type=='TEX_NOISE': q.inputs['Scale'].default_value=.004 if q.inputs['Scale'].default_value<1 else .06
            if q.type=='BUMP': q.inputs['Distance'].default_value=14
        V=[]
        for j in range(n//3+1):
            for i in range(n+1): u,v=i/n*2-1,j/(n//3)*2-1; f=max(0,1-u*u)**.8*max(0,1-v*v); V.append((cx+u*wx,cy+v*wx*.35,f*(noise.fractal(Vector((u*2.3+sd,v*1.2,sd)),1,2.1,8)*.36+.6)*h-2))
        obj('i',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n//3) for i in range(n)],m,True)
    isle(-5000,9500,4600,820,1,('66753a','42542a','7a5a72')); isle(5200,11500,6500,1150,2.3,('66753a','42542a','7a5a72')); isle(600,16000,9000,1000,4.7,('66753a','4a5a30','7a5a72')); isle(2900,5200,900,170,7.1,('5a6a30','3b4a20','8a5e86'))
    # 向こう岸の村と、丸い塔、丘の上の城あと
    RR=random.Random(6); wl=mat('wl','d8d0bc',.9); rf=mat('rf','6b5a3c',.95)
    for k in range(34):
        x=RR.gauss(-2500,620); y=6150+RR.uniform(0,300); q=RR.uniform(26,40); h=q*.9; box(wl,x-q,x+q,y-q,y+q,0,h+10,0); prism(rf,[(x-q*1.15,h+8),(x+q*1.15,h+8),(x,h+8+q*1.3)],[],y-q*1.1,y+q*1.1,.5)
    tm=mat('tm','a39c8c',.9)
    for x,y,h,q in((-2150,6200,330,34),(2750,5000,250,26),(2900,5050,190,34),(3010,5000,230,24)): lath(tm,[(q,0),(q*.85,h),(q*1.1,h),(q*1.1,h+10)],x,y,40 if x>0 else 0,32); lath(mat('rs','4e5b66',.8),[(q*1.3,h+8),(0,h+q*3.4)],x,y,40 if x>0 else 0,32)
    # 空。うすい雲
    nt=w.node_tree; L=nt.links.new; N=nt.nodes.new; tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'],sp.inputs[0]); rp=N('ShaderNodeValToRGB'); L(sp.outputs[2],rp.inputs[0]); E=rp.color_ramp.elements; E[0].position=0; E[0].color=lin('f3e7cf'); E[1].position=.7; E[1].color=lin('5d86a0')
    for p_,c_ in((.1,'dfe0d6'),(.28,'a9c0c8')): x=E.new(p_); x.color=lin(c_)
    dv=N('ShaderNodeVectorMath'); dv.operation='DIVIDE'; cb=N('ShaderNodeCombineXYZ'); ad=N('ShaderNodeMath'); ad.inputs[1].default_value=.18; L(sp.outputs[2],ad.inputs[0]); [L(ad.outputs[0],cb.inputs[i]) for i in range(3)]; L(tc.outputs['Generated'],dv.inputs[0]); L(cb.outputs[0],dv.inputs[1]); no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.5; no.inputs['Detail'].default_value=11; no.inputs['Roughness'].default_value=.58; L(dv.outputs[0],no.inputs[0]); mr=N('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=.44; mr.inputs[2].default_value=.68; mr.inputs[4].default_value=.85; L(no.outputs[0],mr.inputs[0]); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; L(mr.outputs[0],mx.inputs[0]); L(rp.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=lin('fbf4e6'); L(mx.outputs[2],bgn.inputs[0]); bgn.inputs[1].default_value=.95
    sun((-.62,-.3,.42),2.8,(1,.86,.66),.05)
    [fog(y,-10,h,a,'e3e7e0',14000,y*.001,.0011,.9) for y,h,a in((4600,60,.5),(5900,130,.55),(7800,330,.6),(10500,600,.7),(13500,900,.8))]
    sc.view_settings.exposure=-.1; r.filepath=f'{OUT}/bg.png'; bpy.ops.render.render(write_still=True)
