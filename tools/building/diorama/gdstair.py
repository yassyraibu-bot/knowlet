"""街に置く、冒険者ギルドへ下りる石段（v163 から）。空き地の絵（town/lot.webp）の上に重ねる。末尾に L を付けた、明かりだけの絵も出す。
python gdstair.py 空き地の絵 出力する絵 [回数]   hd.py と同じ部品（../guild/bg.py）を使い、外の素材は使わない。PYTHONPATH=../guild で動かす"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
LOT,OUTW,N=sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 40; sys.argv=sys.argv[:1]
import bg; from bg import *
import numpy as np
from PIL import Image,ImageFilter
T=lambda a,n,sc=1.5,r=.9:tmat(a,n,sc,rough=r)
reset(); W,H,UP=960,626,48; S=10.0
st=T(noisy(['a8a294','b8b2a2','948e82','c4bdac'],64,64,cl=3),'s',1.2); dk=T(noisy(['6a655c','7a7468','5a564e','868072'],64,64,cl=3),'dk',1.1); wd=T(noisy(['6a4a2e','7a5836','5a3e26'],64,64,cl=2),'w',1.4)
B=lambda m,c,d,r=(0,0,0): rock(m,c,d,int(abs(c[0]*31+c[1]*17+c[2]*7)*9)+1,r,.05,2)
# 奥（-x）へ下りる石段。手前は地面の板（透明に抜く）で隠す
X0,X1,Y1=-2.5,2.3,1.25; n=9; dx=(X1-X0)/n
for i in range(n): B(st if i<5 else dk,(X1-dx*(i+.5),0,-.17*(i+1)-.6),(dx*1.02,Y1*2,1.2))
for k in range(3):
    for i in range(6): B(dk,(X0+.4+i*.82,Y1+.2,-.35-.62*k),(.8,.42,.6))
    for i in range(3): B(dk,(X0-.2,-.84+i*.84,-.35-.62*k),(.42,.82,.6))
h=bpy.data.materials.new('h'); h.use_nodes=True; N_=h.node_tree.nodes; N_.clear(); o_=N_.new('ShaderNodeOutputMaterial'); q_=N_.new('ShaderNodeHoldout'); h.node_tree.links.new(q_.outputs[0],o_.inputs[0])
for a,b,c,e in((-9,9,Y1,9),(-9,9,-9,-Y1),(-9,X0,-Y1,Y1),(X1,9,-Y1,Y1)): add([Vector((a,c,0)),Vector((b,c,0)),Vector((b,e,0)),Vector((a,e,0))],[(0,1,2,3)],h,False)
# ふちの石と、奥の門
for i in range(6):
    for y in(-Y1-.24,Y1+.24): B(st,(X0+.42+i*.82,y,.16),(.8,.5,.5+.12*(i%2)))
for y in(-1.3,1.3):
    for k in range(4): B(st,(X0-.35,y,.3+k*.56),(.8,.78,.56))
for i in range(5): B(st,(X0-.35,-1.44+i*.72,2.64+.16*(2-abs(i-2))),(.86,.72,.6))
ell(mat('3a2a1c'),(X0+.1,0,2.79),(.06,.34,.34)); ell(mat('d8a848',.5,.3),(X0+.15,0,2.79),(.05,.2,.2))
for y in(-1.95,1.95):
    tube(wd,[(X1+.2,y,0),(X1+.2,y,1.5)],[.1,.08],10); ell(mat('ffcf70',5,.3),(X1+.2,y,1.68),(.2,.2,.26)); ell(mat('4a3826'),(X1+.2,y,1.96),(.26,.26,.07))
ell(mat('ffb04a',6,.3),(X0+.5,.95,-.45),(.14,.14,.24))
M=tmat(tuft(['8a9a50','a4b060','6f8444','c0c47a']),'t',alpha=True,proj='UV')
for i in range(34):
    a=rng.uniform(0,2*pi); r=rng.uniform(2.6,4.4); x,y=r*cos(a),r*sin(a)*.8
    if abs(x)+abs(y)<6 and not(X0-.9<x<X1+.5 and abs(y)<1.75) and not x>2.6: card(M,(x,y,0),.9,.75,-pi/4+rng.uniform(-.4,.4))
def lamp(e):
    for c,w,z in(((X1+.2,-1.95,1.7),26,.3),((X1+.2,1.95,1.7),26,.3),((X0+.9,.6,-.3),40,.2)): area(c,w*e,z,(0,0,-1),(1,.66,.3),'POINT')
lamp(1)
import bpy
# 街の建物と同じ角度（奥行きの縮み .643）から、遠近なしで見る
import bpy
el=math.asin(.643); d=Vector((cos(el)*.7071,-cos(el)*.7071,math.sin(el)))
d=Vector((0,-cos(el),math.sin(el))); rt=Matrix.Rotation(pi/4,4,'Z')
d=rt@d; s=bpy.context.scene; c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=S*2**.5; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o)
o.location=d*40; o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); s.camera=o
sun((-.2,.75,-1),3.4,(1,.94,.82),.05); s.world=s.world or bpy.data.worlds.new('w'); s.world.use_nodes=True; b=s.world.node_tree.nodes.get('Background'); b.inputs[0].default_value=(.72,.82,1,1); b.inputs[1].default_value=.75
s.render.engine='CYCLES'; s.render.film_transparent=True; s.render.resolution_x=W; s.render.resolution_y=H+2*UP; s.cycles.samples=N; s.cycles.use_denoising=True; s.cycles.transparent_max_bounces=24; s.view_settings.view_transform='Standard'
s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.render.filepath=OUTW+'.png'; bpy.ops.render.render(write_still=True)
i=Image.open(OUTW+'.png').convert('RGBA'); L=Image.open(LOT).convert('RGBA').resize((W,H),Image.LANCZOS); cy=round(H*.507-H/2)-UP; q=Image.new('RGBA',(W,H)); q.paste(i,(0,cy))
sh=Image.new('RGBA',(W,H),(30,34,20,0)); L=L.crop((0,-UP,W,H)); sh=sh.crop((0,-UP,W,H)); q=i.crop((0,-cy-UP,W,H-cy)); sh.putalpha(q.getchannel('A').filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.28))); L.alpha_composite(sh); L.alpha_composite(q); L=L.resize((640,round(640*(H+UP)/W)),Image.LANCZOS); L.save(OUTW,quality=86,method=6); print(L.size); 
# 明かりだけの絵
for l in list(bpy.data.lights):
    if l.type=='SUN': l.energy=0
b.inputs[1].default_value=0; s.render.film_transparent=False; bpy.ops.render.render(write_still=True)
i=Image.open(OUTW+'.png').convert('RGB'); q=i.crop((0,-cy-UP,W,H-cy)); q.resize((320,round(320*(H+UP)/W)),Image.LANCZOS).save(OUTW.replace('.webp','L.webp'),quality=80,method=6); os.remove(OUTW+'.png')
