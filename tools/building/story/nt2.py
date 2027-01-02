"""終章の手紙の、いちばん下の段だけを、字のない紙にする（v171 から）。python nt2.py → town/st_nt1.webp から town/st_nt2.webp
字（「あした」）は index.html の rinHand が重ねる。外の素材は使わない"""
import os,numpy as np; from PIL import Image,ImageFilter; from scipy.ndimage import gaussian_filter
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','town'); i=Image.open(T+'/st_nt1.webp').convert('RGBA'); w,h=i.size
a=np.asarray(i).astype(float); al=a[...,3]>200; ys=np.where(al.any(1))[0]; t,b=ys[0],ys[-1]; c=int(t+(b-t)*.665)
s=a[...,:3].max(-1)-a[...,:3].min(-1); k=((s>19)|(a[...,:3].mean(-1)<150))&al; k=np.asarray(Image.fromarray((k*255).astype('uint8')).filter(ImageFilter.MaxFilter(17)))>0
k|=~al; o=a.copy()
# 字の所は、まわりの紙の明るさをならした色に、字のない所の紙の目を重ねる
B=lambda z:gaussian_filter(z,14)
W=B((~k).astype(float))+1e-6; L=np.dstack([B(a[...,n]*~k)/W for n in range(3)]); D=a[...,:3]-L; X0=np.where(al[c+20])[0][0]+8
for y in range(c,b-10):
    m=np.where(k[y]&al[y])[0]; 
    if len(m): o[y,m,:3]=L[y,m]+D[y][X0+(m*7+y*13+(m//9)*17)%60]
xs=np.where(al[c:].any(0))[0]; p=Image.fromarray(o.clip(0,255).astype('uint8'),'RGBA').crop((xs[0],c,xs[-1]+1,b+1)); p=p.resize((800,round(800*p.height/p.width)),Image.LANCZOS)
p.save(T+'/st_nt2.webp',quality=86,alpha_quality=90,method=6); print(p.size)
