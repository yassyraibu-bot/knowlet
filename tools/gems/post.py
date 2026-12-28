"""描いた宝石の暗い面へ石の色を少し足し、大きさの違う WebP にする。L=大きな塔、S=問題の横の小さな塔
使い方: python post.py render.pyの出力先 出力先"""
import sys,os
import numpy as np
from PIL import Image
big,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True)
TINT={1:(150,196,232),2:(0,150,205),3:(104,44,224),4:(214,10,62),5:(240,150,0)}
def mk(src,w,lift,flat,q,dst):
    im=Image.open(src).convert('RGBA'); a=np.asarray(im).astype(np.float32); l=int(os.path.basename(src)[0])
    rgb=a[...,:3]; t=np.array(TINT[l],np.float32); lum=rgb.mean(-1,keepdims=True)/255
    m=(1-lum)**2*lift*1.5; rgb=rgb*(1-m)+t*(.38+.9*lum)*m
    if flat: rgb=rgb*(1-flat)+flat*(t*.55+255*.45*lum)   # 小さいときは細かな明暗を弱め、石の色を前に出す
    a[...,:3]=np.clip(rgb,0,255); im=Image.fromarray(a.astype(np.uint8)).resize((w,round(w*im.height/im.width)),3); im.save(dst,quality=q,method=6)
n=0
for l in range(1,6):
    for c in (1,2,3):
        for k,s,w,li,fl,q in (('L',big,408,.42,0,80),('S',big,188,.55,.18,80)):
            p=f'{out}/{k}{l}{c}.webp'; mk(f'{s}/{l}_{c}.png',w,li,fl,q,p); n+=os.path.getsize(p)
print('合計',n)
