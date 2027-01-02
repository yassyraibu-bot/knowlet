"""遊んでいる最中の動く絵を、入口の箱庭（hd.py）と同じ作りで描き直す。
形と画角は前からある spots/・inner/・clock.py・library.py のまま使い、材質だけをドットの模様に替える。
だから絵の位置合わせは index.html の数字のままで合う。外の素材は使わない。bpy だけで動く。
python play.py 組 名前 [大きさ] [回数]   組: fo wh lt bs cs ck lb   出力: $PLAY_OUT（初めは ./play_out）/組_名前.png
仕上げは playpost.py"""
import sys,os,ast,builtins,re,math,random
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); B=os.path.dirname(H); G_,K_=sys.argv[1],sys.argv[2]; Q_=float(sys.argv[3]) if len(sys.argv)>3 else 1; N_=sys.argv[4] if len(sys.argv)>4 else '40'
os.environ['BUILD_DIR']=B; OUT_=os.path.abspath(os.environ.get('PLAY_OUT','play_out')); os.makedirs(OUT_,exist_ok=True)
import bpy; from mathutils import Vector
rng=np.random.default_rng(7)
# ---- ギルドの bg.py から、模様を作る関数だけを借りる
_t=ast.parse(open(B+'/guild/bg.py',encoding='utf8').read()); _w={'img','hx','noisy','bricks','planks','tuft','tree'}
exec(compile(ast.Module([n for n in _t.body if isinstance(n,ast.FunctionDef) and n.name in _w],[]),'bg','exec')); treeimg=tree
# 絵ごとの、1ドットが何画素か（仕上がりの画素）
DP=dict(fo=6,wh=6,lt=6,bs=5,cs=5,ck=5,lb=5).get(G_,6)*{('bs','bg'):1,('wh','wh'):1.2}.get((G_,K_),1)
VIVID=dict(fo=1.3,wh=1.3,lt=1.25,bs=1.25,cs=1.25,ck=1.25,lb=1.0)[G_]
def shades(h,k=(.74,.9,1.04,1.2),sat=None):
    c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]); g=c.mean(); c=(g+(c-g)*(sat or VIVID)); o=[]
    for j,q in enumerate(k): t=(j/(len(k)-1)-.5)*.10; o.append('%02x%02x%02x'%tuple(int(255*min(1,max(0,v*q+a))) for v,a in zip(c,(t*.5,0,-t*.5))))
    return o
def dots(kind,c):
    P=shades(c)
    if kind=='brick': D=shades(c,(.38,.42))[0]; return bricks(P,D,60,60,12,6,dict(ck=None,cs=5).get(G_,12))
    if kind=='slab': D=shades(c,(.5,.55))[0]; return bricks(P,D,60,60,20,10,8)
    if kind=='slate': return bricks(P,shades(c,(.4,.45))[0],60,60,6,5)
    if kind=='wood': return planks(shades(c,(.8,.95,1.1)),64,64,8)
    if kind=='floor':
        a=planks(shades(c,(.78,.92,1.06,1.18)),64,64,8); a[32:]=np.roll(a[32:],4,1)[::-1]; return a
    if kind=='grass': return noisy(shades(c,(.72,.9,1.08,1.28)),64,64,cl=3)
    if kind=='rock': return noisy(shades(c,(.62,.82,1,1.2)),64,64,cl=5)
    if kind=='metal': return noisy(shades(c,(.86,1,1.14)),64,64,cl=2)
    return noisy(shades(c,(.86,.96,1.04,1.14)),64,64,cl=2)
NOTE={}
# ---- 図書館。材質の名前 -> 模様と色
LIB=dict(wal=('wood','8a5430'),wald=('wood','5c3520'),floor=('floor','a87848'),cream=('plain','e6d4b0'),dome=('plain','4f8498'),marb=('plain','e8e0d0'),lth=('plain','3f6a4a'),brs=('metal','d9a650'),gilt=('metal','e6b85c'),goldd=('plain','4a2505'),page=('plain','efe3c6'),rug=('plain','7a1a22'),rugd=('plain','1f3260'),rgold=('plain','c8943f'),cloth0=('plain','2c4470'),cloth1=('plain','2a5a40'),cloth2=('plain','6a2a2c'),cloth3=('plain','523260'),ribb=('plain','b3202a'),
  b_navy=('plain','244f96'),b_teal=('plain','2a7480'),b_sky=('plain','5c8ab2'),b_green=('plain','1f7048'),b_olive=('plain','74803c'),b_wine=('plain','96202a'),b_red=('plain','b44830'),b_plum=('plain','6e3484'),b_lilac=('plain','9668a4'),b_cream=('plain','e0d0a8'),b_tan=('plain','bc8444'),b_brown=('plain','74482a'),b_black=('plain','2a2626'),goldc=('metal','f2b840'))
def ltex(m,t,size,tint='ffffff',val=1.,sat=1.,rough=None,ns=1.,coat=0,rot=0):
    m.use_nodes=True; i=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs; i['Roughness'].default_value=rough or .8; return i
def lmodel(n,loc,g,rz=0,h=1):
    """置物。3Dの素材の代わりに、箱と回転体と木の札で作る"""
    x,y,z=loc; box,lathe,tube=g['box'],g['lathe'],g['tube']; L=lambda m,pr,nn=20,dx=0,dy=0:lathe(m,x+dx,y+dy,[(a*h,z+b*h) for a,b in pr],nn); T=lambda m,P,t:tube(m,[(x+a*h,y+b*h,z+c*h) for a,b,c in P],t*h); C=lambda q,zz,nn=24:[(q*math.cos(2*math.pi*i/nn),q*math.sin(2*math.pi*i/nn),zz) for i in range(nn+1)]
    B_=lambda m,a,b,c,d,e,f:box(m,x+a*h,x+b*h,y+c*h,y+d*h,z+e*h,z+f*h)
    if 'clock' in n: B_('wal',-.42,.42,-.2,.2,0,.16); B_('wal',-.33,.33,-.16,.16,.16,.9); B_('brs',-.36,.36,-.18,.18,.9,.97); B_('page',-.24,.24,-.19,-.16,.4,.82); B_('ink' if 'ink' in g['G'] else 'wald',-.02,.02,-.2,-.19,.6,.78)
    elif 'Chand' in n:
        T('brs',C(.52,.28,32),.02); T('brs',C(.3,.55,24),.016); T('brs',[(0,0,.1),(0,0,1)],.022); L('brs',[(0,.05),(.07,.1),(.1,.2),(.05,.34),(0,.36)])
        for q,zz,k in((.52,.28,10),(.3,.55,6)):
            for i in range(k): a=2*math.pi*i/k; c,s=q*math.cos(a),q*math.sin(a); T('brs',[(0,0,zz-.08),(c*.5,s*.5,zz-.14),(c,s,zz)],.011); L('page',[(.022,zz),(.022,zz+.08),(0,zz+.08)],8,c*h,s*h); L('shd',[(0,zz+.08),(.026,zz+.11),(0,zz+.17)],8,c*h,s*h)
    elif 'pachira' in n or 'potted' in n:
        L('b_tan',[(0,0),(.13,0),(.17,.26),(.19,.27),(.19,.31),(.15,.31),(0,.29)]); m=cardmat(treeimg(['9ac060','6c9a48','4a7a3c','315a34','224428']),n); [card(m,(x,y+d,z+.1*h),h*.66,h*.92,a) for a,d in((0,0),(1.0,.02))]
    elif 'Arm' in n:
        m='b_wine' if x<0 else 'b_green'; B_(m,-.36,.36,-.34,.3,.2,.44); B_(m,-.36,.36,.2,.4,.3,1.0); [B_(m,min(s*.3,s*.44),max(s*.3,s*.44),-.36,.34,.2,.62) for s in(-1,1)]; [B_('wald',a-.04,a+.04,b-.04,b+.04,0,.2) for a in(-.34,.34) for b in(-.3,.3)]
    elif 'bust' in n: L('marb',[(0,0),(.17,0),(.15,.06),(.08,.1),(.08,.16),(.27,.26),(.29,.4),(.12,.5),(.09,.58),(.15,.68),(.17,.82),(.12,.95),(0,1)],24); B_('marb',-.03,.03,-.2,-.14,.7,.8)
    elif 'micro' in n: B_('wald',-.3,.3,-.25,.25,0,.07); T('brs',[(.14,0,.07),(.2,0,.3),(.16,0,.55),(.02,0,.66)],.045); T('brs',[(-.06,-.05,.3),(-.02,-.02,.6),(.04,.02,1)],.06); T('b_black',[(-.07,-.06,.24),(-.06,-.05,.32)],.035); B_('brs',-.2,.12,-.14,.14,.2,.23); L('brs',[(0,.1),(.07,.1),(.07,.13),(0,.13)])
    elif 'ship' in n:
        for k in range(9): a=-.5+k*.115; w=.13*math.sin(math.pi*min(1,(k+1.2)/10))**.6; B_('wald' if k%2 else 'wal',a,a+.116,-w,w,.1+.015*abs(k-4)**1.3/4,.3+.02*abs(k-4)**1.4/3)
        for a,t in((-.3,.8),(0,1),(.28,.85)):
            T('wald',[(a,0,.2),(a,0,t)],.012)
            for zz in(.36,.36+(t-.36)*.5): w=.13*(1.15-zz*.4); B_('page',a-w,a+w,-.05,-.03,zz+.02,zz+(t-.36)*.45)
        B_('wald',-.25,.25,-.06,.06,0,.1)
    else: L('marb',[(0,0),(.2,0),(.15,.5),(0,1)])
def kind(f,k):
    def g(n,c=None,*a,**d): m=f(n,c,*a,**d) if c else f(n,*a,**d); NOTE.setdefault(m.name,{})['k']=k; return m
    return g
def note(m,c): NOTE.setdefault(m.name,{})['c']=c or '8a8378'
def paint(m,dot):
    """材質の色をドットの模様に張り替える。光る物とガラスはそのまま"""
    if m.name not in NOTE or m.name.startswith(('glass','sea')): return
    nt=m.node_tree; b=next((x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'),None)
    if not b: return
    i=b.inputs; e=i['Emission Strength'].default_value
    if e>0 and max(i['Emission Color'].default_value[:3])>.05 and not i['Emission Strength'].is_linked and m.name[:2] not in('em','ga'): return
    q=NOTE[m.name]; k=q.get('k') or ('metal' if i['Metallic'].default_value>.5 else 'plain')
    if k=='slab' and q.get('big'): k='brick'
    [nt.links.remove(l) for s in('Base Color','Normal','Roughness') for l in list(i[s].links)]
    if not i['Roughness'].is_linked and k not in('metal','plain'): i['Roughness'].default_value=.92
    if k=='metal': i['Metallic'].default_value=min(.8,i['Metallic'].default_value); i['Roughness'].default_value=max(.34,i['Roughness'].default_value)
    a=dots(k,q.get('c','8a8378')); N,L=nt.nodes.new,nt.links.new; t=N('ShaderNodeTexImage'); t.image=img(a,m.name); t.interpolation='Closest'; t.projection='BOX'
    c=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/(a.shape[0]*dot),)*3; L(c.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],t.inputs[0]); L(t.outputs[0],i['Base Color'])
    if m.name=='cl': # 崖。上を向いた面だけ草にする
        g=N('ShaderNodeTexImage'); g.image=img(dots('grass','6b8040' if 'bg' in K_ else '5f7a3e'),'clg'); g.interpolation='Closest'; g.projection='BOX'; L(mp.outputs[0],g.inputs[0]); n=N('ShaderNodeNewGeometry'); z=N('ShaderNodeSeparateXYZ'); L(n.outputs['Normal'],z.inputs[0]); r=N('ShaderNodeMapRange'); r.inputs[1].default_value=.78; r.inputs[2].default_value=.84; L(z.outputs[2],r.inputs[0]); x=N('ShaderNodeMix'); x.data_type='RGBA'; L(r.outputs[0],x.inputs[0]); L(t.outputs[0],x.inputs[6]); L(g.outputs[0],x.inputs[7]); L(x.outputs[2],i['Base Color'])
def cardmat(a,name):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(a,name); t.interpolation='Closest'; t.extension='CLIP'; u=nt.nodes.new('ShaderNodeTexCoord'); L=nt.links.new; L(u.outputs['UV'],t.inputs[0]); L(t.outputs[0],b.inputs['Base Color']); L(t.outputs[1],b.inputs['Alpha']); b.inputs['Roughness'].default_value=.95; return m
def card(m,c,w,h,yaw=0):
    cs,sn=math.cos(yaw),math.sin(yaw); me=bpy.data.meshes.new('card'); me.from_pydata([(c[0]+x*cs,c[1]+x*sn,c[2]+z) for x,z in((-w/2,0),(w/2,0),(w/2,h),(-w/2,h))],[],[(0,1,2,3)]); u=me.uv_layers.new().data
    for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))): u[i].uv=q
    me.materials.append(m); o=bpy.data.objects.new('card',me); bpy.context.scene.collection.objects.link(o); return o
TREES=dict(fo=(['a8c85a','7fa848','5c8a3e','41693a','2f5034'],['8fc07a','649a5e','47784e','335a44','274438'],['c8d070','9aae50','6c8a3e','4a6a38','345234']),bs=(['d8b060','b8904a','8a7a3e','5f6a3a','3f5034'],['a8b05a','7f944a','5c783e','41603a','2f4834'],['e09a5a','b87848','8a5e3e','664a3a','4a3a34'])).get(G_,(['5f8a6a','436e5a','2f554c','224240','183034'],['6f9a5e','4c7850','345c48','25463e','1a3232'],['7a8a4a','566e44','3c563c','2a4036','1c2e2e']))
_tm={}
def cardtree(x,y,z,h,seed=0,cols=None,n=0):
    i=seed%6
    if i not in _tm: _tm[i]=cardmat(treeimg(TREES[i%3]),'tree%d'%i)
    yaw=-math.radians(24) if G_=='bs' else 0; card(_tm[i],(x,y-.02*seed,z-.6),h*.95,h*1.25,yaw)
def heather(V,F,m):
    """細かい葉の代わりに、ドットの草花の札を立てる"""
    c=NOTE[m.name]['c']; i='tuft'+c
    if i not in _tm: P=TREES[0]; fl=shades(c,(1.1,1.45),1.6); _tm[i]=[cardmat(tuft(P[:4],fl=q),i+str(j)) for j,q in enumerate((fl,fl,None))]
    A=np.array(V).reshape(-1,4,3).mean(1); s=.55*min(np.ptp(A[:,2])*1.3,2.2)
    yaw=-math.radians(24) if G_=='bs' else 0
    for j,p in enumerate(A[rng.choice(len(A),max(5,len(A)//22),replace=False)]): card(_tm[i][j%3],(p[0],p[1],min(A[:,2])-.05),s*1.3,s*1.15,yaw+rng.uniform(-.4,.4))
SCENE={}
def meadow(f):
    """噴水の庭の草花"""
    M=[cardmat(tuft(['6fa548','86bd55','548a3c','a0cc62'],fl=q),'md%d'%i) for i,q in enumerate((None,None,['f4f0e0','ffd86a'],['d878b0','f4b0d8'],['c090e0','f0d0f0']))]
    for k in range(1500):
        x,y=rng.uniform(-62,62),rng.uniform(-22,42)
        if math.hypot(x,y)<24.6 or abs(x)<3.8 and y<0: continue
        i=k%5; h=rng.uniform(.9,1.5) if i<2 else rng.uniform(1.2,1.8); card(M[i],(x,y,f(x,y)-.05),h*1.2,h,rng.uniform(-.4,.4))
EXPO=dict(wh_bg=1.0,wh_top=1.0,lt_bgn=.9,lt_bgd=.25,wh=.25,lt=.35,cs_k=.3,lb=-.55,lb_c=0)
def ready(ns):
    """描く直前に、全部の材質を張り替えて光を整える"""
    sc=bpy.context.scene; r=sc.render; c=sc.camera.data
    if G_!='lb':
        if c.type=='ORTHO': wd=c.ortho_scale*(r.resolution_x/max(r.resolution_x,r.resolution_y) if c.sensor_fit=='AUTO' else r.resolution_x/r.resolution_y if c.sensor_fit=='VERTICAL' else 1)
        else:
            d=SCENE.get('pld') or -sc.camera.location.y; wd=(d*c.sensor_width/c.lens) if c.sensor_fit!='VERTICAL' else d*c.sensor_height/c.lens*r.resolution_x/r.resolution_y
        dot=SCENE.get('dot') or wd/r.resolution_x*DP*Q_; print('1ドット',round(dot,4),'m',r.resolution_x,r.resolution_y)
        for o in sc.objects: # 石積みは、面の折れ目をはっきりさせる
            if o.type=='MESH' and o.data.materials and o.data.materials[0] and NOTE.get(o.data.materials[0].name,{}).get('k') in('brick','slate') and len(o.data.polygons)<40000: o.data.set_sharp_from_angle(angle=.5)
        if not SCENE.get('done'): [paint(m,dot) for m in list(bpy.data.materials)]; SCENE['done']=1
    else:
        dot={'h':.021,'s':.0105,'c':.0052}[K_[0] if K_[0] in 'sc' else 'h']
        for m in list(bpy.data.materials):
            if m.name in LIB: NOTE[m.name]=dict(k=LIB[m.name][0],c=LIB[m.name][1]); paint(m,dot)
        w=ns['w'].node_tree; next(n for n in w.nodes if n.type=='BACKGROUND').inputs[1].default_value=.2 if K_[0]!='c' else .12
    if not SCENE.get('lit'):
        SCENE['lit']=1; sc.view_settings.exposure+=EXPO.get(NM,EXPO.get(NM[:4],EXPO.get(G_,0)))
        if G_ in('wh','lt') and K_!='bgd': ns['amb']((.13,.30,.72),.62)
        for m in bpy.data.materials: # 窓と灯りは、こい橙色にする
            b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None) if m.node_tree else None
            if b and m.name=='glass': b.inputs['Emission Color'].default_value=(1,.66,.3,1); b.inputs['Base Color'].default_value=(.75,.5,.25,1); [setattr(x.inputs[q],'default_value',x.inputs[q].default_value*.5) for x in m.node_tree.nodes if x.type=='MAP_RANGE' for q in(3,4)]
            if b and m.name in('winl','gl','lan','lant','sfl') and b.inputs['Emission Strength'].default_value>0: i=b.inputs; i['Emission Color'].default_value=(1,.36,.07,1); [m.node_tree.links.remove(l) for l in list(i['Base Color'].links)]; i['Base Color'].default_value=(.25,.07,.01,1); i['Emission Strength'].default_value=(.8 if m.name=='gl' else 1.5 if m.name!='winl' else 1.1)/2**sc.view_settings.exposure
    sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.03
    bpy.ops.render.render(write_still=True)
def sky0(ns): ns['r'].film_transparent=True; ns['r'].image_settings.color_mode='RGBA'
builtins.PLAY=dict(meadow=meadow,ltex=ltex,lmodel=lmodel,isbrick=lambda m:NOTE.get(m.name,{}).get('k') in('brick','slate'),kind=kind,note=note,tree=cardtree,heather=heather,ready=ready,sky0=sky0)
SKYB=''
# 橋は夕焼け。低い橙色の日と、すみれ色の影
SUN=[("def light(e=3.3): amb((.72,.82,.86),.62); sun((-.62,-.55,.55),e,(1,.88,.7),.06); sc.view_settings.exposure=.1","def light(e=3.3): amb((.62,.5,.86),.72); sun((-.72,-.5,.36),e*1.35,(1,.62,.34),.03); sc.view_settings.exposure=.15"),
 ("lin('f3e7cf')","lin('ffb36a')"),("lin('5d86a0')","lin('4a5a9a')"),("(.1,'dfe0d6'),(.28,'a9c0c8')","(.1,'f08a72'),(.28,'a8689a')"),("sun((-.62,-.3,.42),2.8,(1,.86,.66),.05)","sun((-.3,.9,.2),.14,(1,.55,.3),.05); sun((-.62,-.5,.42),2.2,(1,.62,.5),.05)"),("'e3e7e0'","'f0a890'")]
_open=builtins.open
def popen(p,*a,**k):
    f=_open(p,*a,**k)
    if not str(p).endswith('.py') or 'building' not in os.path.abspath(str(p)): return f
    s=f.read(); f.close(); b=os.path.basename(str(p)); s=s.replace('bpy.ops.render.render(write_still=True)','PLAY["ready"](globals())')
    R=lambda a,b_,n=1: (_ for _ in ()).throw(AssertionError(a[:60])) if a not in s else s.replace(a,b_)
    if b=='clock.py' and 'def gear(' in s:
        s=R("    M[n]=t; return t","    M[n]=t; PLAY['note'](t,c); return t"); s=R("def obj(n,v,f,m,smooth=False,bev=0):","def obj(n,v,f,m,smooth=False,bev=0):\n    if n=='hb': return PLAY['heather'](v,f,m)")
        s=R("mat('oak',tex='weathered_brown_planks',sc_=.8,dark='8a5a38')","PLAY['kind'](mat,'wood')('oak','6b4a30')")
        s=R("if m.name not in('brick','stone'): return o","if m.name not in('brick','stone') and not PLAY['isbrick'](m): return o")
    if b=='lm.py': s=R("# ---- カメラと光","stone=PLAY['kind'](stone,'brick'); carved=PLAY['kind'](carved,'carve'); grassm=PLAY['kind'](grassm,'grass'); tree=PLAY['tree']\n# ---- カメラと光")
    if b=='base.py': s=R("_l=_l.replace(","wood=PLAY['kind'](wood,'wood'); slatem=PLAY['kind'](slatem,'slate')\n_l=_l.replace(")
    import io; return io.StringIO(s)
builtins.open=popen
def run(path,args,pre='',sub=()):
    sys.argv=[path,'--']+[str(a) for a in args]; s=builtins.open(path,encoding='utf8').read()
    for a,b in sub: assert a in s,a[:50]; s=s.replace(a,b)
    g={'__name__':'__main__','__file__':path}; exec(compile(pre+s,path,'exec'),g)
SP=B+'/spots/'; IN=B+'/inner/'; NM=f'{G_}_{K_}'
if __name__=='__main__':
    if G_ in('fo','wh','lt'):
        f={'fo':'f','wh':'w','lt':'l'}[G_]; s=open(SP+f+'.py',encoding='utf8').read()
        if G_=='fo': s=s[:s.index("nt=w.node_tree; e=nt.nodes.new('ShaderNodeTexEnvironment')")]+"PLAY['meadow'](f0) if K_!='fo' else None\namb((.55,.72,1),.75); sun((-.62,-.5,.5),5.2,(1,.82,.56),.02); sc.view_settings.exposure=-.1\nif K_!='fo': PLAY['sky0'](globals())\ndone()"
        if NM[:5]=='lt_bg': SCENE['pld']=480; s=s.replace('amb((.95,.72,.62),.75)','amb((.80,.52,.72),.8)'); s=s.replace('else: night()','else: night()\nPLAY["sky0"](globals())')
        if G_=='fo': s=s.replace('    ground(grassm(','    globals()["f0"]=f; ground(grassm(',1)
        sys.argv=[IN+'x.py','--','-',OUT_,NM,N_,str(Q_)]; g={'__name__':'__main__'}; exec(compile(open(IN+'base.py',encoding='utf8').read(),'base.py','exec'),g); exec(compile(s,f+'.py','exec'),g)
    if G_=='bs':
        k=26 if K_ not in('towB','towF','clfL','clfR') else 17
        if K_=='bg': SCENE['pld']=5000; run(IN+'bridge.py',['-',OUT_,'bg',N_,int(1800*Q_)],pre=SKYB,sub=SUN+[("r.film_transparent=False; r.image_settings.color_mode='RGB'","r.film_transparent=True; r.image_settings.color_mode='RGBA'")]); 
        else: run(IN+'bridge.py',['-',OUT_,K_,N_,k*Q_],sub=SUN)
    if G_=='cs':
        n={'k':('keep',1000),'p':('path',900),'l0':('lamp0',300),'l1':('lamp1',300)}.get(K_) or (('gate' if K_[0]=='g' else 'door')+K_[1:],900 if K_[0]=='g' else 640); run(IN+'castle.py',['-',OUT_,n[0],N_,int(n[1]*Q_)]); NAME=n[0]
    if G_=='ck':
        if K_=='r': run(IN+'clock.py',['-',OUT_,'room',N_,int(960*Q_),os.environ.get('PLAY_FONT','/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf')],sub=[('1150,(.42,.72,.78)','950,(1,.78,.5)'),('700,(.45,.7,.75)','620,(.8,.85,.8)')]); NAME='room'
        else: n={'1':('gear1',560),'2':('gear2',480),'3':('gear3',640),'b':('bell',760)}[K_]; builtins.print; run(B+'/clock.py',['-',OUT_,n[0],N_,int(n[1]*Q_)],); NAME=n[0]
    if G_=='bs': NAME=K_
    if G_ in('bs','cs','ck'): os.replace(f'{OUT_}/{NAME}.png',f'{OUT_}/{NM}.png')
    if G_=='lb':
        n,wd={'p':('hallp',1080),'w':('hallw',1800)}.get(K_) or (('shelf'+K_[1],1700) if K_[0]=='s' else ('cov'+K_[1],440)); t=builtins.open(B+'/library.py',encoding='utf8').read(); i=t.index('def model('); j=t.index('HOT={}')
        try: run(B+'/library.py',['-',OUT_+'/lb_tmp_'+K_,n,N_,int(wd*Q_)],sub=[(t[i:j],"def model(n,loc,rz=0,s=1.,h=None,rx=0): PLAY['lmodel'](n,loc,globals(),rz,h or .36)\n"),("\nBK={","\ntex=PLAY['ltex']\nBK={"),("s=r.image_settings; s.file_format='WEBP'","raise SystemExit; s=r.image_settings; s.file_format='WEBP'")])
        except SystemExit: pass
        os.replace(f'{OUT_}/lb_tmp_{K_}/{n}.png',f'{OUT_}/{NM}.png')
