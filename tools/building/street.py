"""街を近くで歩くとき（v164 から）の絵。正面の低い所（見下ろす角度28度）から見た建物と名所、真上から見た区画の地面。
形は celt.py と celt_d.py、celt_m.py をそのまま使い、向きと表面の模様（street_tex.py）だけを替える。写真の素材は使わない。
python street.py -- 模様の場所 出力先 day|light|both|top|topL 回数 名前,名前...
出力: 名前.png（地面を抜いた絵。影だけ落とす）、名前L.png（明かりだけ）、top の 名前.png（区画の地面を真上から）、名前.json（高さ、中心の位置）"""
import sys,os
_h=os.path.dirname(os.path.abspath(__file__)); _A=sys.argv[sys.argv.index('--')+1:]; TOP=_A[2].startswith('top'); ANG=28; ISO=bool(os.environ.get('ISO')) # ISO=1 は、飾り（yd1〜yd9）を全体の街の向き（斜め40度）で描くとき
if TOP: sys.argv[sys.argv.index('--')+3]='light' if _A[2]=='topL' else 'day'
def PATCH(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
    if not ISO:
        r('ELEV=math.radians(40)','ELEV=math.radians(%s)'%('89.99' if TOP else ANG)); r('DW=TILE*math.sqrt(2)','DW=TILE',2)
        r('up=Vector((-sin(ELEV)/math.sqrt(2),sin(ELEV)/math.sqrt(2),cos(ELEV)))','up=Vector((0,sin(ELEV),cos(ELEV)))',2)
        r('d=Vector((cos(ELEV)/math.sqrt(2),-cos(ELEV)/math.sqrt(2),sin(ELEV)))','d=Vector((0,-cos(ELEV),sin(ELEV)))'); r('right=Vector((1,1,0))/math.sqrt(2)','right=Vector((1,0,0))')
        r('o.rotation_euler=d.to_track_quat(\'Z\',\'Y\').to_euler()','o.rotation_euler=(pi/2-ELEV,0,0)')
        r('e=Vector((1,1,0))/math.sqrt(2); n=Vector((1,-1,.9)).normalized()','e=Vector((1,0,0)); n=Vector((0,-1,.55)).normalized()')
        r('PXW={24.:960,48.:1280,72.:1920,12.:480}[TILE]','PXW={24.:720,48.:1100,72.:1400,12.:560}[TILE]')
    a=s.index("e=nt.nodes.new('ShaderNodeTexEnvironment')"); b=s.index("bg.inputs[1].default_value=1.05",a); s=s[:a]+"bg.inputs[0].default_value=(.66,.79,1,1); "+s[b:]
    r("c.device='GPU'","c.device='CPU'"); a=s.index("p=bpy.context.preferences.addons['cycles']"); b=s.index("sc.view_settings.view_transform",a); s=s[:a].rstrip()+"\n    ENV(sc,light)\n    "+s[b:]
    if TOP: r('full=dh/2+max(dh/2,top+.3)','full=dh')
    return s
def ENV(sc,light):
    """影を受ける地面。明かりの絵では、灯りに照らされる地面"""
    sc.render.threads_mode='FIXED'; sc.render.threads=int(os.environ.get('TH','4')); sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.03
    if TOP or not light and NAMES[0] in('m3','m7'): return # 水の上は、影を落とさない
    h=TILE/2; me=bpy.data.meshes.new('sh'); me.from_pydata([(-h,-h,.15),(h,-h,.15),(h,h,.15),(-h,h,.15)],[],[(0,1,2,3)]); o=bpy.data.objects.new('sh',me); sc.collection.objects.link(o)
    if light: m=bpy.data.materials.new('sh'); m.use_nodes=True; b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(.16,.17,.09,1); b.inputs['Roughness'].default_value=1; me.materials.append(m)
    else: o.is_shadow_catcher=True
_s0=open(os.path.join(_h,'celt.py'),encoding='utf8').read(); _q="exec(compile(_s,'city.py','exec'))"; assert _s0.count(_q)==1
_s0=_s0.replace(_q,'_s=PATCH(_s); '+_q).replace('CAM=-pi/4','CAM=-pi/4' if ISO else 'CAM=-pi/2'); CELT_LIB=1; __file__=os.path.join(_h,'celt.py'); exec(compile(_s0,'celt.py','exec'))
_g0,_z0=grnd,zone
if TOP:
    def _only(l):
        def f(F): globals()['LV']=l; _g0(); _z0()
        return f
    # 名前 tg0〜tg5。0は空き地
    def g0(F): _g0()
    DEF['tg0']=g0
    def _mk(l):
        def f(F):
            global LV
            k=LV; LV=l; _g0()
            if l==4: [box('pool',*a,0,.14) for a in((-12,12,-12,-9.9),(-12,12,9.9,12),(-12,-9.9,-9.9,9.9),(9.9,12,-9.9,9.9))]
            if l==5: [box('oldg',*a,.1,.22) for a in((-9.9,9.9,-9.9,-9.6),(-9.9,9.9,9.6,9.9),(-9.9,-9.6,-9.6,9.6),(9.6,9.9,-9.6,9.6))]
            if l==3: leaves(1500,lambda:(lambda u,v:(u,v,.05,R.random()))(*(lambda a,b:(a,b) if R.random()<.5 else (b,a))(R.uniform(-12,12),R.uniform(8.5,12)*R.choice((-1,1)))),.12,('he1','he2','he2'))
            LV=k
        return f
    for l in range(1,6): DEF['tg%d'%l]=_mk(l)
else:
    def grnd(road=True):
        q=TILE/2-2.1; leaves(TILE*TILE*.9,lambda:(R.uniform(-q,q),R.uniform(-q,q),.14+R.uniform(0,.3),.4+.4*R.random()),.11)
    def mg(water=False): grnd() if not water else None
    _box=box
    def box(m,*a):
        if m=='pool' and a[4]==0: return # 水路は、区画の地面のほうに描く
        _box(m,*a)
    _ar=around
    def around(q,step,fn): _ar(q,step,lambda x,y:fn(x,y) if y>-7.5 or abs(x)>7.5 else None) # 正面の戸口を、木で隠さない
    def tr1(F): oak(0,0,9,3.5,.15,3000); heath(2.6,-1.6,.9); heath(-2.9,-.6,.7)
    def tr2(F): oak(-3.4,1.5,8,3,.15,2400); oak(3.2,-.6,6.4,2.5,.15,1900); heath(.4,-2.4,1)
    DEF.update({'tr1':tr1,'tr2':tr2}); exec(compile(open(os.path.join(_h,'yard.py'),encoding='utf8').read(),'yard.py','exec'))
_hx=hexa; _jr=random.Random(5)
def hexa(m,P,a0,a1,b0,b1,c0,c1):
    """面がぴったり重なると黒くなるので、1つずつごくわずかに大きくする"""
    e=_jr.uniform(.001,.02); _hx(m,P,a0-e,a1+e,b0,b1+e*.3,c0,c1+e)
if not TOP:
    _m=open(os.path.join(_h,'celt_m.py'),encoding='utf8').read(); a=_m.index('def m5(F):'); b=_m.index('def m6(F):'); q=_m[a:b]
    for u,v in(('e=Vector((1,1,0)).normalized(); n=Vector((1,-1,0)).normalized()','e=Vector((1,0,0)); n=Vector((0,-1,0))'),): assert q.count(u)==1; q=q.replace(u,v)
    exec(compile(q,'m5','exec')); DEF['m5']=m5
if __name__=='__main__':
    for nm in NAMES:
        for li in((False,) if MODE=='day' else (True,) if MODE=='light' else (False,True)): build(nm,li)
        print('OK',nm,flush=True)
