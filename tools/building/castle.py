"""城の中。python castle.py -- 素材 出力 gate|path|door|keep|lamp1|lamp0 サンプル 高さ"""
src=open('clock.py',encoding='utf8').read().split("if WHAT.startswith('gear') or")[0]; exec(compile(src,'clock.py','exec'))
r.film_transparent=True; r.image_settings.color_mode='RGBA'
tile=mat('tile','4a5566',.42,.15,bump=5); oak=mat('oak',tex='weathered_brown_planks',sc_=.5,dark='8a5f42'); dk=mat('dk',tex='weathered_brown_planks',sc_=.6,dark='4a342a'); plas=mat('plas',tex='white_plaster_02',sc_=.35,dark='e6e1d6'); stn=mat('stn',tex='concrete_wall_003',sc_=.35,dark='7f858f'); gold=mat('gold','e2ab45',.24,1,bump=8); fire=mat('win','ffcf8a',.5,0,'ff9d3c',3.2)
def tube(m,P,rad,n=8):
    P=[Vector(p) for p in P]; v=[]; N=len(P)
    for i,p in enumerate(P):
        d=(P[min(i+1,N-1)]-P[max(i-1,0)]).normalized(); a=d.cross(Vector((0,0,1))); a=(a if a.length>.01 else d.orthogonal()).normalized(); b=d.cross(a); q=rad[i] if isinstance(rad,(list,tuple)) else rad; v+=[tuple(p+(a*cos(2*pi*k/n)+b*sin(2*pi*k/n))*q) for k in range(n)]
    f=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(N-1) for k in range(n)]+[tuple(range(n))[::-1],tuple(range((N-1)*n,N*n))]; return obj('t',v,f,m,True)
def slope(wb,wt,ye,ze,yt,zt,lift=.35,x=0,sp=.3,rib=.075,under=True):
    """手前へ下る瓦屋根。wb=軒の半幅 wt=棟の半幅"""
    pt=lambda u,t:(x+u*(wb+(wt-wb)*t),ye+(yt-ye)*t,ze+(zt-ze)*t**1.3+lift*abs(u)**5*(1-t)**2)
    M_,K=24,8; g=[pt(-1+2*i/M_,k/K) for k in range(K+1) for i in range(M_+1)]; obj('s',g,[(k*(M_+1)+i,k*(M_+1)+i+1,(k+1)*(M_+1)+i+1,(k+1)*(M_+1)+i) for k in range(K) for i in range(M_)],tile,True)
    n=int(2*wb/sp)
    for i in range(n+1):
        X=-wb+2*wb*i/n; e=1 if abs(X)<=wt or wb==wt else (wb-abs(X))/(wb-wt)
        if e<.03: continue
        L=[pt(X/(wb+(wt-wb)*e*k/7),e*k/7) for k in range(8)]; tube(tile,[(a,b,c+rib*.5) for a,b,c in L],rib); p=L[0]; o=cyl(tile,rib*1.35,0,.05,0,0,.006); o.location=(p[0],p[1]-.03,p[2]+rib*.3)
    for s in(-1,1): tube(tile,[(a,b,c+rib) for a,b,c in[pt(s,k/7) for k in range(8)]],rib*1.7)
    if under:
        for dz,th,m in((-.04,.05,plas),(-.16,.07,dk)): tube(m,[(a,b+.1-dz,c+dz) for a,b,c in[pt(-1+i/12,0) for i in range(25)]],th,4)
        for i in range(int(2*wb/.36)): X=-wb+.18+i*.36; a=pt(X/wb,0); rod(dk,(a[0],a[1]+.12,a[2]-.13),(a[0],a[1]+1.2,a[2]-.02),.045,4)
def ridge(w,y,z,x=0,q=.16): box(tile,x-w,x+w,y-q,y+q,z-.05,z+q*1.7,.03); tube(tile,[(x-w-.05,y,z+q*2),(x+w+.05,y,z+q*2)],q*.75); [cyl(tile,q*1.5,y-q-.04,y+q+.04,x+s*w,z+q*1.2,.03) for s in(-1,1)]
def wallstones(x0,x1,z0,z1,y,rh,bw,cur=None):
    n=max(1,round((z1-z0)/rh)); rh=(z1-z0)/n
    if not cur: box(mat('gap','0b0a0a',.95),x0,x1,y-.02,y+.3,z0,z1,0)
    else: [box(mat('gap','0b0a0a',.95),-(x1+cur(k/n))+.1,x1+cur(k/n)-.1,y-cur(k/n)*.5+.1,y+3,z0+k*rh,z0+(k+1)*rh,0) for k in range(n)]
    for k in range(n):
        u=x0-R.uniform(0,bw)
        while u<x1:
            w=bw*R.uniform(.6,1.5); a,b=max(u,x0),min(u+w,x1); u+=w; zz=z0+k*rh; f=cur((zz+rh/2-z0)/(z1-z0)) if cur else 0; 
            if b-a<.08: continue
            a2,b2=a,b
            if cur: h=x1+f; a2,b2=[c*h/x1 for c in(a,b)]
            d=R.uniform(0,.09); o=box(stn,a2+.015,b2-.015,-.4,0,.012,rh-.012,.05*min(1,rh)); o.location=(0,y-f*.5-d,zz)
def lattice(x,z,w,h,y,n): box(fire,x-w/2,x+w/2,y-.012,y+.0,z,z+h,0); [box(dk,x-w/2+w*(i+.5)/n-.035,x-w/2+w*(i+.5)/n+.035,y-.07,y-.015,z,z+h,.004) for i in range(n)]; box(dk,x-w/2-.08,x+w/2+.08,y-.08,y+.04,z-.1,z,.01); box(dk,x-w/2-.08,x+w/2+.08,y-.08,y+.04,z+h,z+h+.09,.01)
def crest(m,x,z,y,q):
    for a,b in((q,q*.84),): o=prism(m,circ(a),[circ(b)[::-1]],-.04,.04,.01); o.location=(x,y,z)
    for cx,cz in((-.29,-.32),(.29,-.32),(0,.24)): box(m,x+(cx-.24)*q,x+(cx+.24)*q,y-.04,y+.03,z+(cz-.24)*q,z+(cz+.24)*q,.015*q)
r.resolution_y=RES
GV=int(WHAT[4:] or 1) if WHAT.startswith('gate') else 0
if GV or WHAT=='path':
    cam.lens=36*10/8.4; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; co.location=(0,-10,1.7); co.rotation_euler=(pi/2,0,0); cam.shift_y=(3.1-1.7)/8.4; r.resolution_x=int(RES*(2.6 if GV else .5))
    def flags(y0,y1,W,z=0,holes=False):
        y=y0
        while y<y1:
            d=R.uniform(.7,1.2); u=-W-R.uniform(0,1)
            while u<W: w=R.uniform(.8,1.9); q=R.uniform(0,.035); box(stn,u+.02,u+w-.02,y+.02,min(y+d,y1)-.02,z-.3,z-q,.03); u+=w
            y+=d
if GV:
    PO=[oak,mat('blkg','100d0e',.2,0,bump=3),mat('redg','8e1a10',.22,0,bump=3)][GV-1]; ME=[iron,gold,gold][GV-1]
    flags(-9,-.05,12)
    for s in(-1,1):
        box(PO,s*2-.36,s*2+.36,-.5,.3,0,4.0,.04); [box(ME,s*2-.385,s*2+.385,-.525,.3,z,z+.17,.012) for z in(.0,1.5,3.1)]; [cyl(gold,.045,-.56,-.5,s*2+a,z+.085,.01) for z in(1.5,3.1) for a in(-.22,0,.22)]
        box(PO,s*2.95-.2,s*2.95+.2,-.3,.2,0,3.9,.03); box(dk,min(s*2.36,s*2.75),max(s*2.36,s*2.75),-.05,.1,0,3.4,.01)
        # 塀
        X0,X1=(3.15,12.6); a,b=sorted((s*X0,s*X1)); wallstones(a,b,-.05,2.0,.1,.5,.75); box(plas,a,b,.05,.4,2.0,3.5,0); box(dk,a,b,-.02,.05,2.0,2.14,.01); box(dk,a,b,-.02,.05,3.36,3.5,.01)
        for i in range(6): x=s*(4.3+i*1.5); (prism(M['dark'] if 'dark' in M else mat('dark','070605',.9),circ(.17,32,x,2.75),[],.0,.06,.01) if i%2 else box(mat('dark','070605',.9),x-.11,x+.11,.0,.06,2.5,3.0,0))
        slope((X1-X0)/2+.05,(X1-X0)/2+.05,-.55,3.55,.22,4.1,0,(a+b)/2,.26,.065); ridge((X1-X0)/2,.22,4.08,(a+b)/2,.12)
        # かがり火の台
        x=s*3.35; y=-2.0
        for k in range(3): an=2*pi*k/3+.5; rod(iron,(x+.42*cos(an),y+.42*sin(an),0),(x+.05*cos(an+pi),y+.05*sin(an+pi),1.35),.03)
        for k in range(12): an=2*pi*k/12; rod(iron,(x+.16*cos(an),y+.16*sin(an),1.15),(x+.33*cos(an),y+.33*sin(an),1.68),.017)
        for q,z in((.2,1.27),(.27,1.47),(.33,1.66)): tube(iron,[(x+q*cos(2*pi*k/24),y+q*sin(2*pi*k/24),z) for k in range(25)],.02,6)
        for k in range(6): an=k*1.05; rod(mat('coal','ff7a22',.8,0,'ff4a08',2.4),(x-.2*cos(an),y-.2*sin(an),1.42+k*.03),(x+.2*cos(an),y+.2*sin(an),1.5+k*.03),.045,7)
        point((x,y-.1,2.15),330,(1,.5,.18),.16)
    box(PO,-3.5,3.5,-.62,.32,3.42,4.02,.05); [box(ME,x-.09,x+.09,-.65,.33,3.4,4.04,.012) for x in(-3.3,-2,2,3.3)]; crest(gold,0,3.72,-.66,.25); [crest(gold,x,3.72,-.66,.14) for x in(-1.15,1.15)]
    box(plas,-3.2,3.2,-.1,.1,4.0,4.6,0)
    for x in(-2.9,-1.75,-.58,.58,1.75,2.9): box(PO,x-.13,x+.13,-1.25,.2,4.02,4.26,.03)
    box(PO,-4.0,4.0,-1.3,-1.08,4.22,4.42,.03); slope(4.35,4.05,-1.75,4.4,.25,5.75,.3,0,.29,.08); ridge(4.0,.25,5.75,0,.2)
    for s in(-1,1): tube(tile,[(s*4.05,.25,5.95),(s*4.2,.2,6.3),(s*4.1,.15,6.6),(s*4.32,.1,6.85)],[.2,.17,.11,.03])
    area((-7,-9,9),(0,0,3),3,3,900,(.42,.56,1)); area((0,-6,-.3),(0,0,4.6),7,.6,50,(1,.55,.25)); area((3,9,8),(0,0,4),4,3,700,(.4,.55,1))
elif WHAT=='path':
    flags(.3,4.2,2.4)
    for k in range(13): zz=.2*(k+1); y=4.2+k*.75; u=-2.4-R.random(); 
    for k in range(13):
        zz=.2*(k+1); y=4.2+k*.75; u=-2.5-R.random()
        while u<2.5: w=R.uniform(.9,1.8); box(stn,u+.01,u+w-.01,y,y+.85,zz-.3,zz-R.uniform(0,.015),.03); u+=w
    for s in(-1,1):
        for k in range(4):
            x=s*2.05; y=2.4+k*3.1; z=max(0,(y-4.2)/.75*.2) if y>4.2 else 0; o=[lathe(stn,[(0,.0),(.36,0),(.36,.16),(.15,.24),(.13,1.05),(.34,1.18),(.34,1.28),(0,1.28)],6),lathe(fire,[(0,1.28),(.2,1.28),(.2,1.62),(0,1.62)],6),lathe(stn,[(0,1.62),(.52,1.6),(.5,1.68),(.2,1.9),(.1,1.96),(.1,2.06),(0,2.14)],6)]
            for q in o: q.location=(x,y,z)
            [setattr(p,'use_smooth',False) for q in o for p in q.data.polygons]; point((x*.86,y-.35,z+1.5),42,(1,.55,.22),.1); wallstones(*sorted((s*2.6,s*4.5)),0,3.4,y-1,.45,.7) if k==0 else None
    area((-3,-2,8),(0,6,0),3,3,260,(.45,.58,1))
elif WHAT.startswith('door'):
    # 扉 door1〜door10。進むほど豪華になる
    n=int(WHAT[4:]); r.resolution_x=int(RES*1.62/3.42); cam.type='ORTHO'; cam.ortho_scale=3.42; cam.sensor_fit='VERTICAL'; co.location=(0,-9,1.71); co.rotation_euler=(pi/2,0,0)
    red=mat('red','8e1a10',.16,0,bump=3); blk=mat('blk','0c0a0b',.12,0,bump=3); leaf=mat('leaf','d79a2c',.33,1,bump=2.2); old=mat('old',tex='weathered_brown_planks',sc_=.55,dark='8b7a68'); jade=mat('jade','0c6b4a',.08,0,'0f8f60',.25); ruby=mat('ruby','8a0a14',.05,0,'c01020',.3)
    for m in(red,blk):
        q=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs; q['Coat Weight'].default_value=1; q['Coat Roughness'].default_value=.04
    def stud(m,x,z,q=.08,y=-.1): o=lathe(m,[(q,0),(q*.93,q*.44),(q*.56,q*.81),(0,q*.94)],20); o.rotation_euler=(pi/2,0,0); o.location=(x,y,z)
    def band(m,z,h=.2,y=-.1): box(m,-.81,.81,y,.06,z,z+h,.012)
    def frame(m,x0,x1,z0,z1,w=.05,y0=-.11,y1=-.05): box(m,x0,x1,y0,y1,z0,z0+w,.012); box(m,x0,x1,y0,y1,z1-w,z1,.012); box(m,x0,x0+w,y0,y1,z0,z1,.012); box(m,x1-w,x1,y0,y1,z0,z1,.012)
    def pull(m,big=1): o=lathe(m,[(.17*big,0),(.16*big,.03),(.07*big,.06),(0,.07)],24); o.rotation_euler=(pi/2,0,0); o.location=(.52,-.1,1.55); tube(m,[(.52+.13*big*sin(2*pi*k/24),-.2,1.42+.13*big*cos(2*pi*k/24)) for k in range(25)],.022*big)
    def wave(m,x0,x1,z0,z1,q=.13,y=-.075):
        k=0; z=z0
        while z<z1-q*.4:
            x=x0+(q if k%2 else 0)
            while x<=x1+.001:
                for e in(1,.66,.33): tube(m,[(min(x1,max(x0,x+q*e*cos(pi*i/12))),y,min(z1,z+q*e*sin(pi*i/12))) for i in range(13)],.009,5)
                x+=2*q
            z+=q*.62; k+=1
    def corner(m,x,z,sx,sz,q=.3): o=prism(m,[(0,0),(sx*q,0),(sx*q*.8,sz*q*.2),(sx*q*.42,sz*q*.24),(sx*q*.24,sz*q*.42),(sx*q*.2,sz*q*.8),(0,sz*q)][::sx*sz],[],-.02,.02,.008); o.location=(x,-.13,z)
    wood={1:old,2:oak,3:oak,4:oak,5:blk,6:red,7:red,8:blk,9:red,10:leaf}[n]
    if n<=4:
        for i in range(5): box(wood,-.8+i*.32+(.012 if n==1 else .004),-.8+(i+1)*.32-(.012 if n==1 else .004),-.06+(R.uniform(0,.03) if n==1 else 0),.06,(R.uniform(0,.05) if n==1 else 0),3.42,.012)
    else: box(wood,-.81,.81,-.06,.06,0,3.42,.01)
    if n==1:
        for z in(.45,1.65,2.8): band(old,z,.22,-.12)
        [stud(iron,x,z+.11,.035,-.12) for z in(.45,1.65,2.8) for x in(-.6,.6)]; tube(mat('rope','8c7446',.95,bump=30),[(.52+.1*sin(2*pi*k/20),-.17,1.42+.13*cos(2*pi*k/20)) for k in range(21)],.024)
    elif n in(2,3,4):
        for z in((.3,1.55,2.8) if n==2 else (.12,1.0,1.9,2.75,3.16)): band(iron,z)
        if n==2: [stud(iron,-.64+i*.32,z+.1,.045) for z in(.3,1.55,2.8) for i in range(5)]
        else:
            [stud(gold if n==4 else iron,-.64+i*.32,z,.08 if n==4 else .07) for z in(.22,1.1,2.0,2.85,3.26) for i in range(5)]; [stud(iron,-.48+i*.32,z,.05,-.06) for z in(.62,1.5,2.42) for i in range(4)]
        pull(iron)
    elif n in(5,6):
        for z in(.12,1.0,1.9,2.75,3.16): band(iron if n==5 else blk,z,.2)
        [stud(gold,-.64+i*.32,z,.085) for z in(.22,1.1,2.0,2.85,3.26) for i in range(5)]
        if n==6: [box(gold,-.81,.81,-.112,-.09,z+e,z+e+.018,.004) for z in(.12,1.0,1.9,2.75,3.16) for e in(0,.182)]; [stud(gold,-.48+i*.32,z,.05,-.06) for z in(.62,1.5,2.42) for i in range(4)]
        pull(gold,1.1)
    else:
        frame(gold if n<10 else red,-.81,.81,0,3.42,.1 if n<9 else .13,-.12); zs=((.2,1.02),(1.14,2.3),(2.42,3.22))
        for k,(z0,z1) in enumerate(zs):
            frame(gold if n<10 else red,-.62,.62,z0,z1,.045)
            if n==7: [stud(gold,-.46+i*.23,z,.05,-.06) for z in(z0+.16,z1-.16) for i in range(5)]
            if n==10: box(mat('lap','0b1f6b',.12,0),-.6,.6,-.075,-.05,z0+.03,z1-.03,.01)
            if n in(8,10): wave(gold,-.56,.56,z0+.06,z1-.08,.13,-.075 if n==8 else -.082)
            if n==9: box(leaf,-.56,.56,-.085,-.05,z0+.06,z1-.06,.01); wave(mat('dg','8a5410',.3,1),-.52,.52,z0+.1,z1-.1,.1,-.09) if k!=1 else None
            if n>=8: [corner(gold,sx*.6,z,-sx,sz,.26 if n<10 else .3) for sx in(-1,1) for z,sz in((z0+.02,1),(z1-.02,-1))]
        q={7:.3,8:.36,9:.4,10:.45}[n]; o=lathe({7:blk,8:red,9:red,10:red}[n],[(q*1.02,0),(q,.05),(0,.055)],64); o.rotation_euler=(pi/2,0,0); o.location=(0,-.07,1.72); crest(gold,0,1.72,-.15,q)
        if n>=9: [stud(ruby if i%2 else jade,1.0*q*1.22*cos(2*pi*i/12),1.72+q*1.22*sin(2*pi*i/12),.05,-.09) for i in range(12)]
        if n==10: [stud(ruby if (i+j)%2 else jade,(-.745,.745)[j],.2+i*.43,.052,-.12) for i in range(8) for j in(0,1)]
        [stud(gold,-.745+j*1.49,.2+i*.43,.05,-.12) for i in range(8) for j in(0,1)] if n in(8,9) else None
        pull(gold,1.15)
        if n>=9:
            tas=mat('tas','b01c22' if n==9 else '3a1a6a',.8,bump=40); tube(tas,[(.52,-.22,1.28),(.52,-.24,1.0)],.022); tube(gold,[(.52,-.24,1.02),(.52,-.24,.94)],.05); [tube(tas,[(.52+.035*cos(a),-.24+.035*sin(a),.95),(.52+.06*cos(a),-.24+.06*sin(a),.62)],.016,5) for a in[2*pi*i/10 for i in range(10)]]
    area((-3,-4,1.6),(0,0,1.4),1.5,3,130,(1,.56,.24)); area((3,-4,1.2),(0,0,1.4),1.5,2,60,(1,.5,.2)); area((0,-5,6),(0,0,2),3,2,110,(.45,.58,1)); n<5 and area((0,-6,2),(0,0,1.7),3,3,150,(1,.8,.6)); bg[1].default_value=.12 if n<5 else .1; bg[0].default_value=(.4,.5,.9,1) if n<5 else (.9,.7,.6,1)
elif WHAT=='keep':
    r.resolution_x=int(RES*1.0); cam.lens=36*70/32.6; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; co.location=(0,-70,2); co.rotation_euler=(pi/2,0,0); cam.shift_y=(14.8-2)/32.6
    wallstones(-9.2,9.2,-1,5.6,-9,.75,1.25,lambda t:2.6*(1-t)**1.8); box(plas,-9.2,9.2,-8.5,0,4,5.6,0)
    z=5.6; T=[(8.4,-8.6,3.0,6),(6.9,-7.2,2.8,5),(5.5,-5.9,2.6,4),(4.2,-4.7,2.5,3),(3.1,-3.6,2.6,3)]
    for i,(a,y,h,n) in enumerate(T):
        box(plas,-a,a,y,0,z,z+h,0); box(dk,-a-.03,a+.03,y-.08,y+.1,z,z+.75,.02); [box(dk,a*(2*k/(2*n)-1)-.07,a*(2*k/(2*n)-1)+.07,y-.1,y,z,z+.78,.01) for k in range(2*n+1)]
        for k in range(n): lattice(a*(2*(k+.5)/n-1),z+1.05,.95 if i<4 else 1.1,1.0,y-.02,5)
        z+=h; last=i==4; nx=T[i+1] if not last else None; ov=1.35-.08*i
        if last: slope(a+ov,a*.62,y-ov,z-.1,-1.2,z+2.6,.45,0,.34,.085); zt=z+2.6; ridge(a*.66,-1.2,zt,0,.24)
        else: slope(a+ov,nx[0]+.1,y-ov,z-.1,nx[1]-.02,z+1.45,.4,0,.34,.085)
        if i in(0,2,3): # 破風
            b=(2.7,0,1.9,1.35)[i]; hh=b*.72; yy=y-ov+.35; zz=z+.12; obj('hf',[(-b,yy,zz),(b,yy,zz),(0,yy,zz+hh)],[(0,1,2)],plas)
            for s in(-1,1):
                tube(dk,[(s*b*1.16,yy-.12,zz-.1),(s*b*.55,yy-.12,zz+hh*.42),(0,yy-.12,zz+hh+.04)],.1); L=[(s*b*1.2,yy-.05,zz+.0),(s*b*.55,yy-.05,zz+hh*.5),(0,yy-.05,zz+hh+.18)]
                for q in range(7): tube(tile,[(p[0],p[1]+q*.3,p[2]) for p in L],.13)
            crest(gold,0,zz+hh*.36,yy-.06,b*.19); ridge(.05,yy+.8,zz+hh+.16,0,.13)
        if not last: z+=1.45
    for s in(-1,1): x=s*T[4][0]*.62; tube(gold,[(x-s*.1,-1.2,zt+.4),(x+s*.22,-1.2,zt+.75),(x+s*.2,-1.2,zt+1.25),(x-s*.12,-1.2,zt+1.7),(x-s*.05,-1.2,zt+2.2)],[.34,.36,.27,.16,.06]); [obj('f',[(x-s*.1,-1.2,zt+2.0),(x+s*q,-1.2,zt+2.75),(x+s*q*.2,-1.2,zt+2.3)],[(0,1,2)],gold) for q in(-.6,.55)]
    area((-22,-30,34),(0,-4,14),7,7,24000,(.5,.64,1)); area((0,-20,-1),(0,-6,9),20,2,1500,(1,.55,.24)); area((16,12,30),(0,-3,16),8,8,9000,(.45,.6,1))
    y_=0
    z=5.6
    for i,(a,y,h,n) in enumerate(T): area((0,y-2.2,z+.2),(0,y,z+2.4),2*a,.3,90+20*a,(1,.6,.28)); z+=h+1.45
    bg[0].default_value=(.35,.45,.8,1); bg[1].default_value=.06; sc.view_settings.exposure=.5
else:
    on=WHAT=='lamp1'; r.resolution_x=int(RES*.72); cam.type='ORTHO'; cam.ortho_scale=2.6; cam.sensor_fit='VERTICAL'; co.location=(0,-9,.0); co.rotation_euler=(pi/2,0,0)
    pap=mat('pap','d99a52' if on else '6a6054',.75,0,'ff7d1c' if on else None,.62 if on else 0); blk=mat('blk','15100d',.35,bump=8)
    P=[]; N=64
    for i in range(N+1): t=-1+2*i/N; P.append((.38+.4*math.sqrt(max(0,1-(abs(t)**2.6)))+.014*cos(i*pi/2),.86*t))
    lathe(pap,P,64)
    for s in(-1,1): lathe(blk,[(.0,s*.84),(.41,s*.84),(.42,s*.86),(.42,s*1.0),(.38,s*1.02),(0,s*1.02)][::s],48)
    tube(iron,[(-.36,0,1.0),(-.3,0,1.17),(0,0,1.25),(.3,0,1.17),(.36,0,1.0)],.02)
    # 紙に描いた三つ積みの印
    for cx,cz in((-.17,-.2),(.17,-.2),(0,.14)):
        g=[(cx+a*.028,cz+b*.028) for b in range(-5,6) for a in range(-5,6)]; f=lambda x,z:(x,-(math.sqrt(max(.01,(.4+.4*math.sqrt(max(0,1-abs(z/.86)**2.6)))**2-x*x))+.006),z); obj('k',[f(*p) for p in g],[(j*11+i,j*11+i+1,(j+1)*11+i+1,(j+1)*11+i) for j in range(10) for i in range(10)],mat('ink','1a0d08',.8),True)
    area((-3,-4,3),(0,0,0),2,2,70 if on else 60,(.6,.7,1) if not on else (1,.7,.45)); area((3,-4,-1),(0,0,0),2,2,30,(1,.6,.3)); bg[0].default_value=(.4,.45,.7,1); bg[1].default_value=.12
r.filepath=f'{OUT}/{WHAT}.png'; bpy.ops.render.render(write_still=True)
