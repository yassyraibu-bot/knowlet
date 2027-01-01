# 主人公の姿ごとのドット絵を、同じ並びの4枚にまとめる。位置は1つ(GD_SP)で足りる。 python3 pack5.py 古いgd_spr.webp index.html 出力先
import json,re,sys
from PIL import Image
old=Image.open(sys.argv[1]).convert('RGBA');GS=json.loads('{'+re.search(r'GD_SP=\{(.*?)\};',open(sys.argv[2]).read())[1]+'}');B='/home/user/bt/'
WHO=('deer','squirrel','wolf','human');HERO=[k for k in GS if re.match(r'[hg]\d\d$',k)];NPC=('guide0','guide1','smith0','smith1','herb0','herb1')
def get(w,k):
    """(絵, 足もとの中央からのずれ)"""
    f=f'{B}out5/{w}_{k}.png' if k in HERO and w!='human' else f'{B}out4/{k}.png' if k in NPC else None
    if f: i=Image.open(f).convert('RGBA');b=i.getbbox();assert b[0]>0 and b[1]>0 and b[2]<i.width,(w,k,b,i.size);return i.crop(b),b[0]-i.width//2,b[1]-i.height
    x,y,a,c,dx,dy=GS[k];return old.crop((x,y,x+a,y+c)),dx,dy
A={w:{k:get(w,k) for k in GS} for w in WHO};BOX={}
for k in GS:
    L=[A[w][k] for w in WHO];x0=min(d for _,d,_ in L);y0=min(e for _,_,e in L);BOX[k]=(x0,y0,max(d+i.width for i,d,_ in L)-x0,max(e+i.height for i,_,e in L)-y0)
J={};x=y=rh=0
for k in sorted(GS,key=lambda k:-BOX[k][3]):
    dx,dy,w,h=BOX[k]
    if x+w+1>1100:x=0;y+=rh+1;rh=0
    J[k]=[x,y,w,h,dx,dy];x+=w+1;rh=max(rh,h)
J={k:J[k] for k in GS}
for w in WHO:
    S=Image.new('RGBA',(1100,y+rh))
    for k,(i,dx,dy) in A[w].items(): S.paste(i,(J[k][0]+dx-J[k][4],J[k][1]+dy-J[k][5]))
    S.save(f'{sys.argv[3]}/gd_spr_{w}.webp',lossless=True,method=6)
print(y+rh);json.dump(J,open('/tmp/w/sp.json','w'),separators=(',',':'))
S.size
