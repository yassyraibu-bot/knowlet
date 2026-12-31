"""城と橋の中の絵の土台。../spots/lm.py（石、彫刻、家、塔、霧）を読み、写真の素材を使う材質だけを計算で作る材質に替える。
外から素材を読み込まないので、bpy だけで描ける。bpy は pip install bpy（5.3 で確認）"""
import sys,os,re
HERE=os.path.dirname(os.path.abspath(sys.argv[0]))
_c=open(HERE+'/../clock.py',encoding='utf8').read().split("def gear(")[0].replace('int(A[4])','float(A[4])')
_l=open(HERE+'/../spots/lm.py',encoding='utf8').read()
_l=_l[_l.index('from mathutils import noise'):_l.rindex('exec(open(')]
exec(compile(_c,'clock.py','exec'))
def _bump(nt,L,h,b,st=.6,di=.02,prev=None):
    q=nt.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value=st; q.inputs['Distance'].default_value=di; L(h,q.inputs['Height'])
    if prev: L(prev,q.inputs['Normal'])
    L(q.outputs[0],b.inputs['Normal']); return q.outputs[0]
def wood(n,c,ax='z',sc_=1,r=.72,coat=0,dk=.35):
    """木目。ax は木目の走る向き"""
    if n in M: return M[n]
    m=mat(n,c,r); nt=m.node_tree; b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); L=nt.links.new; N=nt.nodes.new
    tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); s=[9*sc_]*3; s['xyz'.index(ax)]=.55*sc_; mp.inputs['Scale'].default_value=s; L(tc.outputs['Object'],mp.inputs[0])
    a=N('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=1; a.inputs['Detail'].default_value=9; a.inputs['Roughness'].default_value=.62; a.inputs['Distortion'].default_value=.5; L(mp.outputs[0],a.inputs[0])
    f=N('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=5; f.inputs['Detail'].default_value=6; L(mp.outputs[0],f.inputs[0])
    lo=N('ShaderNodeTexNoise'); lo.inputs['Scale'].default_value=.9; lo.inputs['Detail'].default_value=4; L(tc.outputs['Object'],lo.inputs[0])
    rp=N('ShaderNodeValToRGB'); L(a.outputs[0],rp.inputs[0]); E=rp.color_ramp.elements; C=lin(c); E[0].position=.3; E[0].color=tuple(v*dk for v in C[:3])+(1,); E[1].position=.68; E[1].color=tuple(min(1,v*1.35) for v in C[:3])+(1,); e=E.new(.48); e.color=C
    mr=N('ShaderNodeMapRange'); mr.inputs[1].default_value=.3; mr.inputs[2].default_value=.7; mr.inputs[3].default_value=.6; mr.inputs[4].default_value=1.2; L(lo.outputs[0],mr.inputs[0]); mu=N('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; L(rp.outputs[0],mu.inputs[6]); L(mr.outputs[0],mu.inputs[7]); L(mu.outputs[2],b.inputs['Base Color'])
    p=_bump(nt,L,a.outputs[0],b,.7,.02/sc_); _bump(nt,L,f.outputs[0],b,.35,.008/sc_,p); b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.18; return m
def slatem(n,c,w_=.34,h_=.2):
    """石板の屋根"""
    if n in M: return M[n]
    m=mat(n,c,.6); nt=m.node_tree; b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); L=nt.links.new; N=nt.nodes.new; C=lin(c)
    tc=N('ShaderNodeTexCoord'); k=N('ShaderNodeTexBrick'); k.inputs['Scale'].default_value=1; k.inputs['Brick Width'].default_value=w_; k.inputs['Row Height'].default_value=h_; k.inputs['Mortar Size'].default_value=.012; k.inputs['Mortar Smooth'].default_value=.3; k.inputs['Bias'].default_value=-.1
    k.inputs['Color1'].default_value=tuple(v*.6 for v in C[:3])+(1,); k.inputs['Color2'].default_value=tuple(v*1.35 for v in C[:3])+(1,); k.inputs['Mortar'].default_value=tuple(v*.12 for v in C[:3])+(1,); L(tc.outputs['UV'],k.inputs[0])
    no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.3; no.inputs['Detail'].default_value=9; L(tc.outputs['Object'],no.inputs[0]); mm=N('ShaderNodeMapRange'); mm.inputs[1].default_value=.56; mm.inputs[2].default_value=.7; mm.inputs[4].default_value=.6; L(no.outputs[0],mm.inputs[0]); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; L(mm.outputs[0],mx.inputs[0]); L(k.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=lin('4f5a2a'); L(mx.outputs[2],b.inputs['Base Color'])
    _bump(nt,L,no.outputs[0],b,.4,.05,_bump(nt,L,k.outputs[0],b,.8,.05)); return m
_l=_l.replace("oak=mat('oak',tex='weathered_brown_planks',sc_=.45,dark='a8896a')","oak=wood('oak','6b4a30')").replace("slate=mat('slate',tex='roof_slates_03',sc_=.32,dark='8b93a0')","slate=slatem('slate','586168')")
_l=re.sub(r"winl=mat\('winl'[^)]*\)","winl=mat('winl','ffb866',.5,0,'ff9a3a',2.6)",_l)
assert 'tex=' not in _l
exec(compile(_l,'lm.py','exec'))
gold=mat('gold','d9a441',.3,1,bump=6); brz=mat('brz','9a6a34',.38,1,bump=5); blki=mat('blki','23211f',.5,.85,bump=7)
def plait(m,x0,x1,z0,z1,a,b,rad,y=0,amp=None,flat=.6):
    """長方形の組みひも。a×b の目。交わる所は上、下を交互に通る。a と b の最大公約数が、ひもの本数になる"""
    amp=rad*.75 if amp is None else amp; A2,B2=2*a,2*b; seen=set(); W_,H_=(x1-x0)/A2,(z1-z0)/B2
    for s in range(1,A2,2):
        if (s,0) in seen: continue
        i,j,di,dj=s,0,1,1; P=[]
        while True:
            if j in(0,B2) : seen.add((i,j))
            edge=i in(0,A2) or j in(0,B2)
            if i+di<0 or i+di>A2: di=-di
            if j+dj<0 or j+dj>B2: dj=-dj
            if edge: P.append((i+(.18 if i==0 else -.18 if i==A2 else 0),j+(.18 if j==0 else -.18 if j==B2 else 0),0))
            else: P.append((i,j,1 if (i%2==1)==(di*dj>0) else -1))
            i+=di; j+=dj
            if (i,j)==(s,0): break
        n=len(P); Q=[]
        for k in range(n):
            p0,p1,p2,p3=[P[(k+q)%n] for q in(-1,0,1,2)]
            for u in range(8):
                t=u/8; Q.append(tuple(.5*((2*p1[c_])+(-p0[c_]+p2[c_])*t+(2*p0[c_]-5*p1[c_]+4*p2[c_]-p3[c_])*t*t+(-p0[c_]+3*p1[c_]-3*p2[c_]+p3[c_])*t**3) for c_ in range(3)))
        tube(m,[(x0+q[0]*W_,y-amp*q[2],z0+q[1]*H_) for q in Q],rad,True,3)
def taper(m,P,rad,n=14):
    """太さの変わる管。馬の体や首、脚"""
    P=[Vector(p) for p in P]; k=len(P); v=[]
    for i,p in enumerate(P):
        d=(P[min(i+1,k-1)]-P[max(i-1,0)]).normalized(); a=d.cross(Vector((0,1,0))); a=(a if a.length>.05 else Vector((1,0,0))).normalized(); b=d.cross(a); q=rad[i]; q=q if isinstance(q,tuple) else (q,q); v+=[tuple(p+a*q[0]*cos(2*pi*j/n)+b*q[1]*sin(2*pi*j/n)) for j in range(n)]
    return obj('t',v,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]+[tuple(range(n))[::-1],tuple(range((k-1)*n,k*n))],m,True)
def ring(m,x,z,y,R_,rad): tube(m,[(x+R_*cos(2*pi*k/64),y,z+R_*sin(2*pi*k/64)) for k in range(64)],rad,True)
def scroll(m,x,z,y,q,rad,s=1,a0=0,turn=2.1):
    """鉄の飾りの渦"""
    tube(m,[(x+s*q*(1-t*.86)*cos(a0+t*turn*2*pi),y,z+q*(1-t*.86)*sin(a0+t*turn*2*pi)) for t in[i/60 for i in range(61)]],rad)
