"""晦の戦いの絵6枚（待つ2、力をためる、襲う、ひるむ、ひざをつく）。python tsugo6.py 出力先 → gd_tsugo.webp と、index.html の GD_TS に入れる位置"""
import json
from tsugo import *
W,H_=190,172
POSE=[(0,0,0,1,1),(-.06,0,0,1,1),(.1,1,-5,1,1.03),(0,1,15,1.05,.97),(-.04,0,-9,1,.97),(-.1,0,-4,1.12,.7)]
def bend(l,sx,sz):
    L=Matrix.Rotation(rd(l),3,'Y')@Matrix.Diagonal((sx,1,sz))
    for o in list(bpy.data.objects):
        if o.type!='MESH': continue
        for v in o.data.vertices: p=o.matrix_world@v.co; v.co=L@p
        o.matrix_world=Matrix.Identity(4)
L=[]
for b,arm,l,sx,sz in POSE:
    R.seed(7); reset(); tsugo(b,arm); bpy.context.view_layer.update(); bend(-l,sx,sz); lights(2.9,3.4,(1,.9,.8),(.55,.65,1)); L.append(shoot('t6',W,H_,31,2.5))
finish(L,[f'z{i}' for i in range(6)],44)
im=[Image.open(os.path.join(spr.OUT,f'z{i}.png')) for i in range(6)]; base=im[0].getbbox()[3]; J={}; x=0; C=[]
for i,a in enumerate(im):
    b=a.getbbox(); assert b[0]>0 and b[1]>0 and b[2]<W,(i,b); c=a.crop(b); J[f'z{i}']=[x,0,c.width,c.height,b[0]-W//2,b[1]-base-11]; C.append((c,x)); x+=c.width+1
S=Image.new('RGBA',(x,max(c.height for c,_ in C)))
for c,a in C: S.paste(c,(a,0))
S.save(os.path.join(spr.OUT,'gd_tsugo.webp'),lossless=True,method=6); S.save(os.path.join(spr.OUT,'gd_tsugo.png')); print(S.size,json.dumps(J,separators=(',',':')))
