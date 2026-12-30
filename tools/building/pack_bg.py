"""celt_bg.py の画像を WebP にする。空は、昼の絵から夕方と夜の色を作る。
使い方: python pack_bg.py 元 出力（Pillow と numpy が必要）"""
import sys,os,json,numpy as np
from PIL import Image,ImageFilter
S,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True); tot=0
def save(i,n,q):
    global tot; i.save(f'{O}/{n}.webp',quality=q,method=6); b=os.path.getsize(f'{O}/{n}.webp'); tot+=b; print(n,i.size,round(b/1024),'KB')
for n in('bg4','bg5','bg6','bgw','bg1'):
    for s in('','L'):
        f=f'{S}/{n}{s}.png'
        if not os.path.exists(f): continue
        i=Image.open(f).convert('RGB')
        if n=='bg1': i=i.filter(ImageFilter.GaussianBlur(2.2)).resize((i.width*3//4,i.height*3//4),Image.LANCZOS)
        if s: i=i.resize((i.width//2,i.height//2),Image.LANCZOS)
        save(i,n+s,60 if s else 72)
f=f'{S}/far.png'
if os.path.exists(f):
    a=np.asarray(Image.open(f).convert('RGB'),np.float32)/255; h,w,_=a.shape; y,x=np.mgrid[0:h,0:w]; v=(y/h)[...,None]; sky=np.clip((.53-v)/.03,0,1)
    lum=a.mean(2,keepdims=True); c=lambda s:np.array([int(s[i:i+2],16)/255 for i in(0,2,4)],np.float32)
    def grad(ps): return np.stack([np.interp(v[...,0],[p for p,_ in ps],[c(k)[j] for _,k in ps]) for j in range(3)],2)
    out=lambda z,n:save(Image.fromarray((np.clip(z,0,1)*255+.5).astype(np.uint8)),n,80)
    out(a**.92,'skyd')
    # 雲の濃さ。青みが少ないほど雲
    cl=np.clip(1-(a[...,2:]-a[...,:1])*3.2,0,1)*sky
    e=grad([(0,'5b6aa5'),(.25,'b98aa0'),(.42,'f3a77c'),(.55,'ffd09a')]); ec=grad([(0,'d99a96'),(.3,'ffb489'),(.55,'ffdcae')])*(.45+.75*lum); e=e*(1-cl*.85)+ec*cl*.85
    d=np.hypot(x-w*.80,(y-h*.47)*1.1)[...,None]/w; e=e+np.array([1,.72,.38])*(.75*np.exp(-(d/.05)**2)+.35*np.exp(-d/.16)); land=a*c('d98f78')*1.05+np.array([.30,.15,.08])*np.exp(-d/.35); out(e*sky+land*(1-sky),'skye')
    n=grad([(0,'070d26'),(.3,'14204a'),(.55,'33457f')]); nc=grad([(0,'1d2850'),(.55,'4a5c94')])*(.5+.6*lum); n=n*(1-cl*.7)+nc*cl*.7
    R=np.random.default_rng(5); st=np.zeros((h,w),np.float32)
    for _ in range(330): px,py,b=R.integers(1,w-2),int(R.random()**1.3*h*.5),R.random()**2; st[py:py+2,px:px+2]=np.maximum(st[py:py+2,px:px+2],.35+.65*b)
    n=n+st[...,None]*(1-cl*.95); d=np.hypot(x-w*.88,y-h*.20)[...,None]; mo=np.clip((21-d)/1.5,0,1); n=n+np.array([.55,.62,.85])*.35*np.exp(-d/70); n=n*(1-mo)+np.array([1,.96,.84])*mo*(.88+.12*np.sin(x/6+y/9))[...,None]
    out(n*sky+a*c('4a5c98')*1.0*(1-sky),'skyn')
print('TOTAL',round(tot/1024),'KB')
