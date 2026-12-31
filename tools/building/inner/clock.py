"""時計塔の中の壁と大時計。python clock.py -- - 出力先 room サンプル 高さ 見出しの書体(KaiseiDecol-Bold.ttf)
歯車と鐘は ../clock.py の絵をそのまま重ねる（位置は index.html の GR）。文字盤の半径と画角は、そこに合わせてある"""
import sys,os; exec(compile(open(os.path.dirname(os.path.abspath(sys.argv[0]))+'/base.py',encoding='utf8').read(),'base.py','exec'))
RES=int(A[4]); bg=bgn.inputs; RD=2.5
st=stone('cst','7f8078',.72,.3); cs=carved('ccs','a7a192',.2); pav=stone('cpv','6f6f66',.9,.2); dark=mat('dk','1d1b18',.5,.8,bump=7); oak2=wood('oak2','5b4029')
W=[(-13,-5),(13,-5),(13,6),(-13,6)]; prism(st,W,[circ(RD+.32)[::-1]],0,1.0,.01)
# 丸窓のまわり。迫石、金の組みひも、四方の三つの渦
P=lambda q,rr:(rr*cos(q),rr*sin(q)); K=32
for i in range(K):
    a0,a1=2*pi*i/K+.007,2*pi*(i+1)/K-.007; prism(cs,[P(a0,RD+.24),P((a0+a1)/2,RD+.24),P(a1,RD+.24),P(a1,RD+.86),P((a0+a1)/2,RD+.86),P(a0,RD+.86)],[],-.14,.4,.025)
def ringp(m,a,b,y0,y1): prism(m,circ(a,128),[circ(b,128)[::-1]],y0,y1,.012)
ringp(gold,RD+.3,RD+.24,-.2,0); ringp(gold,RD+.82,RD+.77,-.2,0)
for j in range(3):
    n=1440; tube(gold,[((RD+.535+.15*sin(24*t+2*pi*j/3))*cos(t),-.2-.045*cos(2*(24*t+2*pi*j/3)),(RD+.535+.15*sin(24*t+2*pi*j/3))*sin(t)) for t in[2*pi*i/n for i in range(n)]],.042,True)
# 乳白ガラス
g=mat('glass','e6dcc0',.6,0,'ffd9a0',1.0); nt=g.node_tree; b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); tc=nt.nodes.new('ShaderNodeTexCoord'); vl=nt.nodes.new('ShaderNodeVectorMath'); vl.operation='DISTANCE'; vl.inputs[1].default_value=(.4,0,.8); nt.links.new(tc.outputs['Object'],vl.inputs[0]); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=3.6; mr.inputs[3].default_value=1.35; mr.inputs[4].default_value=.42; nt.links.new(vl.outputs['Value'],mr.inputs[0]); nt.links.new(mr.outputs[0],b.inputs['Emission Strength'])
n=96; obj('gl',[(0,.34,0)]+[(RD*1.05*cos(2*pi*i/n),.34,RD*1.05*sin(2*pi*i/n)) for i in range(n)],[(0,1+i,1+(i+1)%n) for i in range(n)],g)
for a_,b_,y0,y1 in((RD+.26,RD-.06,.05,.3),(RD-.13,RD-.16,.2,.3),(RD*.6,RD*.6-.035,.2,.3),(.36,.29,.2,.3)): ringp(dark,a_,b_,y0,y1)
for i in range(60):
    a=2*pi*i/60; big=i%5==0; q,u=(RD-.05,RD-.3 if big else RD-.17); t=.04 if big else .015; d=(cos(a),sin(a)); p=(-sin(a),cos(a)); prism(dark,[(q*d[0]-t*p[0],q*d[1]-t*p[1]),(q*d[0]+t*p[0],q*d[1]+t*p[1]),(u*d[0]+t*p[0],u*d[1]+t*p[1]),(u*d[0]-t*p[0],u*d[1]-t*p[1])],[],.2,.3,.003)
# 内側の輪の中は、三つの渦の透かし
for k in range(3):
    a=pi/2+2*pi*k/3; cx,cz=.72*cos(a),.72*sin(a)
    for s in(0,pi): tube(dark,[(cx+.6*(1-t*.93)*cos(a+pi+s+t*3.2*pi),.24,cz+.6*(1-t*.93)*sin(a+pi+s+t*3.2*pi)) for t in[i/70 for i in range(71)]],.022)
f=bpy.data.fonts.load(A[5])
for i,s in enumerate('XII I II III IV V VI VII VIII IX X XI'.split()):
    a=pi/2-2*pi*i/12; cu=bpy.data.curves.new('t','FONT'); cu.body=s; cu.font=f; cu.size=.46; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.03; cu.offset=.004; cu.materials.append(dark); o=bpy.data.objects.new('t',cu); q=RD*.755; o.location=(q*cos(a),.24,q*sin(a)); o.rotation_euler=(pi/2,0,0); o.scale=(.8 if len(s)>2 else 1,1,1); sc.collection.objects.link(o)
# 梁、柱、壁の彫り帯
box(oak2,-13,13,-1.5,-1.1,3.55,3.97)
for x in(-3.95,3.57,-8.9,8.5): box(oak2,x,x+.38,-1.5,-1.12,-5,6)
for s in(-1,1): plait(gold,min(s*4.6,s*8.3),max(s*4.6,s*8.3),-2.55,-2.2,20,2,.03,-.06); box(cs,min(s*4.5,s*8.4),max(s*4.5,s*8.4),-.05,.2,-2.68,-2.07,.03)
box(cs,-13,13,-.2,.3,-3.6,-3.2,.04)
y=-7
while y<0:
    u=-13-R.random()
    while u<13: q=R.uniform(.8,1.6); box(pav,u+.02,u+q-.02,y+.02,y+.86,-3.9,-3.5-R.uniform(0,.03),.04); u+=q
    y+=.88
# 重り、鎖、軸
for x,z,l in((-3.2,-1.2,1.3),(-2.92,-2.0,1.0)): rod(dark,(x,-.9,z),(x,-.9,3.6),.018); lathe(brz,[(0,.02),(.13,.0),(.14,-.02),(.14,-l),(.12,-l-.03),(0,-l-.03)]).location=(x,-.9,z)
rod(dark,(-3.6,-.55,3.05),(3.5,-.55,3.05),.045)
# 旗。深い緑に金の三つの渦
fl=mat('flg','1f4a42',.85,0,bump=20)
for X in(-6.45,6.45):
    n=22; V=[]
    for j in range(n+1):
        for i in range(n+1): u=i/n*2-1; t=j/n; V.append((X+u*.72,-.35-.05*sin(u*5+1)-.04*sin(t*5),2.7-3.3*t-(.4*(1-abs(u)) if j==n else 0)))
    obj('fl',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],fl,True); rod(gold,(X-.85,-.38,2.74),(X+.85,-.38,2.74),.05); spiral3(gold,X,-.5,1.3,.5,.036)
    for u in(-1,1): tube(gold,[(X+u*.67,-.42-.05*sin(u*4.6+1)-.04*sin(t*5),2.7-3.3*t) for t in[i/14 for i in range(15)]],.022)
# 灯り
for x in(-3.76,3.76,-8.7,8.7):
    lath(winl,[(0,0),(.1,0),(.1,.3),(0,.3)],x,-1.85,-1.4,6); lath(dark,[(.16,0),(.16,.04),(0,.04)],x,-1.85,-1.46,6); lath(dark,[(.19,0),(.09,.15),(.03,.2),(0,.26)],x,-1.85,-1.09,6); [rod(dark,(x+.12*cos(a),-1.85+.12*sin(a),-1.44),(x+.12*cos(a),-1.85+.12*sin(a),-1.08),.013) for a in[pi/3*i for i in range(6)]]; point((x,-2.15,-1.2),70,(1,.6,.28),.1)
area((0,0,0),(0,-6,-1.5),4.2,4.2,240,(1,.8,.5)); area((-4,-7,6),(-1,0,0),8,3,1150,(.42,.72,.78)); area((5,-7,4),(2,0,0),6,3,700,(.45,.7,.75)); area((2,-6,-2.6),(0,0,1.5),14,2,330,(1,.66,.4))
bg[0].default_value=(.24,.4,.44,1); bg[1].default_value=.16; cam.lens=50; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; r.resolution_y=RES; r.resolution_x=int(RES*2.6); co.location=(0,-11.2,0); co.rotation_euler=(pi/2,0,0); sc.view_settings.exposure=.1
r.filepath=f'{OUT}/{WHAT}.png'; bpy.ops.render.render(write_still=True)
