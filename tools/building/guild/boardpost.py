"""依頼板と依頼書の仕上げ。python3 boardpost.py 元.png 出力.webp"""
import sys,numpy as np
from PIL import Image,ImageFilter
im=Image.open(sys.argv[1]);al=im.getchannel('A') if im.mode=='RGBA' else None;im=im.convert('RGB');w,h=im.size;a=np.asarray(im).astype(float)/255;l=a.max(-1,keepdims=True)
if al is None:
    hi=Image.fromarray((a*np.clip((l-.82)/.18,0,1)*255).astype('uint8'))
    for r,s in((w/70,.45),(w/20,.4)):a=1-(1-a)*(1-np.asarray(hi.filter(ImageFilter.GaussianBlur(r))).astype(float)/255*s)
g=a.mean(-1,keepdims=True);a=g+(a-g)*1.2;im=Image.fromarray((np.clip((a-.5)*1.08+.5,0,1)*255).astype('uint8'))
if al is not None:im.putalpha(al);im=im.crop(im.getbbox())
im.save(sys.argv[2],quality=88,method=6)
