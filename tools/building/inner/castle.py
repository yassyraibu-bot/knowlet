"""城の中の絵。python castle.py -- - 出力先 名前 サンプル 高さ
名前: gate1〜3（門の構え）door1〜10（扉。左の1枚）path（門の奥）keep（王の塔）lamp1 lamp0（ランタンの灯りあり、なし）"""
import sys,os; exec(compile(open(os.path.dirname(os.path.abspath(sys.argv[0]))+'/base.py',encoding='utf8').read(),'base.py','exec'))
RES=int(A[4]); r.film_transparent=True; r.image_settings.color_mode='RGBA'; r.resolution_y=RES; bg=bgn.inputs
def view(z,h,wd,dist,px=0):
    """水平に構えたカメラ。y=0 の面で高さ h m、中心の高さ z"""
    cam.sensor_fit='VERTICAL'; cam.sensor_height=36; cam.lens=36*dist/h; co.location=(px,-dist,1.7); co.rotation_euler=(pi/2,0,0); cam.shift_y=(z-1.7)/h; r.resolution_x=round(RES*wd/h); cam.clip_end=2000
def ortho(h,wd,z): cam.type='ORTHO'; cam.ortho_scale=h; cam.sensor_fit='VERTICAL'; co.location=(0,-9,z); co.rotation_euler=(pi/2,0,0); r.resolution_x=round(RES*wd/h)
HW,AC,SP=1.6,.35,1.5   # 門の口。半分の幅、弧の中心のずれ、弧が始まる高さ
def arch_(hw,ac=AC,z=SP,n=20,y1=None):
    R_=hw+ac; t1=math.acos(ac/R_); r_=[(-ac+R_*cos(t1*i/n),z+R_*sin(t1*i/n)) for i in range(n+1)]; return r_+[(-a,b) for a,b in r_[-2::-1]]
def flags(m,y0,y1,W,z=0):
    y=y0
    while y<y1:
        d=R.uniform(.6,1.0); u=-W-R.uniform(0,1)
        while u<W: q=R.uniform(.5,1.3); h=R.uniform(0,.05); box(m,u+.025,u+q-.025,y+.025,min(y+d,y1)-.02,z-.3,z-h,.05); u+=q
        y+=d
def brazier(x,y):
    for k in range(3): an=2*pi*k/3+.5; rod(blki,(x+.42*cos(an),y+.42*sin(an),0),(x+.05*cos(an+pi),y+.05*sin(an+pi),1.35),.03)
    for k in range(12): an=2*pi*k/12; rod(blki,(x+.16*cos(an),y+.16*sin(an),1.15),(x+.33*cos(an),y+.33*sin(an),1.68),.017)
    for q,z in((.2,1.27),(.27,1.47),(.33,1.66)): tube(blki,[(x+q*cos(2*pi*k/24),y+q*sin(2*pi*k/24),z) for k in range(24)],.022,True)
    for k in range(6): an=k*1.05; rod(mat('coal','ff7a22',.8,0,'ff4a08',2.4),(x-.2*cos(an),y-.2*sin(an),1.42+k*.03),(x+.2*cos(an),y+.2*sin(an),1.5+k*.03),.045,7)
    point((x,y-.1,2.15),330,(1,.52,.2),.16)
def merlons(m,cap,x0,x1,y0,y1,z,n,h=.5):
    q=(x1-x0)/(2*n-1)
    for i in range(n): a=x0+2*i*q; box(m,a,a+q,y0,y1,z-.05,z+h,.03); box(cap,a-.04,a+q+.04,y0-.05,y1+.05,z+h,z+h+.09,.03)
def slit(x,y,z,w_=.16,h=.75): box(mat('sfr','6d6a60',.9),x-w_/2-.09,x+w_/2+.09,y-.07,y+.1,z-.09,z+h+.09,.03); box(winl,x-w_/2,x+w_/2,y-.09,y+.1,z,z+h,.01)
if WHAT.startswith('gate'):
    g=int(WHAT[4]); view(3.1,8.4,21.84,10)
    st=stone('gst',('918d82','9a9587','aaa392')[g-1],(1.35,1.2,1.05)[g-1],(.5,.36,.24)[g-1]); cs=carved('gcs',('a19c8d','aea896','c2baa4')[g-1],(.4,.26,.12)[g-1]); pav=stone('gpv','7d7a70',1.0,.36); me=(blki,brz,gold)[g-1]
    grassm('gg','4c5a22','2c3a16'); flags(carved('gfl','85817a',.3),-9,-.05,12)
    # 左右の城壁
    for s in(-1,1):
        a,b=sorted((s*3.3,s*12.8)); box(st,a,b,.15,1.6,-.1,3.7,.03); box(cs,a,b,-.02,.3,3.62,3.8,.03); merlons(st,cs,a+.1,b-.1,.1,.7,3.8,8,.55)
        for i in range(3): slit(s*(5.2+i*2.2),.15,1.7)
        # 苔むした根もとの石と、ヒース
        for k in range(16):
            x=s*R.uniform(3.9,11); y=R.uniform(-.55,.0); q=R.uniform(.12,.3); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=q,location=(x,y,q*.3)); o=bpy.context.object; o.scale=(1.3,1,.75); o.data.materials.append(cs); [setattr(p,'use_smooth',True) for p in o.data.polygons]
        V=[];F=[]
        for k in range(26):
            cx,cy=s*R.uniform(4.1,11.5),R.uniform(-.7,-.1); q0=R.uniform(.14,.3)
            for j in range(120): t=R.random()*6.28; d=R.random()**.5*q0; p=Vector((cx+d*cos(t),cy+d*sin(t),R.random()*q0*1.7)); e=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()*.028; f=e.orthogonal(); i=len(V); V+=[tuple(p-e),tuple(p+f*1.1),tuple(p+e),tuple(p-f*1.1)]; F.append((i,i+1,i+2,i+3))
        obj('hb',V,F,mat('hea'+str(s),'8a5e86' if s<0 else '6f7f3a',.9))
        # 円すい屋根の丸い塔
        X=s*2.78; Y=.35; q=.82; lath(st,[(q*1.12,-.1),(q*1.08,.3),(q*.98,.45),(q*.96,4.5)],X,Y,0,96); lath(cs,[(q*.97,3.0),(q*1.06,3.04),(q*1.06,3.16),(q*.97,3.2)],X,Y,0); lath(cs,[(q*.95,4.42),(q*1.12,4.58),(q*1.14,4.75),(q*1.0,4.78)],X,Y,0)
        lath(slate,[(q*1.3,4.7),(q*1.22,4.82),(q*.62,5.85),(q*.2,6.75),(0,7.05)],X,Y,0,28); lath(me,[(.07,6.8),(.05,7.0),(.09,7.08),(.03,7.16),(0,7.3)],X,Y,0,24)
        slit(X,Y-q*.97,3.45,.15,.68)
        if g>1: braid(me,lambda t,u,o:(X+(q*1.06+.035*o)*cos(t),Y+(q*1.06+.035*o)*sin(t),3.1+.075*u),18,.024,900)
        # 旗。縁に金、まんなかに三つの渦
        if g>1:
            fl=mat('flg',('1f4a42','1f4a42','6e2b2b')[g-1],.85,0,bump=20); n=20; V=[];F=[]
            for j in range(n+1):
                for i in range(n+1): u=i/n*2-1; t=j/n; V.append((X+u*.36,Y-q*1.02-.1-.035*sin(u*5+1)-.03*sin(t*5),2.86-1.55*t-(.2*(1-abs(u)) if j==n else 0)))
            obj('fl',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],fl,True); rod(me,(X-.42,Y-q*1.02-.12,2.88),(X+.42,Y-q*1.02-.12,2.88),.028); spiral3(gold,X,Y-q*1.02-.17,2.15,.25,.021)
            for u in(-1,1): tube(gold,[(X+u*.33,Y-q*1.02-.15-.03*sin(t*5),2.86-1.55*t) for t in[i/12 for i in range(13)]],.012)
        brazier(s*3.35,-2.0)
    # 門の口。とがったアーチと、彫った縁
    hole=[(HW,-.3)]+arch_(HW)+[(-HW,-.3)]; prism(st,[(-2.3,-.1),(2.3,-.1),(2.3,4.55),(-2.3,4.55)],[hole[::-1]],-.28,.5,.03)
    out=[(HW+.36,-.05)]+arch_(HW+.36)+[(-HW-.36,-.05)]; 
    # 迫石を1つずつ
    P1,P2=arch_(HW+.0,n=66),arch_(HW+.4,n=66); n=len(P1)-1; K=15
    for k in range(K):
        a,b=round(k*n/K),round((k+1)*n/K); prism(cs,(P1[a:b+1]+P2[a:b+1][::-1]),[],-.44,-.2,.022)
    for s in(-1,1):
        for k in range(4): z=k*SP/4; box(cs,min(s*HW,s*(HW+(.42 if k%2 else .34))),max(s*HW,s*(HW+(.42 if k%2 else .34))),-.44,-.2,z+.008,z+SP/4-.008,.022)
    if g>1: # 縁に沿う組みひも
        P=arch_(HW+.2,n=130); 
        for j in range(3):
            Q=[]; m_=len(P)
            for i,p in enumerate(P):
                a=P[max(i-1,0)]; b=P[min(i+1,m_-1)]; d=Vector((b[0]-a[0],b[1]-a[1])).normalized(); t=i/m_*2*pi*(11 if g==2 else 13); u=sin(t+2*pi*j/3)*.105; Q.append((p[0]-d.y*u,-.47-.028*cos(2*(t+2*pi*j/3)),p[1]+d.x*u))
            tube(brz if g==2 else gold,Q,.03)
    box(cs,-2.36,2.36,-.42,.5,4.5,4.68,.04); merlons(st,cs,-2.2,2.2,-.36,.3,4.68,6,.42)
    # 要の円板。三つの渦
    o=lath(cs,[(.42,0),(.42,.09),(.35,.13),(0,.13)],0,0,0,64); o.rotation_euler=(pi/2,0,0); o.location=(0,-.4,4.08); spiral3(me,0,-.56,4.08,.31,.028); ring(me,0,4.08,-.54,.36,.02)
    if g==3: [plait(gold,min(s*.55,s*1.95),max(s*.55,s*1.95),4.2,4.42,9,2,.016,-.31) for s in(-1,1)]
    area((-7,-9,9),(0,0,3),3,3,800,(.42,.6,.95)); area((0,-7,-.3),(0,0,4.6),7,.6,55,(1,.58,.28)); area((3,9,8),(0,0,4),4,3,700,(.4,.6,.95)); bg[0].default_value=(.24,.38,.5,1); bg[1].default_value=.18; sc.view_settings.exposure=.55
elif WHAT=='path':
    view(3.1,8.4,4.2,10); st=stone('gst','918d82',1.3,.45); cs=carved('gcs','8d897c',.42); flags(cs,.3,4.2,2.4)
    for k in range(13):
        zz=.2*(k+1); y=4.2+k*.75; u=-2.5-R.random()
        while u<2.5: q=R.uniform(.7,1.5); box(cs,u+.012,u+q-.012,y,y+.85,zz-.3,zz-R.uniform(0,.025),.04); u+=q
    for s in(-1,1):
        for k in range(4):
            y=2.4+k*3.1; z=max(0,(y-4.2)/.75*.2) if y>4.2 else 0; x=s*2.05; box(st,x-.2,x+.2,y-.2,y+.2,z-.4,z+1.0,.05); box(cs,x-.27,x+.27,y-.27,y+.27,z+1.0,z+1.12,.04)
            lath(winl,[(0,0),(.13,0),(.13,.36),(0,.36)],x,y,z+1.16,6); lath(blki,[(.19,0),(.19,.04),(0,.04)],x,y,z+1.12,6); lath(blki,[(.22,.0),(.1,.18),(.03,.24),(0,.3)],x,y,z+1.54,6); [rod(blki,(x+.15*cos(a),y+.15*sin(a),z+1.14),(x+.15*cos(a),y+.15*sin(a),z+1.56),.014) for a in[pi/3*i for i in range(6)]]; point((x*.86,y-.35,z+1.4),42,(1,.6,.28),.1)
        box(st,*sorted((s*2.5,s*4.5)),1.4,20,-.2,4.4,.03)
    area((-3,-2,8),(0,6,0),3,3,260,(.45,.62,.95)); bg[0].default_value=(.24,.38,.5,1); bg[1].default_value=.15; sc.view_settings.exposure=.5
elif WHAT.startswith('door'):
    # 扉。進むほど豪華になる。左上の角は門のアーチに隠れる
    n=int(WHAT[4:]); ortho(3.42,1.62,1.71); em=mat('em','0b6b48',.06,0,'0f8f60',.3); ga=mat('ga','8a1022',.05,0,'c01030',.3); blu=mat('blu','143a5c',.16); grn=wood('grnw','0c3327',sc_=1,r=.6,coat=.08,dk=.5); red=wood('redw','430b10',sc_=1,r=.6,coat=.08,dk=.5); pale=wood('palew','7a5a3a',sc_=1,r=.55,coat=.3)
    old=wood('oldw','7b7060',sc_=1.1,r=.9,dk=.28); ok=wood('okw','6e4a2c',sc_=1); dkw=wood('dkw','3e2a1c',sc_=1)
    def stud(m,x,z,q=.045,y=-.1): o=lathe(m,[(q,0),(q*.93,q*.44),(q*.56,q*.81),(0,q*.94)],20); o.rotation_euler=(pi/2,0,0); o.location=(x,y,z)
    def frame_(m,x0,x1,z0,z1,w=.05,y0=-.11,y1=-.05): [box(m,*q,.012) for q in((x0,x1,y0,y1,z0,z0+w),(x0,x1,y0,y1,z1-w,z1),(x0,x0+w,y0,y1,z0,z1),(x1-w,x1,y0,y1,z0,z1))]
    def pull(m,q=.13): stud(m,.6,1.62,.09,-.1); ring(m,.6,1.62-q*.95,-.19,q,.022)
    def strap(m,z,L=1.25,h=.13,curl=True):
        """蝶番の帯。先が渦に分かれる"""
        box(m,-.81,-.81+L,-.105,-.05,z-h/2,z+h/2,.012)
        if curl:
            e=-.81+L; [scroll(m,e-.02,z+s*.15,-.09,.15,.024,1,-s*pi/2,1.5*s) for s in(-1,1)]; [scroll(m,-.81+L*.45,z+s*(h/2+.12),-.085,.12,.018,1,-s*pi/2,1.4*s) for s in(-1,1)]
    def planks(m,g=.004,k=5,rough=0):
        for i in range(k): w_=1.62/k; box(m,-.81+i*w_+g,-.81+(i+1)*w_-g,-.06+(R.uniform(0,.03) if rough else 0),.06,(R.uniform(0,.06) if rough else 0),3.42,.012)
    def disk(m,z,q,x=0,y=-.06): o=lathe(m,[(q*1.04,0),(q,.05),(q*.9,.055),(q*.86,.035),(0,.035)],64); o.rotation_euler=(pi/2,0,0); o.location=(x,y,z)
    if n==1: planks(old,.012,5,1); [box(old,-.8,.8,-.12,-.05,z,z+.2,.02) for z in(.4,1.75)]; [stud(blki,x,z+.1,.03,-.12) for z in(.4,1.75) for x in(-.64,-.32,0,.32,.64)]; tube(mat('rope','8c7446',.95,bump=30),[(.6+.1*sin(2*pi*k/20),-.17,1.42+.14*cos(2*pi*k/20)) for k in range(20)],.026,True)
    elif n==2: planks(ok); [strap(blki,z,1.2,.13,False) for z in(.45,1.95)]; [stud(blki,-.66+i*.24,z,.032,-.1) for z in(.45,1.95) for i in range(5)]; pull(blki)
    elif n==3: planks(ok); [strap(blki,z) for z in(.5,1.95)]; [stud(blki,-.648+i*.324,z,.035,-.06) for z in(.12,.98,1.42,2.5,2.9) for i in range(5)]; pull(blki)
    elif n==4: planks(dkw); [strap(brz,z,1.25,.14) for z in(.5,1.95)]; [stud(brz,-.648+i*.324,z,.045,-.06) for z in(.12,.98,1.42,2.5,2.9,3.2) for i in range(5)]; pull(brz)
    elif n in(5,6):
        w_=grn if n==5 else red; planks(w_,.005); m=brz if n==5 else gold; [box(blki,-.81,.81,-.09,-.05,z,z+.26,.012) for z in(.14,1.0,2.62)]; [plait(m,-.79,.79,z+.03,z+.23,10,2,.018,-.1) for z in(.14,1.0,2.62)]; [box(m,-.81,.81,-.1,-.05,z+e-.012,z+e+.012,.004) for z in(.14,1.0,2.62) for e in(0,.26)]
        disk(blki if n==5 else dkw,1.95,.42); ring(m,0,1.95,-.1,.42,.026); spiral3(m,0,-.12,1.95,.37,.026 if n==5 else .03); [stud(m,sx*.66,z,.05,-.06) for sx in(-1,1) for z in(.62,1.5,2.4,.8)] ; pull(m,.12) if n==5 else None
        if n==6: [stud(m,-.6+i*.24,.7,.04,-.06) for i in range(6)]; pull(m,.12)
    else:
        base={7:pale,8:grn,9:red,10:gold}[n]; box(base,-.81,.81,-.06,.06,0,3.42,.01); fr={7:dkw,8:gold,9:gold,10:mat('gold2','f0c569',.2,1)}[n]; k={7:brz,8:gold,9:gold,10:mat('gold2','f0c569',.2,1)}[n]; bd={7:dkw,8:mat('dg','0f2a25',.35),9:mat('dr','2e0d10',.35),10:blu}[n]
        # 外まわりの組みひも
        for x in(-.7,.7): box(bd,x-.1,x+.1,-.08,-.05,.03,3.39,.008); plait(k,x-.08,x+.08,.05,3.37,2,31 if n>7 else 23,.014,-.1)
        for z0,z1 in((.05,.23),(3.2,3.37)): box(bd,-.58,.58,-.08,-.05,z0,z1,.008); plait(k,-.57,.57,z0+.01,z1-.01,9,2,.014,-.1)
        [box(fr,x-.012,x+.012,-.11,-.05,0,3.42,.004) for x in(-.8,-.59,.59,.8)]
        for z0,z1,a,b in((.33,1.12,4,5),(2.62,3.12,5,4)): box(bd,-.52,.52,-.085,-.05,z0,z1,.01); frame_(fr,-.55,.55,z0-.03,z1+.03,.035,-.12); plait(k,-.49,.49,z0+.03,z1-.03,a+(2 if n>8 else 0),b+(2 if n==10 else 1 if n==8 else 0),.026 if n<9 else .02,-.12)
        q=.5; disk(bd,1.87,q); ring(k,0,1.87,-.11,q,.035); ring(k,0,1.87,-.1,q*.84,.014); spiral3(k,0,-.13,1.87,q*.78,.034)
        [scroll(k,sx*.5,1.87+sz*.6,-.08,.11,.018,sx,0 if sz>0 else 0,1.6*sz) for sx in(-1,1) for sz in(-1,1)]
        if n>=9:
            for i in range(12): a=2*pi*i/12; stud((em,ga)[i%2],q*.92*cos(a),1.87+q*.92*sin(a),.042,-.1)
            for x in(-.7,.7): [stud((ga,em)[i%2] if n==10 else ga,x,.44+i*.63,.05,-.11) for i in range(5)]
        if n==10: stud(em,0,1.87,.085,-.12); ring(k,0,1.87,-.14,.1,.016); [stud(ga,sx*.52,z,.04,-.13) for sx in(-1,1) for z in(.33,1.12,2.62,3.12)]
        pull(k,.12) if n<10 else [ring(k,.6,1.3,-.2,.13,.028),stud(ga,.6,1.45,.07,-.12)]
    area((-3,-4,1.6),(0,0,1.4),1.5,3,130,(1,.6,.3)); area((3,-4,1.2),(0,0,1.4),1.5,2,60,(1,.55,.25)); area((0,-5,6),(0,0,2),3,2,110,(.45,.64,.95)); area((0,-6,2),(0,0,1.7),3,3,150 if n<7 else 70,(1,.82,.62)); bg[1].default_value=.16; bg[0].default_value=(.4,.55,.7,1) if n<7 else (.8,.74,.62,1)
elif WHAT=='keep':
    cam.lens=36*70/32.6; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; co.location=(0,-70,2); co.rotation_euler=(pi/2,0,0); cam.shift_y=(14.8-2)/32.6; r.resolution_x=RES
    st=stone('kst','9c978a',.8,.32); cs=carved('kcs','aea896',.25)
    # 岩の丘
    N=120; V=[]
    for j in range(61):
        for i in range(N+1): u=i/N*2-1; t=j/60; x=u*(12.5-5.0*t**.6); y=-9+9*t-(1-u*u)*3*(1-t); z=-2+8.2*t**.75*(1-abs(u)**5*.6)+noise.fractal(Vector((x*.35,y*.35,t*3)),1,2.1,7)*1.0*(1-t*.6); V.append((x,y,z))
    obj('rk',V,[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(60) for i in range(N)],grassm('kg','4c5a22','2c3a16','5a3a55',.5),True)
    def win(x,y,z,w_=.5,h=1.3):
        p=[(x-w_/2,z),(x+w_/2,z),(x+w_/2,z+h*.6)]+[(x+w_/2*cos(t),z+h*.6+h*.4*sin(t)) for t in(pi/6,pi/3,pi/2,2*pi/3,5*pi/6)]+[(x-w_/2,z+h*.6)]; prism(winl,p,[],y-.06,y+.2,.01); prism(cs,[(x-w_/2-.16,z-.15),(x+w_/2+.16,z-.15),(x+w_/2+.16,z+h*.6)]+[(x+(w_/2+.16)*cos(t),z+h*.6+(h*.4+.16)*sin(t)) for t in(pi/6,pi/3,pi/2,2*pi/3,5*pi/6)]+[(x-w_/2-.16,z+h*.6)],[p[::-1]],y-.16,y+.1,.03); box(cs,x-.035,x+.035,y-.12,y,z,z+h*.95,.01)
    def tw(x,y,z,h,q,rh=None,wn=2,ml=False):
        rh=rh or q*3; lath(st,[(q*1.1,z-4),(q*1.04,z),(q*.95,z+h)],x,y,0); lath(cs,[(q*.94,z+h-.25),(q*1.16,z+h+.1),(q*1.18,z+h+.4),(q,z+h+.42)],x,y,0); lath(slate,[(q*1.32,z+h+.3),(q*1.2,z+h+.5),(q*.6,z+h+rh*.5),(q*.18,z+h+rh*.9),(0,z+h+rh)],x,y,0,28); lath(gold,[(.1,z+h+rh-.4),(.07,z+h+rh),(.16,z+h+rh+.2),(.05,z+h+rh+.4),(0,z+h+rh+.9)],x,y,0,20)
        for k in range(wn): win(x+(k%2-.5)*q*.5*(wn>1),y-q*.98+.02,z+h*(k+.55)/wn-.3,q*.26,q*.62)
    # 奥の塔、館、手前の塔
    tw(-4.6,2,6,11,1.5,5.4,3); tw(5.2,2,6,8.6,1.45,5,2)
    box(st,-4.4,4.4,-2.6,3,3,13.2,.06); 
    prism(st,[(-3.0,13.0),(3.0,13.0),(0,18.4)],[],-2.6,-2.0,.04)
    for s in(-1,1): L=math.hypot(3.35,6.03); q=box(slate,-L,.05,-2.9,3.2,0,.25,.03) if s<0 else box(slate,-.05,L,-2.9,3.2,0,.25,.03); q.rotation_euler=(0,s*math.atan2(5.4,3.0),0); q.location=(0,0,18.45)
    merlons(st,cs,-4.4,-3.0,-2.8,-2.2,13.2,2,.7); merlons(st,cs,3.0,4.4,-2.8,-2.2,13.2,2,.7)
    prism(cs,circ(1.05,48,0,15.0),[circ(.78,48,0,15.0)[::-1]],-2.85,-2.5,.05); cyl(winl,.8,-2.66,-2.5,0,15.0); spiral3(cs,0,-2.72,15.0,.72,.06)
    for x in(-2.6,-.9,.9,2.6): win(x,-2.62,9.4,.85,2.5)
    for x in(-2.6,0,2.6): win(x,-2.62,6.6,.6,1.4)
    tw(0,2.4,16,7.6,1.75,6.2,2)
    for s in(-1,1): tw(s*6.6,-3.2,3.4,7.0+(s<0)*1.2,1.55,4.8,2)
    for s in(-1,1): tw(s*3.0,-4.6,3.2,4.6,1.05,3.2,1)
    # 手前の壁と門
    box(st,-6.6,6.6,-4.2,-3.4,1,7.0,.05); merlons(st,cs,-6.4,6.4,-4.35,-3.8,7.0,13,.6); box(cs,-6.6,6.6,-4.3,-3.5,6.85,7.02,.03)
    prism(winl,[(1.0*a/HW,3.4+b*.8) for a,b in [(HW,0)]+arch_(HW)+[(-HW,0)]],[],-4.27,-4.1,.02); prism(cs,[(1.35*a/HW,3.4+b*.92) for a,b in [(HW,0)]+arch_(HW)+[(-HW,0)]],[[(1.0*a/HW,3.4+b*.8) for a,b in [(HW,0)]+arch_(HW)+[(-HW,0)]][::-1]],-4.5,-4.1,.05); [box(blki,-.96+i*.32-.03,-.96+i*.32+.03,-4.36,-4.28,3.4,5.9,.01) for i in range(7)]
    for x in(-5,5): win(x,-4.22,4.6,.4,1.0)
    RR=random.Random(4)
    for i in range(9): tree(RR.choice((-1,1))*RR.uniform(4.6,10.2),RR.uniform(-9,-6.4),RR.uniform(-.6,1.6),RR.uniform(2,3.2),i,('34421c','42501f','2a371a'),200)
    area((-22,-30,34),(0,-4,14),7,7,9000,(.5,.7,1)); area((0,-20,-1),(0,-6,9),20,2,900,(1,.6,.3)); area((16,12,30),(0,-3,16),8,8,6000,(.45,.65,1)); [point((x,-5.4,3.8),260,(1,.58,.25),.3) for x in(-1.8,1.8,-5.2,5.2)]
    bg[0].default_value=(.3,.45,.6,1); bg[1].default_value=.12; sc.view_settings.exposure=.5
else:
    on=WHAT=='lamp1'; ortho(2.6,1.872,.0); gl=mat('gl','ffb45e' if on else '232b2a',.3 if on else .15,0,'ff8a22' if on else None,.9 if on else 0); ir=mat('ir','55504a',.45,.8,bump=6)
    a0=pi/6; H6=[(cos(a0+pi/3*i),sin(a0+pi/3*i)) for i in range(6)]
    lath(gl,[(0,-.62),(.46,-.62),(.54,.38),(0,.38)],0,0,0,6).rotation_euler=(0,0,a0); 
    for m,p in((ir,[(0,-.86),(.34,-.86),(.62,-.74),(.62,-.62),(0,-.62)]),(ir,[(0,.36),(.7,.36),(.7,.44),(.42,.66),(.2,.82),(.16,.9),(.1,.96),(0,.98)])): o=lath(m,p,0,0,0,6); o.rotation_euler=(0,0,a0); [setattr(q,'use_smooth',False) for q in o.data.polygons]
    [rod(ir,(.5*x,.5*y,-.63),(.585*x,.585*y,.38),.035) for x,y in H6]; ring(gold if on else brz,0,1.1,0,.13,.03)
    for i in range(6): (x0,y0),(x1,y1)=H6[i],H6[(i+1)%6]; rod(ir,(.54*x0,.54*y0,-.12),(.54*x1,.54*y1,-.12),.02)
    if on: # 炎
        lath(mat('fla','fff1c4',.5,0,'ffd070',7),[(0,-.5),(.12,-.42),(.16,-.28),(.09,-.05),(0,.16)],0,-.6,0,24).scale=(1,.2,1)
    spiral3(gold if on else brz,0,-.72,.52,.13,.016); area((-3,-4,3),(0,0,0),2,2,90,(.75,.82,1)); area((3,-4,-1),(0,0,0),2,2,40,(1,.65,.35)); bg[0].default_value=(.4,.5,.6,1); bg[1].default_value=.25
r.filepath=f'{OUT}/{WHAT}.png'; bpy.ops.render.render(write_still=True)
