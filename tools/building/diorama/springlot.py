"""街の1日の側に置く、はじまりの泉。空き地の絵（town/lot.webp）の上に、石で囲った泉と砂地を描いて重ねる。
python springlot.py 空き地の絵 出力する絵 [回数]   hd.py と同じ部品（../guild/bg.py）を使い、外の素材は使わない"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
LOT,OUTW,N=sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 40; sys.argv=sys.argv[:1]
import bg; from bg import *
import numpy as np
from PIL import Image,ImageFilter
T=lambda a,n,sc=1.5,r=.9:tmat(a,n,sc,rough=r)
reset(); W,H=960,626; S=10.0
st=T(noisy(['a8a294','b8b2a2','948e82','c4bdac'],64,64,cl=3),'s',1.2); wt=T(noisy(['4fb4cc','62c0d4','3c9cba','7fd4dc'],64,64,cl=3),'w',1.2,.08); sd=T(noisy(['d6c49c','e0cea8','c8b48a','d2be96'],64,64),'sd',1.6)
n=72; P=[(3.55+.35*sin(i*2*pi/n*3+1)+.22*sin(i*2*pi/n*7),i*2*pi/n) for i in range(n)]; add([Vector((r*cos(a),r*sin(a),.02)) for r,a in P],[tuple(range(n))],sd,False)
tube(wt,[(0,0,.03),(0,0,.34)],[2.2,2.2],48); ell(mat('e8feff',.9,.1),(0,0,.36),(.62,.62,.05)); tube(mat('eafcff',.9,.1),[(0,0,.35),(0,0,.95)],[.16,.05],10)
for r in(1.05,1.6): tube(mat('c8f2f6',.35,.1),[(r*cos(a),r*sin(a),.35) for a in[i*pi/24 for i in range(49)]],.025,5)
for i in range(17): a=i*2*pi/17; rock(st,(2.42*cos(a),2.42*sin(a),.25),(.92,.74,.62+.22*((i*7)%3)),i+3,(0,0,a),.14,3)
rock(st,(-2.6,2.6,.9),(.5,1.2,2.2),41,(0,0,-.78),.08,4)
for i in range(4): x,y=3.0+.34*i,-3.0-.34*i; k=1 if i%2 else -1; ell(mat('7a6a4e'),(x+.13*k,y+.13*k,.03),(.1,.16,.012))
M=tmat(tuft(['8a9a50','a4b060','6f8444','c0c47a']),'t',alpha=True,proj='UV'); R=tmat(tuft(['b8a860','d0bc78','988c4c']),'r',alpha=True,proj='UV')
for i in range(30):
    a=rng.uniform(0,2*pi); r=rng.uniform(3.2,4.2); x,y=r*cos(a),r*sin(a)
    if abs(x)+abs(y)<6.2 and not(x>0 and y<0): card(R if i%4==0 else M,(x,y,0),.9 if i%4 else .9,.75 if i%4 else 1.4,-pi/4+rng.uniform(-.4,.4))
# 街の建物と同じ角度（奥行きの縮み .643）から、遠近なしで見る
import bpy
el=math.asin(.643); d=Vector((cos(el)*.7071,-cos(el)*.7071,math.sin(el)))
d=Vector((0,-cos(el),math.sin(el))); rt=Matrix.Rotation(pi/4,4,'Z')
d=rt@d; s=bpy.context.scene; c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=S*2**.5; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o)
o.location=d*40; o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); s.camera=o
sun((-.2,.75,-1),3.4,(1,.94,.82),.05); s.world=s.world or bpy.data.worlds.new('w'); s.world.use_nodes=True; b=s.world.node_tree.nodes.get('Background'); b.inputs[0].default_value=(.72,.82,1,1); b.inputs[1].default_value=.75
s.render.engine='CYCLES'; s.render.film_transparent=True; s.render.resolution_x=W; s.render.resolution_y=H; s.cycles.samples=N; s.cycles.use_denoising=True; s.cycles.transparent_max_bounces=24; s.view_settings.view_transform='Standard'
s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.render.filepath=OUTW+'.png'; bpy.ops.render.render(write_still=True)
i=Image.open(OUTW+'.png').convert('RGBA'); L=Image.open(LOT).convert('RGBA').resize((W,H),Image.LANCZOS); cy=round(H*.507-H/2); q=Image.new('RGBA',(W,H)); q.paste(i,(0,cy))
sh=Image.new('RGBA',(W,H),(30,34,20,0)); sh.putalpha(q.getchannel('A').filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.28))); L.alpha_composite(sh); L.alpha_composite(q); L=L.resize((640,round(640*H/W)),Image.LANCZOS); L.save(OUTW,quality=86,method=6); print(L.size); os.remove(OUTW+'.png')
