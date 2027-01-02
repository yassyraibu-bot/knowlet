"""street.py の絵を縮めて WebP にし、まわりの地面（上から見た絵）も作る。写真の素材は使わない。
python street_pack.py street.pyの出力 street_tex.pyの出力 出力先   出力: f_名前.webp、f_名前L.webp、tg0〜tg5・tgm.webp（区画の地面）、gw4〜gw6.webp（街のまわり）、gdt.webp（草の細かい模様）、sdt.webp（水の模様）"""
import sys,os,glob
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
S,T,O=sys.argv[1:4]; only=sys.argv[4].split(',') if len(sys.argv)>4 else None
ISO=bool(os.environ.get('ISO')); PRE='' if ISO else 'f_' # ISO=1 は、家の前の飾りの、全体の街用の絵
K=np.sin(np.radians(28)); SIZE={'m8':72,**{f'm{i}':48 for i in(1,2,3,4,5,6,7,9)}}
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
tot=0
for f in sorted(glob.glob(S+'/*.png')):
    n=os.path.basename(f)[:-4]; L=n.endswith('L'); k=n[:-1] if L else n
    if only and k not in only: continue
    i=Image.open(f); W,H=i.size
    if k.startswith('tg'):
        a=np.asarray(i.convert('RGB')).astype(float)
        if k=='tg4': # 水路は道の内側に通し、外側には道の石を残す（道を歩く主人公が、水の上を通らないように）
            b=np.asarray(Image.open(f'{S}/tg0.png').convert('RGB')).astype(float); n=a.shape[0]; y,x=np.mgrid[0:n,0:n]; e=12-np.maximum(abs(x+.5-n/2),abs(y+.5-n/2))/n*24 # 端からの深さ（1区画=24）
            r=np.random.default_rng(4); q=G(r.standard_normal(a.shape[:2]),(3,9),mode='wrap'); q/=q.std(); w=np.array([52,150,196.])*(1+.07*q)[...,None]; w=w*(.72+.28*sm(0,.5,np.minimum(e-1.45,2.75-e)))[...,None]
            c=np.where((e<1.3)[...,None],b,np.where((e<2.9)[...,None],np.array([150,146,132.])*(1+.06*q)[...,None],a)); a=np.where(((e>1.45)&(e<2.75))[...,None],w,c)
        t=Image.fromarray(np.clip(a,0,255).astype('uint8')).resize((512,512),Image.LANCZOS); t.save(f'{O}/{k}.webp',quality=74,method=6)
        if k=='tg0': # 名所の2区画分の地面 tgm。道の幅は変えず、中の草だけを折り返して広げる
            m=np.r_[0:384,383:127:-1,128:512]; Image.fromarray(np.asarray(t)[m][:,m]).resize((800,800),Image.LANCZOS).save(f'{O}/tgm.webp',quality=70,method=6)
        continue
    w=1000 if k=='m8' else 840 if k in SIZE else 560; y,x=np.mgrid[0:H,0:W]; g=H-K*W # 地面のひし形の上の端
    edge=sm(0,.1*W,x)*sm(0,.1*W,W-1-x)*sm(g,g+.14*W*K,y)*sm(0,.07*W*K,H-1-y)
    if k[:2] in('yd','fi','mt','kb'):
        w=(480 if k[0]=='k' else 420 if k[0]=='f' else 300) if ISO else 800 if k[0]=='k' else 640 if k[0]=='f' else 480
        if L and k not in('yd2','yd8','fi3','kb2','kb3'): continue # 光るのは石灯り、灯りの飾り紐、色硝子の仕上げ、工事の灯りだけ
        if ISO: edge=sm(1,.72,abs(x-W/2)/(W/2)+abs(y-(H-W*.3215))/(W*.3215))
    if L:
        a=np.asarray(i.convert('RGB')).astype(float); D=Image.open(f'{S}/{k}.png').convert('RGBA'); d=np.asarray(D).astype(float); body=sm(.5,.95,d[...,3]/255)*(d[...,:3].max(2)>8); a*=np.maximum(body,edge)[...,None]*(.5 if k=='fi3' else 1) # 色硝子は、色が白く飛ばない明るさにする
        w=w//2; o=Image.fromarray(np.clip(a,0,255).astype('uint8')).resize((w,round(H*w/W)),Image.LANCZOS); o.save(f'{O}/{PRE}{n}.webp',quality=62,method=6)
    else:
        a=np.asarray(i.convert('RGBA')).astype(float); dark=a[...,:3].max(2)<9
        if k=='m3': a[...,3]*=~(dark&(a[...,3]>200))
        if k=='m3': # 岸の四角い土台は、手前を消して街の地面になじませる
            u=np.minimum(x,W-1-x)/W; v=y/H; a[...,3]*=1-sm(.80,.87,v)*(u<.17)*1. ; a[...,3]*=~((u>.085)&(u<.16)&(v>.825))
        al=a[...,3]/255; sh=dark&(al<.93); a[...,3]=np.where(sh,al*edge*.8,al)*255
        p=a.copy(); p[...,:3]*=p[...,3:]/255; p=np.stack([np.asarray(Image.fromarray(p[...,c].astype('float32')).resize((w,round(H*w/W)),Image.LANCZOS)) for c in range(4)],2); p[...,:3]/=np.maximum(p[...,3:]/255,1e-3)
        Image.fromarray(np.clip(p,0,255).astype('uint8')).save(f'{O}/{PRE}{n}.webp',quality=72,alpha_quality=55,method=6)
    tot+=os.path.getsize(f'{O}/{PRE}{n}.webp')
print('sprites',tot//1024,'KB')
if only: sys.exit()
r=np.random.default_rng(3)
def fb(sh,s,seed,o=4):
    q=np.random.default_rng(seed); a=0
    for k in range(o): z=G(q.standard_normal(sh),np.array(s)/2**k,mode='wrap'); a=a+z/z.std()*.6**k
    return a/a.std()
def det(n,out,gain):
    a=np.asarray(Image.open(f'{T}/{n}_diff_1k.jpg').convert('L').resize((512,512),Image.LANCZOS)).astype(float); a=a/G(a,60,mode='wrap'); Image.fromarray(np.clip(128+(a-1)*128*gain,0,255).astype('uint8')).save(f'{O}/{out}.webp',quality=70,method=6)
det('sparse_grass','gdt',1.5)
q=fb((512,512),(5,16),9,4); Image.fromarray(np.clip(128+q*26,0,255).astype('uint8')).save(f'{O}/sdt.webp',quality=70,method=6)
# 街のまわり。a は -6〜13、b は -6〜週+6。1区画を90に
P=90
for wk in(4,5,6):
    h,w=(wk+12)*P,19*P; b,a=np.mgrid[0:h,0:w]/P; a-=6; b-=6; n1=fb((h,w),70,wk); n2=fb((h,w),22,wk+9); j=.06*n2+.1*n1
    land=np.minimum(a+2.95,b+2.15) # 西と北は石の堤
    so=wk+3.05+j-np.clip(a-5.4,0,9)*.55; ea=np.where(b<wk-2.05+.5*j,20.,7.28+.4*j); beach=np.minimum(so-b,np.maximum(ea-a,(wk-2.05+.5*j)-b)) # 南と東の浜
    c=np.array([112,131,65.])*(1+.1*n1+.05*n2)[...,None]+np.array([4,2,-1.])*n1[...,None]
    d=np.minimum(land,beach); s=sm(.42,.3,beach+.05*n2)*(land>0); c=c*(1-s[...,None])+np.array([222,200,152.])*(1+.02*n2)[...,None]*s[...,None]
    sea=np.maximum(0,-d); q=np.exp(-sea/.9)[...,None]; wc=np.array([26,104,160.])*(1-q)+np.array([74,190,206.])*q; wc*=(1+.03*n1)[...,None]; foam=sm(.1,.02,abs(sea-.1-.03*n2))*(beach<0)*(land>0); wc=wc+(250-wc)*(foam*.75)[...,None]
    m=(d<0)[...,None]; c=np.where(m,wc,c)
    wl=(land<.2)&(land>-.02)&(beach>0); jn=np.minimum((a*4)%1,1-(a*4)%1)*np.where(b<-1.9,1,0)+np.minimum((b*4)%1,1-(b*4)%1)*np.where(b<-1.9,0,1); st=np.array([178,170,152.])*(1+.05*n2)[...,None]*np.clip(.55+jn*7,.55,1)[...,None]; c=np.where(wl[...,None],st,c); sh=sm(.5,.2,land)*(land>=.2)*(beach>0); c*=(1-.35*sh)[...,None]
    Image.fromarray(np.clip(c,0,255).astype('uint8')).save(f'{O}/gw{wk}.webp',quality=72,method=6)
print('OK')
