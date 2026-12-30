# 灯台。海面 z=0。カメラは高さ26m
K_=WHAT.split('_')[1]
def sea(dawn):
    m=mat('sea','0a2a33' if not dawn else '17434c',.12); nt,b,L=nodes(m); tc=nt.nodes.new('ShaderNodeTexCoord'); hs=[]
    for sc_,de,st_,di in((.02,4,.7,9),(.11,6,.6,1.6),(.7,5,.4,.3)):
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc_; n.inputs['Detail'].default_value=de; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.5,1,1); L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],n.inputs[0]); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=st_; bp.inputs['Distance'].default_value=di; L(n.outputs[0],bp.inputs['Height'])
        if hs: L(hs[-1].outputs[0],bp.inputs['Normal'])
        hs.append(bp)
    L(hs[-1].outputs[0],b.inputs['Normal']); obj('sea',[(-20000,-85,0),(20000,-85,0),(20000,20000,0),(-20000,20000,0)],[(0,1,2,3)],m)
def cliff():
    m=mat('cl','5f5b55',.95); nt,b,L=nodes(m)
    if not m.get('d'):
        m['d']=1; N=nt.nodes.new; tc=N('ShaderNodeTexCoord'); a=N('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=(.05 if K_[:2]=='bg' else .5); a.inputs['Detail'].default_value=14; mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,3); L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],a.inputs[0]); rp=N('ShaderNodeValToRGB'); L(a.outputs[0],rp.inputs[0]); E=rp.color_ramp.elements; E[0].position=.35; E[0].color=lin('2f2e2c'); E[1].position=.65; E[1].color=lin('8a867b')
        ge=N('ShaderNodeNewGeometry'); s=N('ShaderNodeSeparateXYZ'); L(ge.outputs['Normal'],s.inputs[0]); mr=N('ShaderNodeMapRange'); mr.inputs[1].default_value=.72; mr.inputs[2].default_value=.88; L(s.outputs[2],mr.inputs[0]); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; L(mr.outputs[0],mx.inputs[0]); L(rp.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=lin('56632f'); L(mx.outputs[2],b.inputs['Base Color']); bp=N('ShaderNodeBump'); bp.inputs['Distance'].default_value=(3 if K_[:2]=='bg' else .5); L(a.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    return m
def headland(cx,cy,wx,wy,h,sd,n=300):
    def f(x,y):
        u,v=(x-cx)/wx,(y-cy)/wy; q=1-math.sqrt(u*u+v*v)+noise.fractal(Vector((x*.006+sd,y*.006,sd)),1,2.1,8)*.22; e=max(0,min(1,q*3.4)); e=e*e*(3-2*e); return -6+e*(h+noise.fractal(Vector((x*.015,y*.015,sd)),1,2,6)*h*.14+min(1,max(0,q))*h*.6)
    m=cliff()
    V=[(cx+wx*1.4*(2*i/n-1),cy+wy*1.4*(2*j/n-1)) for j in range(n+1) for i in range(n+1)]; obj('h',[(x,y,f(x,y)) for x,y in V],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],m,True); return f
def bg(dawn):
    sea(dawn); f=headland(-460,560,330,220,60,1.3); g=headland(560,760,420,260,85,5.2); headland(-1500,2600,1100,420,230,3.1); headland(1500,3600,1500,500,330,7.7); headland(100,5200,1500,500,300,9.1)
    for i,(x,y) in enumerate(((-330,470),(-352,478),(-312,492),(-372,505),(-340,510),(-300,520),(-395,520))): house(x,y,f(x,y)-1,13,17,8,.3*((-1)**i),.9,i)
    rtower(-420,560,f(-420,560)-1,52,5)
    for k in range(9): x,y=360+k*17,640+40*sin(k); menhir(x,y,g(x,y),15)
    if dawn: [fog(y,0,h,a,'f0c9a8',9000,y,.004,.8) for y,h,a in((420,26,.35),(1200,90,.5),(3000,330,.6))]
    else: [fog(y,0,h,a,'7f9ab8',9000,y,.004,.22) for y,h,a in((300,24,.4),(700,60,.55),(1200,140,.65),(3000,420,.7))]
def tower():
    st=stone('wall','9b978c',1.05,.45); cs=carved('trim','a39e90',.3)
    # 岩の台
    V=[];n=200;f_=lambda x,y:-9+ (lambda q:(max(0,min(1,q*3))**.8)*(8.6+noise.fractal(Vector((x*.16,y*.16,2)),1,2.1,8)*1.3))(1.12-math.hypot(x/15,(y)/9)+noise.fractal(Vector((x*.12,y*.12,7)),1,2,6)*.18)
    rk=cliff(); obj('rk',[(-20+40*i/n,-12+24*j/n,f_(-20+40*i/n,-12+24*j/n)) for j in range(n+1) for i in range(n+1)],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],rk,True)
    lath(st,[(4.6,-3),(4.2,0),(3.55,6),(3.1,12),(2.8,18.5)]); lath(cs,[(4.35,-1),(4.5,.2),(4.25,.6),(4.1,.6)]); braid(cs,lambda t,s,o:((3.13+.06*o)*cos(t),(3.13+.06*o)*sin(t),12.6+.42*s),12,.11,720); [lath(cs,[(3.0,z-.1),(3.25,z-.08),(3.25,z+.08),(3.0,z+.1)]) for z in(11.9,13.3)]
    lath(cs,[(2.8,18.2),(3.1,18.6),(3.9,19.2),(3.9,19.55),(0,19.55)])
    for i in range(16): t=2*pi*i/16; o=box(cs,-.16,.16,-.5,.5,17.7,18.9,.05); o.rotation_euler=(0,0,t+pi/2); o.location=(3.05*cos(t),3.05*sin(t),0)
    blk_=mat('bi','1d1b19',.5,.8,bump=3)
    for i in range(24): t=2*pi*i/24; rod(blk_,(3.7*cos(t),3.7*sin(t),19.5),(3.7*cos(t),3.7*sin(t),20.6),.045)
    for z in(20.1,20.6): tube(blk_,[(3.7*cos(2*pi*i/64),3.7*sin(2*pi*i/64),z) for i in range(64)],.06,True)
    fire=mat('fire','ffcf80',.4,0,'ff9a30',26); lath(cs,[(2.0,19.5),(2.0,20.2),(1.85,20.2)]); lath(fire,[(0,20.5),(.75,20.7),(.95,21.4),(.7,22.2),(0,22.8)])
    for i in range(8): t=2*pi*i/8+.2; rod(blk_,(1.85*cos(t),1.85*sin(t),20.2),(1.85*cos(t),1.85*sin(t),23.3),.08)
    for i in range(8): t0=2*pi*i/8+.2; [tube(blk_,[(1.85*cos(t0+q*pi/4),1.85*sin(t0+q*pi/4),20.3+(2.9*q if s else 2.9*(1-q))) for q in[j/8 for j in range(9)]],.035) for s in(0,1)]
    lath(copper,[(2.25,23.2),(2.3,23.35),(1.5,24.1),(.6,24.8),(.25,25.6),(0,26.6)]); lath(bzl,[(0,26.4),(.22,26.6),(.22,26.85),(0,27.05)],n=24)
    for z,q in((4,3.78),(8.6,3.35),(15.6,2.93)): prism(winl,[(-.3,z),(.3,z),(.3,z+1),(0,z+1.5),(-.3,z+1)],[],-q-.02,-q+.4,.01); prism(cs,[(-.5,z-.2),(.5,z-.2),(.5,z+1.05),(0,z+1.85),(-.5,z+1.05)],[[(-.3,z),(-.3,z+1),(0,z+1.5),(.3,z+1),(.3,z)]],-q-.18,-q+.5,.03)
    prism(oak,[(-.7,0),(.7,0),(.7,1.6),(0,2.6),(-.7,1.6)],[],-4.3,-3.8,.03); spiral3(cs,0,-4.22,3.3,.8,.07)
    house(8.6,1.5,-1.2,5.4,6.5,3,-.35,1,3,thatch); menhir(-8,-1,-1.4,4.4); point((0,0,21.6),2600,(1,.6,.25),.6); point((8.4,-5,1.5),70,(1,.6,.3),.3)
def rocks(k):
    RR=random.Random(k*7+1); rk=cliff()
    for i in range(7):
        x=RR.gauss(0,7); y=RR.uniform(-3,4); h=RR.uniform(3,9)*(1.5-abs(x)/14); wd=RR.uniform(2,4.5); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=1); o=bpy.context.object; o.data.materials.append(rk)
        for v in o.data.vertices: p=v.co; q=p*1.1+Vector((i*7+k,0,0)); vd=noise.voronoi(q*1.6)[0]; d=.8+noise.fractal(q,1,2.1,7)*.5-(1-min(1,(vd[1]-vd[0])*3))*.12; v.co=Vector((p.x*wd*d*(1.15-.5*p.z),p.y*wd*d*.8,max(p.z,-.4)*h*d))
        [setattr(p,'use_smooth',True) for p in o.data.polygons]; o.location=(x,y,0)
def ship(az):
    """三本マストの帆船。船首は +x"""
    hull=mat('hull','3b2a1e',.55,0,bump=1.6); hul2=mat('hul2','6e2b2b',.5); sail=mat('sail','d9cdb2',.9,0,bump=.5); lant=mat('lant','ffd08a',.4,0,'ffa23c',30); a0=set(sc.objects); rg=mat('rg','241c15',.8)
    RG=[];n=16
    for j in range(25):
        u=j/24; x=-13+29*u; b=3.7*(math.sin(pi*min(1,(u*.82+.24)))**.55 if u<.93 else .55*(1-u)/.07*.55+.0); b=max(.05,3.7*(1-max(0,(u-.45)/.55)**2.6)*(1-.35*max(0,(.3-u)/.3)**2)); top=3.1+3.0*(u-.5)**2*3+(.9 if u<.26 else 0); kz=-1.6+2.6*max(0,(u-.86)/.14)**2
        RG.append([(x,b*s*(sin(q*pi/2)**.62),kz+(top-kz)*(1-cos(q*pi/2))**.9) for s,q in[(-1,1-i/(n/2)) for i in range(n//2)]+[(1,i/(n/2)) for i in range(n//2+1)]])
    obj('h',[p for q in RG for p in q],[(k*(n+1)+i,k*(n+1)+i+1,(k+1)*(n+1)+i+1,(k+1)*(n+1)+i) for k in range(24) for i in range(n)]+[tuple(range(n+1))[::-1]],hull,True)
    for s in(0,-1):
        P=[q[s] for q in RG]; tube(bzl,P,.13); tube(hul2,[(x,y*1.01,z-.75) for x,y,z in P],.22)
    obj('d',[p for q in RG for p in((q[0][0],q[0][1]*.97,q[0][2]-.7),(q[-1][0],q[-1][1]*.97,q[-1][2]-.7))],[(2*k,2*k+1,2*k+3,2*k+2) for k in range(24)],oak)
    rod(oak,(15,0,4.6),(23,0,7.6),.26); tube(rg,[(22.5,0,7.4),(9.5,0,21)],.05); tube(rg,[(19,0,6.1),(9.5,0,15)],.05)
    for k,(x,h) in enumerate(((9,20),(1,24),(-8,18))):
        rod(oak,(x,0,1),(x,0,h),.27); [tube(rg,[(x-.5+q,s*3.5,3.4),(x,0,h*.72)],.04) for s in(-1,1) for q in(-1.2,0,1.2)]
        for z0,z1,w0,w1 in((h*.27,h*.6,5.6,4.7),(h*.62,h*.9,4.5,3.3)):
            rod(oak,(x+.3,-w1-.4,z1),(x+.3,w1+.4,z1),.14); N=14; V=[]
            for j in range(N+1):
                for i in range(N+1): v=j/N; u=i/N*2-1; ww=w0+(w1-w0)*v; V.append((x+.35+1.7*(1-u*u)*sin(pi*(.12+.8*(1-v)))**.8,u*ww,z0+(z1-z0)*v+.35*(1-u*u)*(1-v)))
            o=obj('s',V,[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(N) for i in range(N)],sail,True)
            if k==1 and z0<h*.5: # 帆の渦巻き
                for t in range(3):
                    P=[]; a1=2*pi*t/3+pi/2
                    for i in range(60): a=a1+pi+i/59*4.2*pi; q=1.1*(1-i/59*.88); yy=1.15*cos(a1)+q*cos(a); zz=(z0+z1)/2+.2+1.15*sin(a1)+q*sin(a); v=(zz-z0)/(z1-z0); u=yy/5.2; P.append((x+.52+1.7*(1-u*u)*sin(pi*(.12+.8*(1-v)))**.8,yy,zz))
                    tube(hul2,P,.11)
    obj('j',[(10,0,15),(21.5,.2,7.4),(11,1.3,6)],[(0,1,2)],sail)
    for x,y,z in((15.4,0,6.4),(-13,2.4,6.3),(-13,-2.4,6.3),(1.5,0,5)): lath(lant,[(0,-.5),(.4,-.35),(.4,.35),(0,.5)],x,y,z,12); point((x+.6,y*1.2,z+.2),420,(1,.62,.28),.2)
    [box(winl,-13.12,-12.9,y-.35,y+.35,2.6,3.6,.03) for y in(-1.8,-.6,.6,1.8)]
    parent([o for o in sc.objects if o not in a0],(0,0,0),az)
bzl=mat('bzl','a87c3c',.4,1,bump=3)
if K_[:3]=='bgn': bg(0); frame(-90,90,-32,66,14,26,85)
if K_=='bgd': bg(1); frame(-90,90,-32,66,14,26,85)
if K_=='tow': tower(); frame(-15,15,-9,28,34,14,70)
if K_[:2]=='rk': rocks(int(K_[2])); obj('hd',[(-90,-60,0),(90,-60,0),(90,90,0),(-90,90,0)],[(0,1,2,3)],mat('hd','000000')).is_holdout=True; frame(-16,16,-2,15,26,14,90)
if K_[:2]=='sh': ship({'a':-pi/2+.55,'b':-pi/2+1.15}[K_[2]]); obj('hd',[(-90,-60,0),(90,-60,0),(90,90,0),(-90,90,0)],[(0,1,2,3)],mat('hd','000000')).is_holdout=True; frame(-20,20,-2,27,24,9,120)
if K_=='bgd':
    nt=w.node_tree; e=nt.nodes.new('ShaderNodeRGB'); amb((.95,.72,.62),.75); sun((.55,.8,.16),3.2,(1,.62,.36),.03); sc.view_settings.exposure=.1
else: night()
if K_ not in('bgn','bgd'): area((-26,-40,26),(0,0,8),20,14,9000,(.5,.72,1)); area((30,-20,10),(0,0,8),8,14,3500,(1,.62,.32))
if K_=='bgn': sun((.25,.9,.4),.6,(.6,.78,1),.02)
done()
