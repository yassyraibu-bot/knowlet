"""光のにじみ、上下のぼかし、色の仕上げ"""
import sys,numpy as np
O='out3'
from PIL import Image,ImageFilter
G=dict(a=(1.1,.9,(1.06,1,.92)),b=(1.12,1.1,(.98,1,1.06)),c=(1.14,1.0,(1,1,1)),h=(1.14,1.0,(1,1,1)),d=(1.06,.5,(1,1,1.02)))
for k in sys.argv[1:]:
    im=Image.open(f'{O}/{k}raw.png').convert('RGB'); w,h=im.size; a=np.asarray(im).astype(float)/255; ct,bl,tint=G[k]
    lum=a.max(-1,keepdims=True); hi=Image.fromarray((a*np.clip((lum-.62)/.38,0,1)*255).astype('uint8'))
    for r,s in((w/70,.55),(w/18,.6)): a=1-(1-a)*(1-np.asarray(hi.filter(ImageFilter.GaussianBlur(r))).astype(float)/255*s*bl)
    b=np.asarray(Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(w/170))).astype(float)/255; y=np.linspace(0,1,h)[:,None,None]; m=np.clip((.27-y)/.2,0,1)+np.clip((y-.66)/.2,0,1); a=a*(1-m)+b*m
    a=np.clip(((a-.45)*ct+.45)*np.array(tint),0,1); Image.fromarray((a*255).astype('uint8')).resize((900,1500),Image.LANCZOS).save(f'{O}/{k}bg.webp',quality=86,method=6)
