# 住人、顔、主人公、お店の梟の絵を1枚ずつにまとめる。 python3 sheets.py 元の絵のフォルダ town
# 元: m/{住人}_{n,b,h,s}.webp（64×96）、p/{住人}_{n,h,s}.webp（96×164）、m/{主人公}.webp（66×92。human は古い gd_spr の g00）、owl/sh_{n,b,h,q,t}.webp（town/ の sh_* を 115×99 の粒にしたもの）
import sys
from PIL import Image
S,T=sys.argv[1]+'/',sys.argv[2]+'/';C=['lin','guran','brok','fin','rua','ku','mara'];I=lambda f:Image.open(S+f).convert('RGBA')
def sheet(name,size,L):
    o=Image.new('RGBA',size)
    for i,x,y in L:o.paste(i,(x,y))
    o.save(T+name+'.webp',lossless=True,method=6)
sheet('rs_all',(448,384),[(I(f'm/{c}_{f}.webp'),i*64,j*96) for i,c in enumerate(C) for j,f in enumerate('nbhs')])
sheet('rs_face',(336,144),[(I(f'p/{c}_{f}.webp').crop((26,21,74,69)),i*48,j*48) for i,c in enumerate(C) for j,f in enumerate('nhs')])
sheet('rs_hero',(264,92),[(I(f'm/{n}.webp'),i*66,0) for i,n in enumerate(('deer','squirrel','wolf','human'))])
sheet('rs_owl',(575,99),[(I(f'owl/sh_{k}.webp').resize((115,99),0),j*115,0) for j,k in enumerate('nbhqt')])
