"""灯台の島の海の縁の線を切り落として、背景の海になじませる。使い方: python soft_m7.py town の場所"""
import sys,re,numpy as np
from PIL import Image
T=sys.argv[1]; m=re.search(r'"?m7"?:\[([\d.]+),([\d.]+)\]',open(T+'/../index.html',encoding='utf8').read()); base=float(m[2])
i=Image.open(T+'/m7.webp').convert('RGBA'); a=np.asarray(i).copy(); h,w=a.shape[:2]; y,x=np.mgrid[0:h,0:w]; cy=base*h
e=1-(abs(x-w/2)/(w/2)+abs(y-cy)/(w/2*.643)); k=np.clip((e-.022)/.008,0,1)
k=np.where((y<cy)&(abs(x-w/2)<w*.2),1,k); a[...,3]=(a[...,3]*k).astype(np.uint8); Image.fromarray(a).save(T+'/m7.webp',quality=82,method=6,alpha_quality=90); print('m7',i.size,base)
