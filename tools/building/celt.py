"""「霧の丘の石の町」。毎日の建物と名所の、ケルト音楽に合う外観。city.py と meisho.py の部品と光を使う。
使い方: blender --background --factory-startup --python celt.py -- 素材の場所 出力先 day|light|both サンプル数 名前,名前...
名前は city.py と同じ（10_1 3b_2 lot m2 など）。決まりは ケルトの街の決まり.md"""
import os,sys
_d=os.path.dirname(os.path.abspath(__file__)); _s=open(os.path.join(_d,'city.py'),encoding='utf8').read().split('\nfor nm in NAMES:')[0]
__file__=os.path.join(_d,'city.py')
def _r(a,b):
    global _s
    assert _s.count(a)==1,(a,_s.count(a)); _s=_s.replace(a,b)
_r("T={'brick'","T={**CT,'brick'"); _r("F_={'trim'","F_={'trim'"); _r("    if name in T: tex","    F_.update(CF)\n    if name in T: tex"); _r("W={**{k:","W={**CW,**{k:")
_r("'leaf0':('2c4a1c',.6),'leaf1':('48702a',.55),'leaf2':('6f9638',.5)","'leaf0':('263f1c',.7),'leaf1':('40602c',.65),'leaf2':('6b8038',.6)")
_r("    if name=='railg'","    xtra(name,nt,I,L,light)\n    if name=='railg'")
_r("for li in p.loop_indices: c=me.vertices[me.loops[li].vertex_index].co; uv[li].uv=(c.dot(t),c.dot(b))","q_=UVC.get(mn,{}).get(p.index)\n            for i_,li in enumerate(p.loop_indices): c=me.vertices[me.loops[li].vertex_index].co; uv[li].uv=q_[i_] if q_ else (c.dot(t),c.dot(b))")
_r("if abs(q[0])<4.6 and abs(q[1])<4.6","if abs(q[0])<6 and abs(q[1])<6")
CT={'turf':('sparse_grass',4,'93b05c',.9,1.95,.4),'rub':('stone_wall_04',3.4,'d9d2c2',1.1,2.0,.75),'ash':('stone_wall_04',5,'efe6d2',.7,2.5,.6),'rubY':('medieval_blocks_05',3.4,'fff0cf',1,1.7,.75),'lime':('white_plaster_02',3,'efe7d6',.8,1.12,.6),
 'cob':('mossy_cobblestone',3.6,'d8d8d2',1.2,1.35,.7),'cobY':('mossy_cobblestone',3.6,'ffd98c',1.2,1.7,.8),'rock':('mossy_rock',4,'9ba39c',1.5,1.0,.5),'dry':('stone_wall_04',2.2,'c9c6ba',1.3,1.8,.6),'oakd':('medieval_wood',1.6,'d9b48a',1,1.6,.8),
 'th1':('reed_roof_04',4,'d2b888',2,1.1,.65),'th2':('reed_roof_04',3.2,'9fc25e',1.3,1.5,.8),'th3':('reed_roof_04',3.2,'d59ad0',1.3,1.6,.6),'th4':('reed_roof_04',3.2,'7fb6de',1.3,1.5,.5),'th5':('reed_roof_04',3.2,'ffae1c',1.3,1.9,.9),
 'sl1':('roof_slates_03',4.6,'9db0c0',2,1.15,.8),'sl2':('roof_slates_03',4.6,'8fb862',1.3,1.45,.5),'sl3':('roof_slates_03',4.6,'c58ad0',1.3,1.55,.35),'sl4':('roof_slates_03',4.6,'5a9fe0',1.3,1.5,.45),'sl5':('roof_slates_03',4.6,'ffb01e',1.3,2.2,.6)}
CF={'sea':('163f48',.22,0,.25,.35),'beam':('3a2a1e',.7),'iron':('17191b',.5,.7),'oldg':('c99a45',.3,1),'verd':('6fa08f',.5,.3),'grnp':('1f4a42',.55),'wine':('6e2b2b',.7),'he0':('6f4470',.7),'he1':('9a6a9c',.65),'he2':('c79ac6',.6),'gorse':('d9b02f',.6),'loch':('2b5a62',.05,0,1),'stain':('31566a',.12,0,1,1),'spir':('d9b25c',.35,.9),'glow':('ffcf86',.4),'mush':('d9cdb0',.7),'clk':('f1e6c8',.5)}
CW={'stain':('ffb45e',.8),'glow':('ffb45e',7),'spir':('ffb45e',.5),'clk':('ffdca0',.9)}
MOSS={'rub':.75,'ash':.45,'lime':.35,'dry':1.1,'rock':.95,'cob':.4,'th1':.8,'th4':.35,'th3':.25,'sl1':.6,'sl4':.25,'sl3':.2,'rubY':.15}
def xtra(name,nt,I,L,light):
    N_=nt.nodes.new
    if name in MOSS and I['Base Color'].links:
        src=I['Base Color'].links[0].from_socket; no=N_('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.55; no.inputs['Detail'].default_value=9; no.inputs['Roughness'].default_value=.65; tc=N_('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],no.inputs[0])
        ge=N_('ShaderNodeNewGeometry'); sx=N_('ShaderNodeSeparateXYZ'); L.new(ge.outputs['Position'],sx.inputs[0]); lo=N_('ShaderNodeMapRange'); lo.inputs[1].default_value=0; lo.inputs[2].default_value=4; lo.inputs[3].default_value=.17; lo.inputs[4].default_value=0; L.new(sx.outputs[2],lo.inputs[0])
        ad=N_('ShaderNodeMath'); L.new(no.outputs[0],ad.inputs[0]); L.new(lo.outputs[0],ad.inputs[1]); mr=N_('ShaderNodeMapRange'); mr.inputs[1].default_value=.52; mr.inputs[2].default_value=.72; mr.inputs[3].default_value=0; mr.inputs[4].default_value=min(1,MOSS[name]); L.new(ad.outputs[0],mr.inputs[0])
        mx=N_('ShaderNodeMix'); mx.data_type='RGBA'; L.new(mr.outputs[0],mx.inputs[0]); L.new(src,mx.inputs[6]); n2=N_('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=5; L.new(tc.outputs['Object'],n2.inputs[0]); cr=N_('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=lin('34451c'); cr.color_ramp.elements[0].position=.3; cr.color_ramp.elements[1].color=lin('7d8f3c'); cr.color_ramp.elements[1].position=.7; L.new(n2.outputs[0],cr.inputs[0]); L.new(cr.outputs[0],mx.inputs[7]); L.new(mx.outputs[2],I['Base Color'])
    if name=='stain':
        vo=N_('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=1.9; tc=N_('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],vo.inputs[0]); sp=N_('ShaderNodeSeparateColor'); L.new(vo.outputs['Color'],sp.inputs[0]); cr=N_('ShaderNodeValToRGB'); cr.color_ramp.interpolation='CONSTANT'; e=cr.color_ramp.elements; e[0].color=lin('1f5a5e'); e[1].position=.3; e[1].color=lin('d99a3a')
        for p,c in((.5,'2f4f86'),(.68,'8a3038'),(.84,'4f7a4a')): q=e.new(p); q.color=lin(c)
        L.new(sp.outputs[0],cr.inputs[0]); L.new(cr.outputs[0],I['Base Color']); 
        if light: L.new(cr.outputs[0],I['Emission Color']); I['Emission Strength'].default_value=2.2
UVC={}
exec(compile(_s,'city.py','exec'))
import mathutils
Nz=mathutils.noise
RF={'slate':'sl','thatch':'th'}
RI={'rub':'rubY','ash':'rubY','cob':'cobY','lime':'ivory','verd':'oldg','grnp':'wine'}
def face(m,pts,smooth=False,uv=None):
    if m in RF: m=RF[m]+str(LV or 1)
    elif LV==5: m=RI.get(m,m)
    v,f=G.setdefault(m,([],[]))
    if uv: UVC.setdefault(m,{})[len(f)]=uv
    n=len(v); v.extend(pts); f.append((tuple(range(n,n+len(pts))),smooth))
_b0=build
def build(n,l): UVC.clear(); _b0(n,l)

# ---------- 石の町の部品 ----------
def PL(cx,cy,a):
    """(cx,cy) を通り、a の向きを向いた面"""
    c,s=cos(a),sin(a); return lambda u,z,n:(cx-s*u+c*n,cy+c*u+s*n,z)
CAM=-pi/4
def rev(m,x,y,prof,n=40,smooth=False):
    """丸い壁や屋根。模様がつながるように貼る"""
    L=[0]
    for (r0,z0),(r1,z1) in zip(prof,prof[1:]): L.append(L[-1]+math.hypot(r1-r0,z1-z0))
    rm=max(r for r,_ in prof)*.8
    for i in range(n):
        a,b=2*pi*i/n,2*pi*(i+1)/n
        for k,((r0,z0),(r1,z1)) in enumerate(zip(prof,prof[1:])):
            p=[(x+r0*cos(a),y+r0*sin(a),z0),(x+r0*cos(b),y+r0*sin(b),z0),(x+r1*cos(b),y+r1*sin(b),z1),(x+r1*cos(a),y+r1*sin(a),z1)]; q=[(a*rm,L[k]),(b*rm,L[k]),(b*rm,L[k+1]),(a*rm,L[k+1])]
            if r1<1e-3: p,q=p[:3],q[:3]
            elif r0<1e-3: p,q=[p[0],p[2],p[3]],[q[0],q[2],q[3]]
            face(m,p,smooth,q)
def apts(u,z,w,h,ptd=True,n=7):
    """入口や窓の形。h は頂点までの高さ"""
    if ptd: rise=w*.866; L=[(u+w/2-w*cos(t*pi/3/n),z+h-rise+w*sin(t*pi/3/n)) for t in range(n+1)]; L+=[(2*u-a,b) for a,b in L[-2::-1]]
    else: L=[(u-w/2*cos(t*pi/2/n),z+h-w/2+w/2*sin(t*pi/2/n)) for t in range(2*n+1)]
    return [(u-w/2,z)]+L+[(u+w/2,z)]
def arch(P,u,z,w,h,glass=None,fr_='ash',t=.22,n=.16,ptd=True,mull=0,bars=0,n0=0):
    i=apts(u,z,w,h,ptd); o=apts(u,z-(t if glass!='oakd' else 0),w+2*t,h+t*(2 if ptd else 1)+(0 if glass=='oakd' else t),ptd)
    g=glass or ('g0','g1','g2','g3')[R.choices(range(4),(5,2,3,2))[0]]; f=[P(a,b,n0+.03) for a,b in i]; face(g,f); WIN.append(f)
    for k in range(len(i)):
        j=(k+1)%len(i); a,b,c,d=i[k],i[j],o[j],o[k]; face(fr_,[P(*a,n0+n),P(*b,n0+n),P(*c,n0+n),P(*d,n0+n)][::-1]); face(fr_,[P(*d,n0),P(*c,n0),P(*c,n0+n),P(*d,n0+n)]); face(fr_,[P(*a,n0),P(*b,n0),P(*b,n0+n),P(*a,n0+n)])
    top=lambda x:z+h-(w*.866 if ptd else w/2)+(math.sqrt(max(0,w*w-(w/2+abs(x-u))**2)) if ptd else math.sqrt(max(0,w*w/4-(x-u)**2)))
    m='ash' if w>1.3 else 'iron'; e=.07 if w>1.3 else .035
    for k in range(1,mull+1): x=u-w/2+w*k/(mull+1); hexa(m,P,x-e,x+e,z,top(x),n0+.03,n0+.11)
    for k in range(1,bars+1): b=z+h*k/(bars+1); lim=[x for x in(w/2*s/20 for s in range(21)) if top(u+x)>=b]; x=max(lim) if lim else 0; hexa('iron',P,u-x,u+x,b-.03,b+.03,n0+.03,n0+.08)
def archdoor(P,u,z,w,h,ptd=False,m='oakd',n0=0):
    arch(P,u,z,w,h,m,'ash',.3,.22,ptd,n0=n0)
    for b in(.25,.62): hexa('iron',P,u-w/2,u+w/2,z+h*b,z+h*b+.09,n0+.03,n0+.09)
    p=P(u+w/2+.6,z+h*.8,n0+.5); lantern(*p,None)
def lantern(x,y,z=.15,h=3.2,pw=130):
    """h=None なら壁かけ"""
    if h: rev('iron',x,y,[(.16,z),(.07,z+.35),(.055,z+h)],8); q=z+h; bar('iron',(x,y,q),(x+.42,y-.42,q),.04,5); bar('iron',(x,y,q-.6),(x+.3,y-.3,q),.03,5); x+=.42; y-=.42; z=q-.75
    cbox('glow',x,y,.24,.24,z,z+.4); [cbox('iron',x+a,y+b,.05,.05,z,z+.42) for a in(-.14,.14) for b in(-.14,.14)]; rev('iron',x,y,[(.26,z+.4),(.05,z+.62),(.03,z+.75),(0,z+.75)],4); cbox('iron',x,y,.34,.34,z-.05,z); LAMPS.append((x+.25,y-.25,z+.1,pw,(1,.62,.28)))
def spiral(P,u,z,r,m='spir',n=.08,w=None,k3=True,ring=False):
    """三つの渦"""
    if r<2.2: k3=False; w=w or r*.07
    w=w or r*.085
    def rib(L,e):
        for (a,b),(c,d) in zip(L,L[1:]):
            q=math.hypot(c-a,d-b) or 1; x,y=-(d-b)/q*e,(c-a)/q*e; face(m,[P(a+x,b+y,n),P(a-x,b-y,n),P(c-x,d-y,n),P(c+x,d+y,n)]); face(m,[P(a+x,b+y,0),P(a+x,b+y,n),P(c+x,d+y,n),P(c+x,d+y,0)]); face(m,[P(a-x,b-y,0),P(a-x,b-y,n),P(c-x,d-y,n),P(c-x,d-y,0)])
    if not k3: return rib([(u+r*(1-i/60)*cos(i*.33),z+r*(1-i/60)*sin(i*.33)) for i in range(58)],w)
    for k in range(3):
        g=pi/2+2*pi*k/3; cx,cy=u+r*.54*cos(g),z+r*.54*sin(g); L=[(cx+r*(.05+.4*i/44)*cos(g+pi+(44-i)*.3),cy+r*(.05+.4*i/44)*sin(g+pi+(44-i)*.3)) for i in range(45)]; rib(L,w)
    if ring: rib([(u+r*1.06*cos(i*pi/24),z+r*1.06*sin(i*pi/24)) for i in range(49)],w)
def knot(P,u0,u1,z,h,m='oldg',n=.06):
    """組みひもの帯"""
    k=max(2,round((u1-u0)/(h*1.5))); N=k*10
    for ph in(0,pi):
        L=[(u0+(u1-u0)*i/N,z+h/2+h*.34*sin(ph+i*pi/5)) for i in range(N+1)]
        for (a,b),(c,d) in zip(L,L[1:]): face(m,[P(a,b-h*.09,n),P(c,d-h*.09,n),P(c,d+h*.09,n),P(a,b+h*.09,n)])
    for b in(z,z+h*.93): hexa(m,P,u0,u1,b,b+h*.07,0,n)
def groof(m,wall,x0,x1,y0,y1,z,h,ov=.5,axis='x',th=.2,step=False,sag=0):
    """急な切妻屋根。茅は th を厚く、sag で丸みをつける。step は段々の破風"""
    if axis=='x': P=lambda a,b,c:(a,b,c); a0,a1,b0,b1=x0,x1,y0,y1
    else: P=lambda a,b,c:(b,a,c); a0,a1,b0,b1=y0,y1,x0,x1
    mid=(b0+b1)/2; hf=(b1-b0)/2; k=h/hf; N=7 if sag else 1; e0=0 if step else ov
    for a in(a0,a1): face(wall,[P(a,b0,z),P(a,b1,z),P(a,mid,z+h)])
    for s in(-1,1):
        C=[]
        for i in range(N+1): f=i/N; C.append((mid+s*(hf+ov)*(1-f),z-ov*k+(h+ov*k)*f+sag*sin(pi*f)))
        SL=math.hypot(hf+ov,h+ov*k)
        A=[a0-e0+(a1-a0+2*e0)*i/8 for i in range(9)]
        for i in range(N):
            (p,q),(r,t)=C[i],C[i+1]
            for u,v in zip(A,A[1:]): face(m,[P(u,p,q+th),P(v,p,q+th),P(v,r,t+th),P(u,r,t+th)],False,[(u,SL*i/N),(v,SL*i/N),(v,SL*(i+1)/N),(u,SL*(i+1)/N)])
            face(m,[P(a0-e0,p,q),P(a1+e0,p,q),P(a1+e0,r,t),P(a0-e0,r,t)])
            for a in(a0-e0,a1+e0): face(m if sag else 'beam',[P(a,p,q),P(a,r,t),P(a,r,t+th),P(a,p,q+th)])
        p,q=C[0]; face(m if sag else 'beam',[P(a0-e0,p,q),P(a1+e0,p,q),P(a1+e0,p,q+th),P(a0-e0,p,q+th)])
    if sag:
        rp=[(a0-e0-.05+(a1-a0+2*e0+.1)*i/10) for i in range(11)]
        for u,v in zip(rp,rp[1:]):
            for g in range(6): c=lambda q:(mid+.42*cos(pi*q/6),z+h+th-.12+.42*sin(pi*q/6)); (p,q),(r,t)=c(g),c(g+1); face(m,[P(u,p,q),P(v,p,q),P(v,r,t),P(u,r,t)],False,[(u*2,g*.3),(v*2,g*.3),(v*2,g*.3+.3),(u*2,g*.3+.3)])
    else: hexa('ash',P,a0-e0,a1+e0,mid-.16,mid+.16,z+h+th-.12,z+h+th+.14)
    if step:
        n=max(4,round(h/1.1))
        for a in(a0,a1):
            for i in range(n):
                w=hf*(1-i/n)+.12; hexa('ash',P,a-.32,a+.32,mid-w,mid+w,z+h*i/n-.1,z+h*(i+1)/n+.42)
def quoin(x,y,z0,z1,m='ash'):
    n=int((z1-z0)/.55)
    for i in range(n): a,b=(.62,.34) if i%2 else (.34,.62); cbox(m,x,y,a*1.5,b*1.5,z0+i*.55,z0+i*.55+.47)
def hall(x0,x1,y0,y1,z0,z1,wall='rub'):
    box(wall,x0,x1,y0,y1,z0,z1); box('ash',x0-.15,x1+.15,y0-.15,y1+.15,z0-.1,z0+.45)
    for x,y in((x0,y0),(x1,y0),(x1,y1)): quoin(x,y,z0+.45,z1-.1)
    return side('y',x0,x1,y0,y1),side('x',x0,x1,y0,y1)
def tower(x,y,r,z0,z1,rh,wall='rub',roof='slate',wins=(),cren=False,n=36,fin=True,door_=None,corb=True):
    """丸い塔。wins=[(向き,高さ,幅,背)]"""
    rev(wall,x,y,[(r*1.13,z0),(r*1.03,z0+(z1-z0)*.12),(r,z0+(z1-z0)*.2),(r,z1)],n); R1=r*1.14 if corb else r*1.02
    rev('ash',x,y,[(r,z1-1),(R1,z1-.55),(R1,z1)],n); 
    if corb:
        for i in range(int(r*7)): a=2*pi*i/int(r*7); P=PL(x+r*cos(a),y+r*sin(a),a); hexa('ash',P,-.14,.14,z1-1.35,z1-.7,-.1,r*.15)
    if cren:
        rev(wall,x,y,[(R1,z1),(R1,z1+.6),(R1-.45,z1+.6),(R1-.45,z1)],n); rev('ash',x,y,[(R1-.4,z1+.1),(0,z1+.1)],n); k=int(R1*2.4)
        for i in range(k): P=PL(x+R1*cos(2*pi*i/k),y+R1*sin(2*pi*i/k),2*pi*i/k); hexa(wall,P,-.42,.42,z1+.5,z1+1.4,-.45,0); hexa('ash',P,-.47,.47,z1+1.4,z1+1.52,-.5,.05)
    if rh:
        q=r*.72 if cren else R1; b=z1+(1.6 if cren else 0)
        if cren: rev(wall,x,y,[(q,z1),(q,b)],n)
        o=q*1.2; rev('beam',x,y,[(q*.9,b-.12),(o,b-.12),(o,b+.06)],n); rev(roof,x,y,[(o,b+.04),(q*.86,b+rh*.16),(q*.5,b+rh*.5),(.06,b+rh)],n)
        if fin: rev('oldg',x,y,[(.16,b+rh-.4),(.1,b+rh+.1),(.24,b+rh+.35),(.1,b+rh+.6),(.04,b+rh+1.5),(0,b+rh+1.5)],10)
    for a,h,w,t in wins: arch(PL(x+r*cos(a),y+r*sin(a),a),0,h,w,t,n0=.02,bars=1)
def cren(x0,x1,y0,y1,z,m='rub',h=.7,t=.45):
    for a in((x0,x1,y0,y0+t),(x0,x1,y1-t,y1),(x0,x0+t,y0,y1),(x1-t,x1,y0,y1)): box(m,*a,z,z+h)
    for P,W in((side('y',x0,x1,y0,y1),x1-x0),(side('x',x0,x1,y0,y1),y1-y0),(lambda u,q,n:(x0+u,y1+n,q),x1-x0),(lambda u,q,n:(x0-n,y0+u,q),y1-y0)):
        k=max(2,round(W/1.7))
        for i in range(k+1): u=min(W-.8,max(0,W*i/k-.4)); hexa(m,P,u,u+.8,z+h,z+h+.85,-t,0); hexa('ash',P,u-.05,u+.85,z+h+.85,z+h+.97,-t-.05,.05)
def crenrow(P,W,z,m='rub'):
    k=max(2,round(W/1.7)); hexa(m,P,0,W,z,z+.6,-.45,.12)
    for i in range(k+1): u=min(W-.8,max(0,W*i/k-.4)); hexa(m,P,u,u+.8,z+.6,z+1.45,-.45,.12); hexa('ash',P,u-.05,u+.85,z+1.45,z+1.57,-.5,.17)
def buttress(P,u,z0,z1,w=.8,d=1.1):
    hexa('rub',P,u-w/2,u+w/2,z0,z0+(z1-z0)*.55,0,d); hexa('rub',P,u-w/2,u+w/2,z0+(z1-z0)*.55,z1-.5,0,d*.55)
    for a,b,c in((z0+(z1-z0)*.55,d,d*.55),(z1-.5,d*.55,0)): face('ash',[P(u-w/2-.06,a,b+.06),P(u+w/2+.06,a,b+.06),P(u+w/2+.06,a+.7,c),P(u-w/2-.06,a+.7,c)]); [face('ash',[P(v,a,b),P(v,a+.7,c),P(v,a,c)]) for v in(u-w/2,u+w/2)]
def chim(x,y,z0,z1,s=1.1):
    cbox('rub',x,y,s,s,z0,z1); cbox('ash',x,y,s+.3,s+.3,z1,z1+.25); [rev('wine',x+a,y,[(.2,z1+.25),(.15,z1+.8),(0,z1+.8)],8) for a in(-.25,.25)]
def slab_(x,y,h,w=1.1,a=CAM,sp=False,z=.15,lean=0):
    """立石。形はひとつずつ違う"""
    d=w*.45; K=5; o=[]
    for i in range(K+1):
        f=i/K; q=(1-.28*f-.35*max(0,f-.7)/.3); o.append([(sx*w/2*q*R.uniform(.86,1.08),z-.2+(h+.2)*f+(R.uniform(-.12,.12)*h*.3 if i==K else 0),sy*d/2*q*R.uniform(.85,1.1)) for sx,sy in((-1,1),(1,1),(1,-1),(-1,-1))])
    P=PL(x,y,a); Q=lambda p:(lambda t:(t[0]+lean*(p[1]-z)*.7,t[1],t[2]))(P(*p))
    for i in range(K):
        for j in range(4): k=(j+1)%4; face('rock',[Q(o[i][j]),Q(o[i][k]),Q(o[i+1][k]),Q(o[i+1][j])])
    face('rock',[Q(p) for p in o[K]])
    if sp: spiral(lambda u,v,n:Q((u,v,d/2*.95+n)),0,z+h*.58,w*.32,'spir',.06,w*.045,False)
def drywall(P,u0,u1,h=.85,z=.12,t=.5):
    hexa('dry',P,u0,u1,z,z+h,-t,0); n=max(1,int((u1-u0)/.42))
    for i in range(n): a=u0+(u1-u0)*i/n; hexa('rock',P,a+.02,a+(u1-u0)/n-.02,z+h-.05,z+h+R.uniform(.1,.26),-t-.04,.04)
def ivy(P,u0,u1,z0,z1,n=700,cur=None):
    s=R.uniform(0,99); k=[0]
    def f():
        for _ in range(40):
            u,z=R.uniform(u0,u1),z0+(z1-z0)*R.random()**1.5
            if Nz.noise(Vector((u*.45+s,z*.3,0)))>-.05+.35*(z-z0)/(z1-z0): break
        return (*P(u,z,R.uniform(.03,.22)),R.random()*.8)
    leaves(n,f,.17)
def heath(x,y,r=.8,n=150,z=.15,k='he'):
    def f(): a,b=R.uniform(0,2*pi),R.random(); q=r*R.uniform(.6,1); return x+q*cos(a)*math.sqrt(1-b*b),y+q*sin(a)*math.sqrt(1-b*b),z+q*b*.75,b
    leaves(n*.4,lambda:(lambda p:(p[0],p[1],p[2]*.85+z*.1,.2))(f()),.12); leaves(n,f,.09,('he0','he1','he2') if k=='he' else ('gorse','gorse','leaf2'))
def oak(x,y,h=6,r=2.3,z=.15,n=1700,kind=None):
    k=kind or {3:'he',5:'gd'}.get(LV,'leaf')
    for i in range(4): a=i*pi/2+.4; bar('bark',(x,y,z+h*.28),(x+cos(a)*r*.6,y+sin(a)*r*.6,z+h*.62),.1,5)
    rev('bark',x,y,[(.42,z),(.24,z+.5),(.2,z+h*.35),(.06,z+h*.8)],8); tree(x,y,h,r,z,n,k)
def barrel(x,y,z=.17,s=1): rev('oakd',x,y,[(.32*s,z),(.42*s,z+.45*s),(.32*s,z+.9*s),(0,z+.9*s)],12); [rev('iron',x,y,[(.4*s,z+c*s),(.4*s,z+(c+.07)*s)],12) for c in(.22,.62)]
def timber(P,W,z0,z1,nb,skip=()):
    for i in range(nb+1): u=W*i/nb; hexa('beam',P,max(0,u-.14),min(W,u+.14),z0,z1,0,.1)
    for z in(z0,z1-.25): hexa('beam',P,0,W,z,z+.25,0,.12)
    for i in range(nb):
        if i in skip: continue
        a,b=W*i/nb,W*(i+1)/nb; s=i%2; bar('beam',P(a if s else b,z0+.2,.04),P(b if s else a,z1-.2,.04),.11,4)
def banner(P,u,z,w,h,m='grnp',n=.15):
    hexa('iron',P,u-w/2-.1,u+w/2+.1,z,z+.08,0,n+.1); face(m,[P(u-w/2,z-h,n),P(u,z-h-w*.5,n),P(u+w/2,z-h,n),P(u+w/2,z,n),P(u-w/2,z,n)]); spiral(lambda a,b,c:P(a,b,n+c),u,z-h*.5,w*.34,'oldg',.03)
def grnd(road=True):
    h=TILE/2; box('cob',-h,h,-h,h,-.05,0); q=h-2.1; box('dry',-q,q,-q,q,0,.13); box('turf',-q+.25,q-.25,-q+.25,q-.25,.1,.16)
    def f(): x,y=R.uniform(-q,q),R.uniform(-q,q); return x,y,.16+R.uniform(0,.14),.4+.4*R.random()
    leaves(TILE*TILE*3.2,f,.1)
def path(x0,x1,y0,y1): box('cob',x0,x1,y0,y1,.12,.19)
def zone():
    """覚えた段階で変わる、まわりの様子"""
    global R
    keep=R; R=random.Random(SEED)
    lantern(9.2,-9.2); lantern(-9.2,-9.2); lantern(9.2,9.2)
    if LV==1: slab_(-8.6,-4,1.5,.8); slab_(8.6,3,1.2,.7)
    if LV==2: around(9,4.4,lambda x,y:oak(x,y,4.3,1.5,.15,900)); around(8.7,2.9,lambda x,y:heath(x,y,.55,60,k='he') if R.random()<.35 else hedge(x-.6,x+.6,y-.5,y+.5,.6))
    if LV==3:
        around(9,1.35,lambda x,y:heath(x+R.uniform(-.3,.3),y+R.uniform(-.3,.3),R.uniform(.7,1.05),170)); around(9,6,lambda x,y:oak(x,y,4.4,1.55,.2,1000))
        leaves(1500,lambda:(lambda u,v:(u,v,.05,R.random()))(*(lambda a,b:(a,b) if R.random()<.5 else (b,a))(R.uniform(-12,12),R.uniform(8.5,12)*R.choice((-1,1)))),.12,('he1','he2','he2'))
    if LV==4:
        for a in((-12,12,-12,-9.9),(-12,12,9.9,12),(-12,-9.9,-9.9,9.9),(9.9,12,-9.9,9.9)): box('pool',*a,0,.12)
        for a,b in((0,-11),(11,0)): # 小さな石橋
            for i in range(8): t0,t1=pi*i/8,pi*(i+1)/8; F_=lambda t,w,k=0:(a-1.35*cos(t),b+w,.1+1.0*sin(t)+k) if b else (a+w,b-1.35*cos(t),.1+1.0*sin(t)+k); face('cob',[F_(t0,-1.0),F_(t0,1.0),F_(t1,1.0),F_(t1,-1.0)]); [face('dry',[F_(t0,w),F_(t1,w),F_(t1,w,.45),F_(t0,w,.45)]) for w in(-1.02,1.02)]
        def reed():
            a,b=R.uniform(-11.7,11.7),R.choice((-1,1))*R.uniform(9.7,10.3); return (a,b) if R.random()<.5 else (b,a)
        for _ in range(70): x,y=reed(); leaves(7,lambda:(x+R.uniform(-.25,.25),y+R.uniform(-.25,.25),.15+R.uniform(0,.8),.5),.13)
        around(9.1,6.1,lambda x,y:oak(x,y,3.9,1.3,.15,800)); [LAMPS.append((x,y,.9,70,(.35,.75,1))) for x,y in((-6,-11),(6,-11),(11,-6),(11,6))]
    if LV==5:
        around(8.9,5.9,lambda x,y:slab_(x,y,2.2,1.05,CAM,True)); around(8.9,4.45,lambda x,y:oak(x+1.4,y,4,1.4,.15,800)); [box('oldg',*a,.1,.22) for a in((-9.9,9.9,-9.9,-9.6),(-9.9,9.9,9.6,9.9),(-9.9,-9.6,-9.6,9.6),(9.6,9.9,-9.6,9.6))]
    R=keep
def climb(P,W,z0,z1):
    if LV==2: ivy(P,0,W,z0,z1,int(W*(z1-z0)*16))
    if LV==3:
        ivy(P,0,W,z0,z0+(z1-z0)*.7,int(W*(z1-z0)*7)); s=R.uniform(0,99); leaves(W*(z1-z0)*4,lambda:(*P(R.uniform(0,W),z0+(z1-z0)*.6*R.random()**1.3,R.uniform(.1,.25)),R.random()),.13,('he1','he2','he2'))

# ---------- 毎日の建物 ----------
def c10(F):
    """茅の小屋"""
    grnd(); x0,x1,y0,y1=-4.6,3.4,-2.6,3; z=.2; Y,X=hall(x0,x1,y0,y1,z,z+2.7,'lime')
    archdoor(Y,4,z,1.15,2.15); arch(Y,1.6,z+.9,.9,1.25,ptd=False,mull=1,bars=1); arch(Y,6.4,z+.9,.9,1.25,ptd=False,mull=1,bars=1); arch(X,2.8,z+.9,.95,1.3,ptd=False,mull=1,bars=1); climb(X,5.6,z,z+3.2)
    groof('thatch','lime',x0,x1,y0,y1,z+2.7,3.7,.75,th=.55,sag=.35); arch(side('x',x0,x1,y0,y1),2.8,z+3.5,.6,.9,ptd=False); chim(-3.4,.9,z+4.5,z+7.6)
    path(-1.2,0,-9.7,y0); Q=side('y',-8.6,8.6,-7.9,0); drywall(Q,0,7.2); drywall(Q,8.8,17.2); S=side('x',0,8.6,-7.9,8.6); drywall(S,0,16); oak(6,5.2,6.6,2.5); heath(-6.6,-5.6,.9); heath(-5.4,-6.2,.7); flowers(1,5.6,-5.6,-3.9); barrel(3.0,-3.2); slab_(-7,0,2.4,1.1,CAM,F>1); zone()
def c20(F):
    """丸い塔のある農家"""
    grnd(); x0,x1,y0,y1=-5.4,5.2,-2,4.4; z=.2; Y,X=hall(x0,x1,y0,y1,z,z+4.4); archdoor(Y,6.6,z,1.3,2.4,True)
    for u in(4.4,9.2): arch(Y,u,z+.95,.95,1.5,mull=1,bars=2)
    for u in(4.4,6.6,9.2): arch(Y,u,z+2.95,.7,1.05,bars=1)
    for u in(1.7,4.7): arch(X,u,z+1,.95,1.5,mull=1,bars=2)
    arch(X,3.2,z+4.2,.9,1.7,mull=1,bars=2); climb(X,6.4,z,z+4.4); climb(Y,10.6,z,z+4)
    groof('thatch','rub',x0,x1,y0,y1,z+4.4,4.4,.7,th=.55,sag=.35); chim(4,1.2,z+6,z+10.4); tower(-4.6,-2.2,2.3,z,z+6.6,4.8,wins=((-pi/2,2,.7,1.4),(-pi/4,4,.7,1.4),(-pi/2-.3,4.6,.6,1.1)))
    path(.4,1.9,-9.7,y0); Q=side('y',-8.6,8.6,-8.2,0); drywall(Q,0,8.6); drywall(Q,10.8,17.2); drywall(side('x',0,8.6,-8.2,8.6),0,16.4); oak(7,6,7,2.5); oak(-7.4,5.4,5.6,2); flowers(3,7.4,-5.6,-4); heath(5,-6.6,.9); barrel(6.2,-1.4); barrel(6.3,-.5); zone()
def c3b(F):
    """宿屋。石の1階に、木組みの2階"""
    grnd(); x0,x1,y0,y1=-6.6,6.2,-4.4,5.4; z=.2; Y,X=hall(x0,x1,y0,y1,z,z+3.8); archdoor(Y,6.4,z,1.6,2.8)
    for u in(2,4,8.8,10.9): arch(Y,u,z+1,1.15,1.9,ptd=False,mull=1,bars=2,glass='shopg')
    for u in(2,4.9,7.8): arch(X,u,z+1,1.15,1.9,ptd=False,mull=1,bars=2)
    a,b,c,d=x0-.5,x1+.5,y0-.5,y1+.5; t=z+3.8; box('beam',a,b,c,d,t,t+.25); box('lime',a,b,c,d,t+.25,t+3.6); P,Q=side('y',a,b,c,d),side('x',a,b,c,d); timber(P,b-a,t+.2,t+3.6,8,(1,3,4,6)); timber(Q,d-c,t+.2,t+3.6,6,(1,4))
    W=(b-a)/8; [window(lambda u,v,n:P(u,v,n+.24),W*(i+.5)-.5,W*(i+.5)+.5,t+1.1,t+2.7,'beam',1,1) for i in(1,3,4,6)]; W=(d-c)/6; [window(lambda u,v,n:Q(u,v,n+.24),W*(i+.5)-.5,W*(i+.5)+.5,t+1.1,t+2.7,'beam',1,1) for i in(1,4)]
    groof('slate','lime',a,b,c,d,t+3.6,6.4,.6); h=t+3.6
    for u in(-3.6,3.4): # 屋根窓
        cbox('lime',u,c+1.9,1.7,2.6,h+.2,h+2.1); D=side('y',u-.85,u+.85,c+.6,0); arch(D,.85,h+.6,.8,1.3,ptd=False,mull=1,bars=1); groof('slate','lime',u-.85,u+.85,c+.6,c+4,h+2.1,1.5,.25,'y',.14)
    arch(Q,(d-c)/2,h+1,1.3,2.4,mull=1,bars=3,glass='stain'); chim(-4.6,2.4,h+3,h+8); climb(X,9.8,z,z+3.6); climb(Q,d-c,t,t+3.4) if LV==2 else 0
    p=Y(4.9,z+3.4,1.6); bar('iron',Y(4.9,z+3.6,0),Y(4.9,z+3.6,2),.06); S=lambda u,v,n:(Y(4.9,0,0)[0]+n,y0-1.2+u,v); face('grnp',[S(.75*cos(i*pi/12),z+2.6+.75*sin(i*pi/12),.08) for i in range(24)]); spiral(lambda u,v,n:S(u,v,.1+n),0,z+2.6,.55,'oldg',.05)
    for x in(-4.6,3.6): cbox('oakd',x,-6.8,2.2,.9,.85,.97); [cbox('oakd',x,-6.8+s*.85,2.2,.35,.5,.58) for s in(-1,1)]; [cbox('beam',x+s*.8,-6.8,.14,1.6,.17,.85) for s in(-1,1)]
    path(-1,.8,-9.7,y0); [barrel(5.6,-5.2-i*.9) for i in range(2)]; oak(-7.6,7.4,6,2.1); heath(8,-7,.9); heath(-8,-8,.9); zone()
def c4a(F):
    """塔の家"""
    grnd(); x0,x1,y0,y1=-4.6,4.6,-3.6,5.2; z=.3; box('rock',-6.4,6.4,-5.4,7,.1,.5); T=15.5; Y,X=hall(x0,x1,y0,y1,z,T); archdoor(Y,4.6,z+.3,1.6,3,True)
    for h in(5.6,9.2):
        for u in(2.2,7): arch(Y,u,h,1,2,mull=1,bars=2)
        for u in(2.4,6.4): arch(X,u,h,1,2,mull=1,bars=2)
    arch(Y,4.6,11.8,1.7,3,mull=1,bars=3,glass='stain'); arch(X,4.4,11.8,1.7,3,mull=1,bars=3,glass='stain'); [hexa('ash',P,0,9.2 if P is Y else 8.8,h,h+.22,0,.12) for P in(Y,X) for h in(5,11.2)]
    climb(Y,9.2,.4,9); climb(X,8.8,.4,11)
    for k in range(9): [hexa('ash',P,.3+k*1.05,.62+k*1.05,T-.8,T,0,.5) for P in(Y,X)]
    a,b,c,d=x0-.5,x1+.5,y0-.5,y1+.5; box('rub',a,b,c,d,T,T+.3); cren(a,b,c,d,T+.3); A=(x0+1.1,x1-1.1,y0+1.2,y1-1); box('rub',*A,T,T+3.2); groof('slate','rub',*A,T+3.2,5,.4,step=True); arch(side('x',*A),3.3,T+3.6,1,2.2,mull=1,bars=2); arch(side('y',*A),2,T+1.2,.8,1.5); arch(side('y',*A),5,T+1.2,.8,1.5)
    for x,y in((a+.3,c+.3),(b-.3,c+.3),(b-.3,d-.3)): tower(x,y,1.25,T-3.2,T+2.6,3.6,wins=((CAM,T+.3,.5,1.1),),n=22); rev('ash',x,y,[(.1,T-4.6),(1.4,T-3.1)],22)
    chim(-1.6,2.6,T+6,T+10); banner(Y,2.2,5.2,1,1.9); banner(Y,7,5.2,1,1.9); Q=side('y',-8.6,8.6,-7.9,0); drywall(Q,0,7,1.2); drywall(Q,10.2,17.2,1.2); drywall(side('x',0,8.6,-7.9,8.6),0,16.4,1.2); path(-1.2,1.2,-9.7,y0); oak(-7.4,6.6,6,2.2); oak(7.4,7.4,5.4,1.9); heath(-7,-6.4,1); heath(6.8,-6.4,1); zone()
def c5c(F):
    """詩人の館。大きなアーチ窓と、丸い塔"""
    grnd(); x0,x1,y0,y1=-7.6,6.4,-3.4,5.6; z=.3; H=9; Y,X=hall(x0,x1,y0,y1,z,H)
    for u in(3.3,6.1,8.9,11.7): arch(Y,u,z+1.6,1.7,5.8,mull=1,bars=5,glass='stain')
    [buttress(Y,u,z,H-.3) for u in(1.9,4.7,7.5,10.3,13.1)]; [buttress(X,u,z,H-.3) for u in(.5,8.5)]; climb(X,9,z,H)
    archdoor(X,4.5,z,2,3.6,True); knot(X,1.5,7.5,H-1.4,.8); groof('slate','rub',x0,x1,y0,y1,H,8.6,.5,step=True); Q=side('x',x0,x1,y0,y1); c=(4.5,H+2.7); r=1.75; face('stain',[Q(c[0]+r*cos(i*pi/16),c[1]+r*sin(i*pi/16),.36) for i in range(32)]); spiral(lambda u,v,n:Q(u,v,n+.36),*c,r,'oldg',.16,.16); knot(Y,0,14,H-.75,.6)
    tower(-6.2,-3.6,2.7,z,16.5,8.5,wins=((-pi/2,3,.8,1.8),(CAM,6.5,.8,1.8),(-pi/2,10,.8,1.8),(CAM,13,.9,2),(-pi/2-.5,13,.9,2),(CAM+.9,13,.9,2)))
    rev('verd',-.4,1.1,[(1.1,H+7.6),(1.1,H+9.4),(1.5,H+9.5),(.7,H+11),(.1,H+13.6),(0,H+13.6)],8); path(6.4,9.8,0,2.2); path(-3,-1,-9.7,-7); oak(-7.4,8,6,2); oak(8,7.6,5.4,1.9); [slab_(x,y,h,1.3,CAM,g) for x,y,h,g in((-1.8,-8,3.4,1),(2.4,-6.7,2.3,0),(4.6,-7.9,2.8,0))]; heath(7.6,-6,1); heath(-8,-8,.8); zone()
def c6c(F):
    """丘の城館"""
    grnd(); z=.2
    for r,h0,h1 in((9.4,.1,1.6),(8.4,1.6,3)): n=26; o=[1+R.uniform(-.06,.05) for _ in range(n+1)]; o[n]=o[0]; [face('rock',[((r+.5)*o[i]*cos(2*pi*i/n),(r+.5)*o[i]*sin(2*pi*i/n),h0),((r+.5)*o[i+1]*cos(2*pi*(i+1)/n),(r+.5)*o[i+1]*sin(2*pi*(i+1)/n),h0),(r*o[i+1]*cos(2*pi*(i+1)/n),r*o[i+1]*sin(2*pi*(i+1)/n),h1),(r*o[i]*cos(2*pi*i/n),r*o[i]*sin(2*pi*i/n),h1)]) for i in range(n)]; face('grass',[((r+.02)*o[i]*cos(2*pi*i/n),(r+.02)*o[i]*sin(2*pi*i/n),h1) for i in range(n)])
    z=3; x0,x1,y0,y1=-6,5.6,-5,6; Y,X=hall(x0,x1,y0,y1,z,z+5.4); crenrow(Y,11.6,z+5.4); crenrow(X,11,z+5.4); archdoor(Y,6,z,2.4,4,True); hexa('ash',Y,3.9,4.5,z,z+5.4,0,.5); hexa('ash',Y,7.5,8.1,z,z+5.4,0,.5); spiral(Y,6,z+4.75,.55,'oldg',.12)
    [arch(X,u,z+2,.9,2,bars=2) for u in(3,5.6,8.2)]; climb(X,11,z,z+5); climb(Y,11.6,z,z+4)
    K=(-3.6,3.6,-1.6,5); P,Q=hall(*K,z+4,z+15); [arch(p,u,h,1.1,2.6,mull=1,bars=3,glass='stain' if h>12 else None) for p,W in((P,7.2),(Q,6.6)) for u in(W*.28,W*.72) for h in(z+6.8,z+11)]; cren(-4,4,-2,5.4,z+15); box('ash',-4,4,-2,5.4,z+14.6,z+15.1); k=(-2.8,2.8,-.7,4.1); box('rub',*k,z+15,z+17); groof('slate','rub',*k,z+17,5.2,.4,step=True); banner(P,3.6,z+13.6,1.4,3)
    tower(x0+.2,y0+.2,2.1,z-1,z+10.5,6.4,wins=((-pi/2,z+3,.6,1.4),(CAM,z+7.4,.7,1.7),(-pi/2-.4,z+7.4,.7,1.7))); tower(x1-.2,y0+.2,2.3,z-1,z+13,7.2,wins=((CAM,z+3,.6,1.4),(-pi/2,z+6.5,.6,1.4),(CAM,z+10,.8,1.8),(-pi/2-.2,z+10,.8,1.8),(0,z+10,.8,1.8))); tower(x1-.2,y1-.4,2,z-1,z+9.5,5.8,wins=((CAM,z+6.4,.7,1.6),(0,z+3,.6,1.4)))
    tower(-3.4,4.4,2.2,z+6,z+21,8.4,wins=((CAM,z+17.4,.8,2),(-pi/2-.3,z+17.4,.8,2),(-pi/2-.2,z+13,.7,1.6))); steps(side('y',-1.4,1.6,y0-.2,0),0,3,.17,2.9,9,.42); oak(-8,7.6,5.6,2); heath(5.8,-7.8,.9); heath(-5,-8,1); zone()
def lot(F):
    grnd(); oak(-5,4.6,5.6,2); slab_(3.4,-2,2.6,1.2,CAM,True); slab_(5.6,.6,2,1); slab_(1.2,1.6,2.2,1); heath(5.6,5,1); heath(-5.4,-4.4,.9); lantern(9.2,-9.2); drywall(side('y',-8.6,8.6,-8.4,0),1,8); drywall(side('x',0,8.6,-8.4,8.6),4,15)
DEF.update({'10':c10,'20':c20,'3a':c20,'3b':c3b,'3c':c3b,'4a':c4a,'4b':c3b,'4c':c5c,'5a':c4a,'5b':c5c,'5c':c5c,'6a':c4a,'6b':c6c,'6c':c6c,'lot':lot})
exec(compile(open(os.path.join(_d,'celt_d.py'),encoding='utf8').read(),'celt_d.py','exec'))
_m=os.path.join(_d,'celt_m.py')
if os.path.exists(_m): exec(compile(open(_m,encoding='utf8').read(),'celt_m.py','exec'))
if __name__=='__main__' and not globals().get('CELT_LIB'):
    for nm in NAMES:
        for li in((False,) if MODE=='day' else (True,) if MODE=='light' else (0,1) if MODE=='blink' else (False,True)): build(nm,li)
        print('OK',nm,flush=True)
