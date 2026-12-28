"""glass.py の画像を、アプリに入れる大きさの WebP にする。使い方: python glass_post.py 元 出力先"""
import sys,os
import numpy as np
from PIL import Image
S,O=sys.argv[1:3];os.makedirs(O,exist_ok=True)
T={1:(168,205,236),2:(0,165,220),3:(118,54,240),4:(228,14,66),5:(250,160,0)}
for l in range(1,6):
    for c in (1,2,3):
        a=np.asarray(Image.open(f'{S}/{l}_{c}.png').convert('RGBA')).astype(np.float32);t=np.array(T[l],np.float32)
        al=a[...,3:]/255;rgb=(a[...,:3]*al+t*.6*(1-al))*1.3;lum=np.clip(rgb.mean(-1,keepdims=True)/255,0,1);m=(1-lum)**1.6*.85;rgb=rgb*(1-m)+t*(.45+.95*lum)*m
        Image.fromarray(np.clip(rgb,0,255).astype(np.uint8)).resize((220,220),3).save(f'{O}/W{l}{c}.webp',quality=78,method=6)
