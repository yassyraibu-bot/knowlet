"""npc.py の絵をまとめる。 python3 npcpack.py 元の絵のフォルダ town → rs_act2.webp（名所の7人と遊技場の台守り）と gd_npc.webp（ギルドの3人）。横に12枚、縦に1人ずつ。表示される [幅,高さ,足もとの横,足もとの縦] を index.html の NPC_BOX に入れる"""
import sys
from PIL import Image
S,T=sys.argv[1:3]
for name,C,foot in(('rs_act2',['lin','guran','brok','fin','rua','ku','mara','nev'],4.8),('gd_npc',['guide','smith','herb'],0)):
    I=[[Image.open(f'{S}/{c}_{i}.png').convert('RGBA') for i in range(12)] for c in C];B=[i.getbbox() for r in I for i in r];x0,y0=min(b[0] for b in B),min(b[1] for b in B);x1,y1=max(b[2] for b in B),max(b[3] for b in B);w,h=x1-x0,y1-y0;n=I[0][0];assert x0>0 and y0>0 and x1<n.width,(name,x0,y0,x1)
    o=Image.new('RGBA',(w*12,h*len(C)))
    for j,r in enumerate(I):
        for i,m in enumerate(r):o.paste(m.crop((x0,y0,x1,y1)),(i*w,j*h))
    o.save(f'{T}/{name}.webp',lossless=True,method=6);print(name,[w,h,n.width//2-x0,round(n.height-foot-y0,1)],o.size)
