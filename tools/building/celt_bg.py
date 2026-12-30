"""「霧の丘の石の町」の背景。空と遠くの山、まわりの地面を描く。celt.py の部品と光を使う。
使い方: blender --background --factory-startup --python celt_bg.py -- 素材の場所 出力先 day|light|both サンプル数 名前,名前...
名前は bg4 bg5 bg6（1か月の街。数字は週の数）、bgw（今週の街）、bg1（1棟の絵）、far（空と遠くの山）"""
import os,sys
CELT_LIB=True; _p=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(_p,'celt.py'); exec(compile(open(__file__,encoding='utf8').read(),'celt.py','exec'))
def extras(nm,wk,H,shore,flush,big,light,dist,L):
    """立石の輪、廃墟の塔、谷の霧"""
    sc=bpy.context.scene
    def at(q,k): return q*U,-k*U,max(0,H(q,k))-.2
    def clear(q,k,r):
        for o in list(sc.collection.objects):
            if o.name[0] in 'ih' and math.hypot(o.location.x/U-q,-o.location.y/U-k)<r: bpy.data.objects.remove(o)
    if big or nm=='bgw':
        q,k=(3.1,wk+2.6) if big else (3.1,-4.6); clear(q,k,.62); x,y,z=at(q,k)
        for i in range(11): a=2*pi*i/11; X,Y=x+9.5*cos(a),y+9.5*sin(a); slab_(X,Y,R.uniform(4,5.6),2,a if sin(a)-cos(a)<0 else CAM,True,max(0,H(X/U,-Y/U)))
        slab_(x,y,7.4,2.6,CAM,True,z)
        q,k=(1.3,-4.4) if big else (4.7,-6.2); clear(q,k,.75); x,y,z=at(q,k); tower(x,y,4.6,z,z+17,0,wins=((CAM,z+5,1,2.4),(-pi/2,z+11,1,2.4),(CAM+.3,z+12,1,2.4)),cren=True); tower(x+9,y+3,3,z,z+10,6,wins=((CAM,z+6,.9,2),)); hexa('rub',PL(x+3,y-1,-pi/2+.3),-9,9,z-1,z+4.6,-.8,.8); hexa('rub',PL(x-9,y-3,-pi/2),-5,3,z-1,z+3,-.7,.7)
        flush('ruin')
    if light: return
    V=[];C=[];st=.2; q0,q1,k0,k1=(-13,18,-13,wk+13) if big else ((-7,16,-15,9) if nm=='bgw' else (-5,6,-5,6)); nq,nk=int((q1-q0)/st),int((k1-k0)/st)
    for lay in range(4):
        for j in range(nk+1):
            for i in range(nq+1):
                q,k=q0+i*st,k0+j*st; d=dist(q,k); h=max(0,H(q,k)); m=sm(-.12,.42,fb(q*U,k*U,95,4,50+lay)); lo=sm(13,3,h); near=sm(.35,2.2,d); up=sm(1,-5,q+k)
                a=m*lo*near*(.13+.17*up)*(1.25 if shore(q,k)>-.5 else 1); 
                if nm=='bg1': a=.5*m*sm(.2,-2.5,q+k)
                V.append((q*U,-k*U,h+3+lay*2.6)); C.append((min(1,a),0,0,1))
    w=nq+1; n0=w*(nk+1); me=bpy.data.meshes.new('mist'); me.from_pydata(V,[],[(l*n0+j*w+i,l*n0+(j+1)*w+i,l*n0+(j+1)*w+i+1,l*n0+j*w+i+1) for l in range(4) for j in range(nk) for i in range(nq)]); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.color_attributes.new('c','FLOAT_COLOR','POINT').data.foreach_set('color',np.array(C,np.float32).ravel())
    m=bpy.data.materials.new('mist'); m.use_nodes=True; nt=m.node_tree; out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='c'; sp=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(vc.outputs[0],sp.inputs[0]); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); em=nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=lin('dbe6e8'); em.inputs[1].default_value=.8; mx=nt.nodes.new('ShaderNodeMixShader'); lp=nt.nodes.new('ShaderNodeLightPath'); mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; nt.links.new(sp.outputs[0],mu.inputs[0]); nt.links.new(lp.outputs['Is Camera Ray'],mu.inputs[1]); nt.links.new(mu.outputs[0],mx.inputs[0]); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(em.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],out.inputs[0]); me.materials.append(m); sc.collection.objects.link(bpy.data.objects.new('mist',me))
import numpy as np
from mathutils import noise as N
U=24.; HV=.643
def fb(x,y,s,o=4,sd=0): return N.fractal(Vector((x/s+sd,y/s-sd,sd*1.7)),1,2,o)
def sm(a,b,v): v=min(1,max(0,(v-a)/(b-a))); return v*v*(3-2*v)

# 町の形。q=列(右下へ) k=週(左下へ)。(q0,q1,k0,k1)。keep=前に高い物を置かない所
def layout(nm):
    if nm=='bg1': return dict(wk=1,grid=[(0,1,0,1)],keep=[],x0=-2.2,x1=2.2,y0=-2.6,y1=3.4,px=1100)
    if nm=='bgw': return dict(wk=0,grid=[(i,i+1,-i,-i+1) for i in range(7)],keep=[],x0=-1.143,x1=13.143,y0=-6.5,y1=3.6,px=1200)
    w=int(nm[2]); return dict(wk=w,grid=[(0,7,0,w)],keep=[(-3,0,-2,1),(0,2,-2,0),(2,4,-2,0),(-2,0,1,3),(2,4,w,w+2),(4,6,w,w+2),(6,8,w,w+2),(8,10,w,w+2),(7,9,w-2,w)],x0=-w-4/(392/(7+w)),x1=7+4/(392/(7+w)),y0=-12.5,y1=w+12.6,px=1200)
def build_bg(nm,light):
    UVC.clear()
    global R,LV,PH,TILE
    PH=None; LV=0; R=random.Random(7); L=layout(nm); wk=L['wk']; TEXTS.clear(); LAMPS.clear()
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; MAT={}
    cells=L['grid']+L['keep']; sea=nm!='bg1'
    big=nm in('bg4','bg5','bg6')
    # 海岸線。右手前に海を置き、橋と灯台の水につなげる
    def shore(q,k):
        w=fb(q*U,k*U,60,4,3)*.55
        if big: return max(min(q-7.05,k-(wk-2.05)),min(q-8.05,k-wk+1),(q-8.2)*.75+(k-wk-1.6)*.9)+w*(0 if 6.9<q<10.2 and wk-2.1<k<wk+2.1 else 1)
        if nm=='bgw': return min((q-k-5.5)*.35,-(q+k+2.2)*.8)+w*1.3 # 奥の入り江
        return -9
    def inside(q,k,m=0): return any(a-m<q<b+m and c-m<k<d+m for a,b,c,d in cells)
    def dist(q,k): return min(math.hypot(max(a-q,0,q-b),max(c-k,0,k-d)) for a,b,c,d in cells)
    def H(q,k):
        if nm=='bg1': return 0
        d=dist(q,k); s=shore(q,k)
        h=sm(1.2,7,d)*(3+13*max(0,fb(q*U,k*U,150,4,11)+.25))*sm(.5,-4,s)*(1.6 if q+k<0 else .55)
        return h*(1-sm(-.25,.0,s))-2.2*sm(-.12,.25,s)
    def river(q,k): return abs((q+3.4+1.1*math.sin(k*.55+.6)+.5*math.sin(k*1.3))) if big else 9
    def road(q,k): # 町から外へ伸びる道
        if big: return min(abs(k-(wk*.5+.9*math.sin(q*.5+.5)*sm(-1,-5,q))) if q<0 else 9, abs(q-(5.5+.9*math.sin(k*.6)*sm(-1,-5,k))) if k<0 else 9, abs(q-(1+.7*math.sin((k-wk)*.7)*sm(wk,wk+4,k))) if k>wk else 9)
        return abs(q+k-2.42)*.7 if nm=='bgw' else 9
    # 地面
    ex=9.; q0,q1,k0,k1=(-ex-4,18,-13,wk+13) if big else ((-7,16,-15,9) if nm=='bgw' else (-5,6,-5,6))
    st=.085 if big or nm=='bgw' else .05; nq,nk=int((q1-q0)/st),int((k1-k0)/st); V=[];C=[]
    g=[lin(c)[:3] for c in('56663c','3b4d2b','70774c','8a8674','2f3f22','7b8450','4a6236','6d5a68')]
    mixc=lambda a,b,t:tuple(p+(q-p)*t for p,q in zip(a,b))
    for j in range(nk+1):
        for i in range(nq+1):
            q,k=q0+i*st,k0+j*st; h=H(q,k); s=shore(q,k); d=dist(q,k); n=fb(q*U,k*U,38,4,5); c=mixc(g[0],g[1],sm(-.35,.35,n)); c=mixc(c,g[2],.55*sm(.15,.5,fb(q*U,k*U,16,3,9)))
            hz=sm(.12,.4,fb(q*U,k*U,48,4,77))*sm(1.5,3.2,d); c=mixc(c,g[7],.75*hz)
            fq,fk=math.floor(q/1.5),math.floor(k/1.1); f=N.cell(Vector((fq*3.1,fk*1.7,.5)))
            if big and d>1.3 and s<-1.2 and fb(q*U,k*U,190,2,21)>.02 and river(q,k)>.5: # 畑
                e=min((q/1.5)%1,1-(q/1.5)%1,(k/1.1)%1,1-(k/1.1)%1); u=.5+.5*math.sin((q if f>.0 else k)*U*1.25)
                c=mixc(g[(5,6,2,6,0)[int(abs(f)*977)%5]],g[1],.12*u)
                if e<.03: c=lin('8d8a7c')[:3]; h+=1.1
            rv=river(q,k)
            if rv<.8 and d>.15: u=sm(.8,.22,rv); h=h*(1-u)-1.9*u; c=mixc(c,g[3],sm(.36,.28,rv)*(1-sm(.2,.12,rv)))
            if s>-.42: c=mixc(c,g[3],sm(-.42,-.18,s))
            if s>.1: c=mixc(c,lin('2c6a78')[:3],sm(.1,.5,s))
            if inside(q,k,.02) or nm=='bgw' and q+k>-.3: h=min(h,0) if s<0 else h
            V.append((q*U,-k*U,h-.02)); C.append((*c,1))
    w=nq+1; me=bpy.data.meshes.new('land'); me.from_pydata(V,[],[(j*w+i,(j+1)*w+i,(j+1)*w+i+1,j*w+i+1) for j in range(nk) for i in range(nq)]); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    ca=me.color_attributes.new('c','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.array(C,np.float32).ravel()); uv=me.uv_layers.new(name='UVMap').data; P=np.array(V,np.float32); li=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',li); uv.foreach_set('uv',P[li,:2].ravel())
    m=mk('grass',False); m.name='land'; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); im=next(n for n in nt.nodes if n.type=='TEX_IMAGE' and 'diff' in n.image.name); at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='c'; bw=nt.nodes.new('ShaderNodeRGBToBW'); nt.links.new(im.outputs[0],bw.inputs[0]); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.02; mr.inputs[2].default_value=.28; mr.inputs[3].default_value=.62; mr.inputs[4].default_value=1.4; nt.links.new(bw.outputs[0],mr.inputs[0]); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; nt.links.new(at.outputs[0],mx.inputs[6]); nt.links.new(mr.outputs[0],mx.inputs[7]); nt.links.new(mx.outputs[2],b.inputs['Base Color']); b.inputs['Specular IOR Level'].default_value=.15
    me.materials.append(m); sc.collection.objects.link(bpy.data.objects.new('land',me))
    def flush(name,link=True,keepG=False):
        """ためた面を1つの物にする"""
        vs=[];fs=[];mi=[];sl=[];ms=[]
        for mn,(v,f) in G.items():
            o=len(vs); vs+=v; ms.append(mn)
            for t,s_ in f: fs.append(tuple(o+i for i in t)); mi.append(len(ms)-1); sl.append(s_)
        G.clear(); UV_=dict(UVC); UVC.clear(); me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); me.polygons.foreach_set('use_smooth',sl); me.polygons.foreach_set('material_index',mi); u=me.uv_layers.new(name='UVMap').data
        for p in me.polygons:
            n=p.normal; t=Vector((1,0,0)) if abs(n.z)>.97 else Vector((0,0,1)).cross(n).normalized(); bb=Vector((0,1,0)) if abs(n.z)>.97 else n.cross(t)
            for l in p.loop_indices: co=me.vertices[me.loops[l].vertex_index].co; u[l].uv=(co.dot(t),co.dot(bb))
        for mn in ms:
            if mn not in MAT: MAT[mn]=mk(mn,light)
            me.materials.append(MAT[mn])
        if link: sc.collection.objects.link(bpy.data.objects.new(name,me))
        return me
    G.clear()
    # 水面。小さな波をつける
    face('sea',[(-900,-900,-.55),(900,-900,-.55),(900,900,-.55),(-900,900,-.55)]); flush('water'); wm=MAT['sea']; nt=wm.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.22; no.inputs['Detail'].default_value=5; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],no.inputs[0]); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=1.2; nt.links.new(no.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    # 道。町の中は区画の境、外はくねる田舎道
    def strip(m,pts,w,z=.05):
        for (a,b),(c,d) in zip(pts,pts[1:]):
            dx,dy=c-a,d-b; l=math.hypot(dx,dy) or 1; nx,ny=-dy/l*w/2/U,dx/l*w/2/U
            face(m,[((p+s*nx)*U,-(q+s*ny)*U,max(0,H(p,q))+z) for p,q,s in((a,b,-1),(a,b,1),(c,d,1),(c,d,-1))][::-1])
    lamps=[]
    if big:
        for i in range(8): strip('cob',[(i,-.1),(i,wk+.1)],6.4,.03)
        for j in range(wk+1): strip('cob',[(-.1,j),(7.1,j)],6.4,.035)
        A=[[(-i*.1,wk*.5+.9*math.sin(-i*.05+.5)*sm(-1,-5,-i*.1)) for i in range(120)],[(5.5+.9*math.sin(-i*.06)*sm(-1,-5,-i*.1),-i*.1) for i in range(120)],[(1+.7*math.sin(i*.07)*sm(wk,wk+4,wk+i*.1),wk+i*.1) for i in range(120)]]
        for a in A: a=[p for p in a if not any(x<p[0]<y and c<p[1]<d for x,y,c,d in L['keep'])]; strip('turf',a,8,.05); strip('cob',a,6,.08); lamps+=a[6::9]
    elif nm=='bg1':
        for j in range(-4,6): strip('cob',[(-5,j),(6,j)],6.4,.035); strip('cob',[(j,-5),(j,6)],6.4,.03)
    else:
        a=[(-7+i*.2,(7-i*.2)+2.42+.05*math.sin(i*.25)) for i in range(100)]; strip('turf',a,8,.05); strip('cob',a,6,.08); lamps+=a[::5]
    # 街灯
    for q,k in lamps:
        x,y,z=(q+.17)*U,-(k+.17)*U,max(0,H(q,k)); lathe('dark',x,y,[(.1,z),(.07,z+4.6)],5); lathe('bulb',x,y,[(0,z+4.6),(.3,z+4.8),(0,z+5.05)],8); LAMPS.append((x,y,z+4.3,260,(1,.72,.4)))
    flush('roads') if G else None
    # 木の型。同じ形を並べて使う
    T=[]
    for i,(h,r) in enumerate(((8,2.7),(10,3.2),(7,2.5),(9,2.9))): tree(0,0,h,r,0,1500); T.append((flush(f't{i}',False),h,r))
    for i,(h,r) in enumerate(((10,1.9),(12,2.3))):
        def f(): t=R.random()**1.4; a=R.uniform(0,2*pi); q=r*(1-t)*R.uniform(.75,1.05)+.05; return q*cos(a),q*sin(a),.8+t*h,.15+t*.35
        leaves(620,f,.3); lathe('bark',0,0,[(.2,0),(.1,h*.5)],6); T.append((flush(f'c{i}',False),h,r))
    def bush(): 
        def f(): a,b=R.uniform(0,2*pi),R.random(); q=1.1*R.uniform(.7,1); return q*cos(a)*math.sqrt(1-b*b),q*sin(a)*math.sqrt(1-b*b),q*b*.9,.2+b*.5
        leaves(170,f,.2); return (flush('bush',False),1,1.1)
    B=bush()
    def hbush():
        def f(): a,b=R.uniform(0,2*pi),R.random(); q=1.2*R.uniform(.7,1); return q*cos(a)*math.sqrt(1-b*b),q*sin(a)*math.sqrt(1-b*b),q*b*.6,b
        leaves(230,f,.17,('he0','he1','he2')); return (flush('hb',False),1,1.1)
    HB=hbush()
    def ok(q,k,h,r):
        """町の手前では、建物の絵に切られない高さの物だけを置く"""
        if inside(q,k,r/U+.05): return False
        t=0
        while t<1.25*h/U:
            if inside(q-t*.7071,k-t*.7071,r/U*.8): return False
            t+=.12
        return True
    def put(me,q,k,s,z=None):
        o=bpy.data.objects.new('i',me); o.location=(q*U,-k*U,H(q,k)-.1 if z is None else z); o.scale=(s,s,s*R.uniform(.9,1.15)); o.rotation_euler=(0,0,R.uniform(0,6.28)); sc.collection.objects.link(o)
    cnt=0; tries={'bg1':0,'bgw':16000}.get(nm,52000)
    for _ in range(tries):
        q,k=R.uniform(q0,q1),R.uniform(k0,k1); s=shore(q,k)
        vx,vy=q-k,q+k
        if vx<L['x0']-1 or vx>L['x1']+1 or vy<L['y0']-1.5 or vy>L['y1']+3: continue
        if s>-.45 or river(q,k)<.5 or road(q,k)<.32: continue
        dn=fb(q*U,k*U,60,3,31)+.2+(.35 if vy<-4 else 0); 
        if nm=='bg1':
            if min(abs(q-round(q)),abs(k-round(k)))<.2: continue
            dn=.5
        if R.random()>sm(-.05,.35,dn)*.95+.05: continue
        me,h,r=T[R.choices(range(6),(4,3,4,4,3,3) if fb(q*U,k*U,120,2,41)>-.05 else (2,1,2,1,6,6))[0]]; sc_=R.uniform(.7,1.15)*(1 if nm!='bg1' else .8)
        if not ok(q,k,h*sc_,r*sc_):
            if R.random()<.45 and ok(q,k,1.2,1.1): put(R.choice((B,HB))[0],q,k,R.uniform(.7,1.2))
            continue
        put(me,q,k,sc_); cnt+=1
    # 空いた区画と名所の予定地には、低い草むらだけを置く
    for a,b_,c,d in (L['keep'] if big else [])+(L['grid'] if big else []):
        for _ in range(int((b_-a)*(d-c)*7)):
            q,k=R.uniform(a,b_),R.uniform(c,d)
            if min(abs(q-round(q)),abs(k-round(k)))>.24 and shore(q,k)<-.3: put(R.choice((B,HB,HB))[0],q,k,R.uniform(.45,.9))
    # 農家と小屋。日ごとの建物と見まちがえないように、町から離して小さく置く
    def house(w,d,h,wall,roof): box(wall,-w/2,w/2,-d/2,d/2,0,h); groof(roof,wall,-w/2,w/2,-d/2,d/2,h,d*.62,.6,th=.5 if roof=='thatch' else .2,sag=.35 if roof=='thatch' else 0); chim(-w/2+1,0,h+d*.3,h+d*.62+1.4); [face('g1',[(u-.5,-d/2-.02,1),(u+.5,-d/2-.02,1),(u+.5,-d/2-.02,2.1),(u-.5,-d/2-.02,2.1)]) for u in(-w/4,w/4)]; [face('g1',[(w/2+.02,u-.5,1),(w/2+.02,u+.5,1),(w/2+.02,u+.5,2.1),(w/2+.02,u-.5,2.1)]) for u in(-d/5,d/5)]
    HS=[]
    for w_,d_,h_,wa,ro in((9,7,3.2,'lime','thatch'),(11,7.5,3.4,'rub','thatch'),(13,8,4.6,'rub','slate')): house(w_,d_,h_,wa,ro); HS.append(flush('h',False))
    done=[]
    if nm=='bg1': # となりの区画。歩道、芝生、木、低い家
        for i in range(-4,5):
            for j in range(-4,5):
                if (i,j)==(0,0): continue
                x,y=(i+.5)*U,-(j+.5)*U; cbox('dry',x,y,19.8,19.8,0,.13); cbox('turf',x,y,19.4,19.4,.1,.16)
                if i+j<0 and R.random()<.75: o=bpy.data.objects.new('h',R.choice(HS)); o.location=(x,y,.2); o.scale=(.9,.9,.95); sc.collection.objects.link(o); C4=((-7,-7),(7,-7),(7,7),(-7,7))
                else: C4=((-5,-5),(5,-4),(4,5),(-4,4),(0,0))
                for a,b_ in C4:
                    if R.random()<.85: put(T[R.choice((0,2,3,0,2,4))][0],(x+a)/U,-(y+b_)/U,R.uniform(.5,.7),.15)
                for a in(-7.9,7.9): put(B[0],(x+a)/U,-(y+R.uniform(-6,6))/U,.7,.1)
        flush('blocks')
    for _ in range(30000 if big else 4000 if nm!='bg1' else 0):
        if len(done)>=(26 if big else 14): break
        q,k=R.uniform(q0,q1),R.uniform(k0,k1); vx,vy=q-k,q+k
        if not(L['x0']<vx<L['x1'] and L['y0']-1<vy<L['y1']) or shore(q,k)>-.9 or river(q,k)<.8 or not .3<road(q,k)<1.3 and big or dist(q,k)<1.1 or not ok(q,k,8,7) or any(math.hypot(q-a,k-b)<.55 for a,b in done): continue
        done.append((q,k)); o=bpy.data.objects.new('h',R.choice(HS)); o.location=(q*U,-k*U,H(q,k)); o.rotation_euler=(0,0,R.choice((0,0,pi/2))); sc.collection.objects.link(o)
    for o in list(sc.collection.objects):
        if o.name.startswith('i') and any(math.hypot(o.location.x/U-a,-o.location.y/U-b)<.36 for a,b in done): bpy.data.objects.remove(o)
    extras(nm,wk,H,shore,flush,big,light,dist,L)
    # 沖の船
    if sea:
        for q,k,s in ((11.6,wk+.4,1),(9.4,wk+4.4,.8)) if big else ((3.4,-7.6,.9),):
            x,y=q*U,-k*U; hexa('oakd',XYZ,x-4*s,x+4*s,y-1.2*s,y+1.2*s,-.6,.7); face('wine',[(x-.2,y,1.2),(x+3.6*s,y,1.2),(x-.2,y,9*s)]); face('wine',[(x-.5,y,1.4),(x-2.8*s,y,1.4),(x-.5,y,7*s)]); lathe('wood',x-.35,y,[(.09,.7),(.05,9.4*s)],6)
        flush('ships')
    print('trees',cnt,'houses',len(done),flush=True)
    # カメラ。アプリの x=(q-k)、y=(q+k)*HV にそろえる(1=区画の幅の半分)
    a=U/math.sqrt(2); WX=(L['x1']-L['x0'])*a; WY=(L['y1']-L['y0'])*a*math.sin(ELEV); r=sc.render; r.resolution_x=L['px']; r.resolution_y=2*round(L['px']*WY/WX/2)
    d=Vector((cos(ELEV)/math.sqrt(2),-cos(ELEV)/math.sqrt(2),sin(ELEV))); up=Vector((-sin(ELEV)/math.sqrt(2),sin(ELEV)/math.sqrt(2),cos(ELEV))); right=Vector((1,1,0))/math.sqrt(2)
    cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.sensor_fit='HORIZONTAL'; cam.ortho_scale=WX; cam.clip_end=3000; o=bpy.data.objects.new('c',cam); sc.collection.objects.link(o); sc.camera=o; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.location=d*900+right*((L['x0']+L['x1'])/2*a)-up*((L['y0']+L['y1'])/2*a*math.sin(ELEV))
    json.dump({'x0':L['x0'],'x1':L['x1'],'y0':L['y0'],'y1':L['y1']},open(f'{OUT}/{nm}.json','w'))
    lightup(sc,light); shoot(sc,nm,light)
def lightup(sc,light,rot=120):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=next(n for n in nt.nodes if n.type=='BACKGROUND')
    if light:
        bg.inputs[1].default_value=0
        for x,y,z,p,c in LAMPS: l=bpy.data.lights.new('l','POINT'); l.energy=p; l.color=c; l.shadow_soft_size=.15; q=bpy.data.objects.new('l',l); q.location=(x,y,z); sc.collection.objects.link(q)
        return
    e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(f'{TEX}/kloofendal_48d_partly_cloudy_puresky_2k.hdr'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.radians(rot)); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1.05
    l=bpy.data.lights.new('s','SUN'); l.energy=4.8; l.color=(1,.9,.76); l.angle=math.radians(2.5); q=bpy.data.objects.new('s',l); q.rotation_euler=Vector((-.45,-.85,.95)).to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(q)
def shoot(sc,nm,light,film=True):
    r=sc.render; r.engine='CYCLES'; r.film_transparent=film and not light; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGB' if light or not film else 'RGBA'
    c=sc.cycles; c.samples=SPP; c.use_denoising=True; c.device='GPU'; c.max_bounces=5; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices()
    for v in p.devices: v.use=v.type=='OPTIX'
    sc.view_settings.view_transform='Standard' if light else 'AgX'
    if not light: sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.45
    r.filepath=f"{OUT}/{nm}{'L' if light else ''}.png"; bpy.ops.render.render(write_still=True)
def far():
    """遠くの山なみと空。奥ほど空の色に溶ける"""
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; G.clear(); LAMPS.clear()
    def ridge(x,y): return N.ridged_multi_fractal(Vector((x/3400+3,y/3400+1,.4)),1,2.1,7,1,2)*.55
    nx,ny=520,300; V=[]
    for j in range(ny+1):
        y=900+j/ny*(j/ny)*11000+j*6
        for i in range(nx+1):
            x=(i/nx-.5)*2.6*(y+600); e=sm(1200,5200,y); V.append((x,y,(ridge(x,y)-.42)*(190+1080*e)*sm(700,2600,y)*(1 if y<11000 else 1)-20))
    me=bpy.data.meshes.new('m'); w=nx+1; me.from_pydata(V,[],[(j*w+i,j*w+i+1,(j+1)*w+i+1,(j+1)*w+i) for j in range(ny) for i in range(nx)]); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    m=bpy.data.materials.new('mt'); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); b.inputs['Roughness'].default_value=.95; b.inputs['Specular IOR Level'].default_value=.1
    no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.0035; no.inputs['Detail'].default_value=9; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],no.inputs[0]); cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.35; cr.color_ramp.elements[0].color=lin('22351a'); cr.color_ramp.elements[1].position=.68; cr.color_ramp.elements[1].color=lin('5a6238'); nt.links.new(no.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],b.inputs['Base Color'])
    cd=nt.nodes.new('ShaderNodeCameraData'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=300; mr.inputs[2].default_value=11500; mr.inputs[3].default_value=.08; mr.inputs[4].default_value=.74; nt.links.new(cd.outputs['View Distance'],mr.inputs[0]); em=nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=lin('bccbd4'); em.inputs[1].default_value=.8; ms=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(mr.outputs[0],ms.inputs[0]); nt.links.new(b.outputs[0],ms.inputs[1]); nt.links.new(em.outputs[0],ms.inputs[2]); nt.links.new(ms.outputs[0],out.inputs[0])
    me.materials.append(m); sc.collection.objects.link(bpy.data.objects.new('m',me)); lightup(sc,False,120)
    cam=bpy.data.cameras.new('c'); cam.angle=math.radians(62); cam.clip_end=60000; o=bpy.data.objects.new('c',cam); sc.collection.objects.link(o); sc.camera=o; o.location=(0,0,620); o.rotation_euler=(math.radians(90+3),0,0)
    sc.render.resolution_x=1200; sc.render.resolution_y=840; shoot(sc,'far',False,False)
for nm in NAMES:
    if nm=='far': far()
    else:
        for li in((False,) if MODE=='day' else (True,) if MODE=='light' else (False,True)): build_bg(nm,li)
    print('OK',nm,flush=True)
