# 観覧車。車軸の高さを z=0 とする。半径17m、地面は z=-21
RW,GZ=17,-21; K_=WHAT.split('_')[1]; bz=mat('wbronze','8a6234',.38,1,bump=3); ir=mat('wiron','37342f',.5,.85,bump=3); CD=90
def wheel():
    for y in(-1.25,1.25):
        for a,b in((17.25,16.75),(14.6,14.3)): prism(oak if a>15 else ir,circ(a,160),[circ(b,160)[::-1]],y-.18,y+.18,.04)
        prism(ir,circ(17.33,160),[circ(17.2,160)[::-1]],y-.24,y+.24,.02)
        # 二つの輪のあいだの組みひも
        f=lambda t,s,o,y=y:((15.68+.72*s)*cos(t),y-.1*o,(15.68+.72*s)*sin(t)); braid(bz,f,24,.12,1200)
        for i in range(16):
            t=2*pi*i/16+pi/16; d=Vector((cos(t),0,sin(t))); n_=Vector((-sin(t),0,cos(t))); o=box(oak,1.5,14.4,-.13,.13,-.2,.2,.04); o.rotation_euler=(0,-t,0); o.location=(0,y,0)
            for q in(6,10): a=d*q; prism(bz,circ(.36,20,a.x,a.z),[],y-.2,y+.2,.03)
        for q in(6,10): prism(ir,circ(q+.1,120),[circ(q-.1,120)[::-1]],y-.1,y+.1,.02)
        for i in range(16):
            t=2*pi*i/16; P=[(q*cos(t+s),y,q*sin(t+s)) for q,s in((6,-.196),(8,0),(10,.196))]; Q=[(q*cos(t+s),y,q*sin(t+s)) for q,s in((6,.196),(8,0),(10,-.196))]; tube(ir,P,.06); tube(ir,Q,.06)
    for i in range(48): t=2*pi*i/48; rod(ir,(17*cos(t),-1.3,17*sin(t)),(17*cos(t),1.3,17*sin(t)),.06)
    for i in range(8): t=2*pi*i/8; rod(bz,(17*cos(t),-1.6,17*sin(t)),(17*cos(t),1.6,17*sin(t)),.2,20)
    cyl(ir,.9,-2.0,2.0); prism(oak,circ(2.5,64),[circ(1.0,48)[::-1]],-1.75,-1.1,.08); prism(bz,circ(2.62,64),[circ(2.4,64)[::-1]],-1.9,-1.05,.05); cyl(bz,1.9,-2.1,-1.6); spiral3(ir,0,-2.13,0,1.75,.09)
def legs(front):
    ys=(-2.6,) if front else (2.6,)
    for y in ys:
        for s in(-1,1):
            o=box(oak,-.55,.55,-.42,.42,-23.4,.6,.08); o.rotation_euler=(0,-s*.40*-1,0); o.location=(0,y,0)
            for q in(.25,.5,.75): 
                z=-21*q/1; o=box(bz,-.66,.66,-.52,.52,z-.22,z+.22,.04); o.rotation_euler=(0,s*.40,0); o.location=(0,y,0)
        box(oak,-5.4,5.4,y-.3,y+.3,-13.3,-12.6,.06)
        cyl(ir,1.15,y-.6,y+.6); cyl(bz,.8,y-.75,y+.4)
        if front: cyl(ir,2.15,y-.7,y-.3); prism(bz,circ(2.3,64),[circ(2.0,64)[::-1]],y-.85,y-.3,.05); spiral3(mat('gold','c79a45',.35,1,bump=3),0,y-.76,0,1.85,.1)
        if front: prism(ir,circ(1.4,48),[circ(1.15,48)[::-1]],y-.65,y+.3,.05)
def gondola(lit):
    """原点はつり軸。鳥かごのような青銅の籠と、銅の屋根"""
    g=mat('gl','ffdfae',.4,0,'ffb45a',3.2) if lit else mat('gl0','18242c',.12,.1)
    rod(ir,(0,0,0),(0,0,-1.1),.09); prism(bz,circ(.26,24),[],-.35,.35,.05)
    lath(copper,[(0,-.75),(.12,-.8),(.2,-1.05),(.5,-1.25),(1.1,-1.45),(1.75,-1.85),(1.85,-1.98),(1.7,-1.98)]); lath(oak,[(1.45,-3.35),(1.52,-3.35),(1.55,-3.5),(1.42,-4.05),(1.15,-4.4),(.4,-4.55),(0,-4.58)]); lath(bz,[(1.5,-3.3),(1.62,-3.32),(1.62,-3.48),(1.5,-3.5)]); lath(bz,[(1.55,-1.95),(1.66,-1.97),(1.66,-2.1),(1.55,-2.12)])
    lath(g,[(1.38,-2.0),(1.38,-3.4)]); braid(bz,lambda t,s,o:((1.56+.03*o)*cos(t),(1.56+.03*o)*sin(t),-3.76+.17*s),9,.05,360)
    for i in range(12): t=2*pi*i/12+.13; rod(bz,(1.5*cos(t),1.5*sin(t),-2.05),(1.5*cos(t),1.5*sin(t),-3.4),.05); 
    for i in range(12):
        t0=2*pi*i/12+.13; tube(bz,[(1.5*cos(t0+q*.5236),1.5*sin(t0+q*.5236),-2.35+.28*sin(q*pi)) for q in[j/8 for j in range(9)]],.035)
    if lit: point((0,0,-2.6),90,(1,.7,.36),.3); lath(mat('gl2','fff0cc',.4,0,'ffd28a',14),[(0,-2.4),(.22,-2.5),(.28,-2.75),(.2,-3),(0,-3.05)])
def scene():
    f=lambda x,y:GZ+(0 if y<14 and abs(x)<200 else max(0,min(1,(y-14)/60))*hillf(x,y,.8,1.5)+max(0,y-60)*.02+max(0,min(1,(y-260)/600))*max(0,noise.fractal(Vector((x*.0022,y*.0016,4)),1,2,7)*.6+.5)*150)
    ground(grassm('gn','3c4632','232b22','4a3a4e',.5),-900,900,-70,1400,f,260,240)
    pav=stone('pav','8c887c',.9,.12); o=lath(pav,[(0,.1),(15,.1),(15.2,-.3)],0,-2,GZ,128); box(pav,-3,3,-70,-14,GZ-.5,GZ+.12,.05)
    # 乗り場
    st=stone('wall','a39c8c',1.5,.42); box(pav,-5,5,-4.6,3.4,GZ,GZ+1.0,.06); [box(st,-5-i*.4,5+i*.4,-4.6-i*.4,-4.2,GZ,GZ+1.0-i*.25,.03) for i in range(1,4)]
    RR=random.Random(4)
    H=[(-34,16,.35),(-25,26,.1),(-44,30,.5),(-15,40,-.2),(28,18,-.35),(38,27,-.6),(20,36,.1),(50,20,-.4),(6,52,.15),(-56,22,.6),(60,40,-.5),(-30,58,.2),(33,62,-.2),(-70,48,.5),(74,30,-.7)]
    for i,(x,y,a) in enumerate(H): house(x,y,f(x,y)-.3,RR.uniform(6,8),RR.uniform(8,11),RR.uniform(3.2,5),a,.85,i,thatch if i%4==1 else None)
    rtower(-49,44,f(-49,44),27); rtower(45,80,f(45,80),30,2.8)
    for x,y in((-19,7),(20,9)): menhir(x,y,GZ,5)
    for i in range(46):
        x=RR.choice([-1,1])*RR.uniform(14,110); y=RR.uniform(24,130)
        if min(math.hypot(x-a,y-b) for a,b,_ in H)>8: tree(x,y,f(x,y),RR.uniform(6,11),i,('222c18','2a3420','1c2616'),160)
    [fog(y,GZ-5,GZ+h,a,'7f9ab8',sd=y,es=.3) for y,h,a in((22,7,.3),(48,14,.5),(95,26,.6),(180,45,.6),(420,110,.75))]
    for i in range(12):
        x=(-1)**i*(17+3.2*(i//2)*1.0); y=-9+(i//2)*3.0
        if abs(x)>16: rod(ir,(x,y,GZ),(x,y,GZ+3.2),.08); box(mat('lan','ffd08a',.5,0,'ffa845',16),x-.2,x+.2,y-.2,y+.2,GZ+3.0,GZ+3.5,.05); lath(ir,[(.34,3.5),(0,3.85)],x,y,GZ,8); point((x,y-.3,GZ+2.9),200,(1,.62,.28),.2)
if K_=='wh': wheel(); frame(-18.5,18.5,-18.5,18.5,44,0,CD)
if K_=='legF': legs(1); frame(-13,13,-22.5,2.5,44,0,CD)
if K_=='legB': legs(0); frame(-13,13,-22.5,2.5,44,0,CD)
if K_ in('g0','g1'): gondola(K_=='g1'); frame(-2.5,2.5,-5,.5,88,-2.4,60)
if K_=='bg': scene(); frame(-62,62,-34,24,20,0,CD)
if K_=='top':
    # いちばん上のかごから見る夜の町
    scene(); a=set(sc.objects); r.film_transparent=True; r.image_settings.color_mode='RGBA'; r.resolution_x=int(2000*SC); r.resolution_y=int(1250*SC); cam.lens=24; cam.sensor_width=36; cam.clip_start=.05; cam.clip_end=9000; co.location=(0,-34,17); co.rotation_euler=(pi/2-.2,0,0)
    q=lambda x,y,z:tuple(co.matrix_world@Vector((x,y,-z))); bpy.context.view_layer.update()
    for i in range(6): x=-3+i*1.2; rod(bz,q(x,-1.0,1.9),q(x,.42,1.9),.035)
    for i in range(5): x0=-3+i*1.2; tube(bz,[q(x0+.6-.6*cos(t),.4+.5*sin(t),1.9) for t in[pi*j/16 for j in range(17)]],.035)
    rod(oak,q(-3,-.66,1.85),q(3,-.66,1.85),.06); [tube(bz,[q(-3+6*i/240,-.78+.06*sin(i/240*2*pi*14+2*pi*j/3),1.88-.03*cos(2*(i/240*2*pi*14+2*pi*j/3))) for i in range(241)],.022) for j in range(3)]; rod(oak,q(-3,-.92,1.85),q(3,-.92,1.85),.07)
    point(q(0,.7,.9),7,(1,.66,.32),.2)
night()
if K_ not in('bg','top'): area((8,-26,-12),(0,0,0),16,6,9000,(1,.66,.34)); area((-14,-22,18),(0,0,0),14,8,9500,(.5,.75,1))
done()
