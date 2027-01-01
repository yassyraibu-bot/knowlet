"""walk.py の絵を、姿ごとに1枚（64×92 が横11、縦8）にまとめる。 python3 walkpack.py 元の絵のフォルダ town。index.html の WK_FOOT の値を表示する"""
import sys
from PIL import Image
S,T=sys.argv[1:3];G="n1 n3 n5 n7 v1 v7 V1 V7 u3 u4 u5 t0 t1 t7 r3 r4 r5 c3 c5 L0 R0 b0 B0 a0".split()
K=[f'w{d}{i}' for d in range(8) for i in range(6)]+[f's{d}{i}' for d in range(8) for i in(0,1)]+G;W,H=64,92;WHO=('deer','squirrel','wolf','human')
I={(w,k):Image.open(f'{S}/{w}_{k}.png').convert('RGBA') for w in WHO for k in K};B=[i.getbbox() for i in I.values()];n=I['deer','s00'];y1=max(b[3] for b in B);x0=n.width//2-W//2;y0=y1-H
print('範囲',min(b[0] for b in B),min(b[1] for b in B),max(b[2] for b in B),y1,'切り取り',x0,y0,x0+W,y1);assert min(b[0] for b in B)>=x0 and max(b[2] for b in B)<=x0+W and min(b[1] for b in B)>=y0
for w in WHO:
    o=Image.new('RGBA',(W*11,H*8))
    for j,k in enumerate(K):o.paste(I[w,k].crop((x0,y0,x0+W,y1)),(j%11*W,j//11*H))
    o.save(f'{T}/wk_{w}.webp',lossless=True,method=6)
# 足もと: 手前向きで立つ絵の靴の底から、靴の奥行きのぶん上
print('WK_FOOT',round((I['deer','s00'].getbbox()[3]-3-y0)/H,4))
