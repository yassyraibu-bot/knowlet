# 新しい敵(6枚ずつ)と品を1枚にまとめる。 python3 pack.py 出力先 → 位置(GD_SP に足す分)を表示
import sys,json
from PIL import Image
P='/home/user/gq/out/';L=[]
for c,k in zip('mskto',('moss','shroom','knight','ent','dragon')):
    base=Image.open(f'{P}p/{k}0.png').getbbox()[3]
    for i in range(6):
        im=Image.open(f'{P}p/{k}{i}.png');b=im.getbbox();assert b[0]>0 and b[1]>0 and b[2]<im.width,(k,i,b);L.append((c+str(i),im.crop(b),b[0]-im.width//2,b[1]-base-11))
for n in('moss','cloak','clover','spore','staff','lampc','thorn','sword4','crown','resin','shield3','tear','scale','armor5','sword5'):
    im=Image.open(f'{P}i_{n}.png');b=im.getbbox();L.append(('i_'+n,im.crop(b),b[0]-18,b[1]-36))
L.sort(key=lambda q:-q[1].height);J={};x=y=rh=0;W=1100;pos=[]
for n,im,dx,dy in L:
    if x+im.width+1>W:x=0;y+=rh+1;rh=0
    pos.append((im,x,y));J[n]=[x,y,im.width,im.height,dx,dy];x+=im.width+1;rh=max(rh,im.height)
S=Image.new('RGBA',(W,y+rh))
for im,a,b in pos:S.paste(im,(a,b))
S.save(sys.argv[1]+'/gd_more.webp',lossless=True,method=6);json.dump(dict(sorted(J.items())),open('/tmp/w/more.json','w'),separators=(',',':'));print(S.size)
