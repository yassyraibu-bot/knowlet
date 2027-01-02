"""gwall.py の絵を仕上げる。遠くのかすみ、水ぎわの泡と映り込みを足す。python gwallpost.py 出力先"""
import sys,os,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
O=sys.argv[1]; D='/tmp/w/bt/hd/'; W,H=1200,600; a=np.asarray(Image.open(D+'gwallraw.png').convert('RGBA').resize((W,H),Image.LANCZOS))/255.
c,m=a[...,:3].copy(),a[...,3].copy(); Y=np.arange(H)[:,None]; X=np.arange(W)
base=np.array([np.nonzero(m[:,x]>.5)[0].max() if (m[:,x]>.5).any() else 0 for x in range(W)]); base=base.astype(int); base=np.maximum(base,np.array([np.median(base[max(0,x-9):x+10]) for x in X])).astype(int) # 水ぎわ
g=c.mean(-1,keepdims=True); c=g+(c-g)*1.06; hz=np.array([.74,.84,.93]); c=c*.84+hz*.16; lo=np.clip(1-(base[None]-Y)/26.,0,1)[...,None]; c=c*(1-.28*lo)+np.array([.30,.62,.70])*.28*lo
r=np.zeros((H,W,4)); rng=np.random.default_rng(4); wob=(G(rng.normal(size=(H,)),1.2)*5)
for x in X: # 映り込み
    b=base[x]; n=min(70,H-b-1); k=np.arange(1,n); u=np.clip((x+wob[b+k]).astype(int),0,W-1); s=np.clip(b-(k*1.5).astype(int),0,H-1); r[b+k,x,:3]=c[s,u]*np.array([.55,.78,.86]); r[b+k,x,3]=m[s,u]*.42*(1-k/n)**1.3
foam=np.exp(-((Y-base[None]-1-1.2*np.sin(X/17.)[None])/1.6)**2)*.85*(base[None]>0)
ra=r[...,3]*(1-m); al=m+ra; col=(c*m[...,None]+r[...,:3]*ra[...,None])/np.maximum(al,1e-6)[...,None]; col=col*(1-foam[...,None])+foam[...,None]; al=np.maximum(al,foam)
y0=int(np.nonzero(al.max(1)>.02)[0].min())//6*6; y1=int((base.max()+72)//6*6+6); o=(np.dstack([col,al])[y0:y1].clip(0,1)*255).astype('uint8'); Image.fromarray(o,'RGBA').save(O+'/gwall.webp',quality=84,method=6)
l=np.asarray(Image.open(D+'gwallLraw.png').convert('RGB').resize((W,H)))/255.; l=l+G(l,(5,5,0))*1.5+G(l,(16,16,0))*1.6; Image.fromarray((l[y0:y1].clip(0,1)*255).astype('uint8')).resize((600,(y1-y0)//2)).save(O+'/gwallL.webp',quality=80,method=6)
print('水平線は上から',300-y0,'大きさ',W,y1-y0,'水ぎわ',base.min()-300,base.max()-300)
