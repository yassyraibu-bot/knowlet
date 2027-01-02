"""歩く街（v163 から）の地面。月の街の背景 bg4t〜bg6t を幅2000に広げ、道の敷石と草の細かい模様を描き足す。外の素材は使わない。
pip install numpy pillow scipy ; python walk_bg.py 元の town 出力先   出力: wg4〜wg6.webp（1枚約10秒）。明かりの絵は bg4Lt〜bg6Lt をそのまま使う"""
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
I,O=sys.argv[1:3]; HV=.643; W=2000
def hsh(a,b): return (np.sin(a*12.9898+b*78.233)*43758.5453)%1
for wk in(4,5,6):
    im=Image.open(f'{I}/bg{wk}t.webp').convert('RGB'); H=round(im.height*W/im.width); a=np.asarray(im.resize((W,H),Image.LANCZOS))/255.
    hw=392/(7+wk); s=W/400*hw; X,Y=np.meshgrid(np.arange(W)+.5,np.arange(H)+.5)
    d=(X-4*W/400)/s-wk; t=Y/(HV*s)-12.5; q,k=(t+d)/2,(t-d)/2 # 区画の座標。整数の線が道の真ん中
    r=.143; near=lambda v:np.abs(v-np.round(v)); inn=(q>-r)&(q<7+r)&(k>-r)&(k<wk+r); road=inn&((near(q)<r)|(near(k)<r)); R=G(road.astype(float),1.1)[...,None]
    # 敷石。道に沿って1区画に14個並べ、1段ごとに半分ずらす
    n=14; u,v=q*n,k*n; rw=np.floor(v); uu=u+.5*(rw%2); cu=np.floor(uu); fu,fv=uu-cu,v-rw
    e=np.minimum(np.minimum(fu,1-fu),np.minimum(fv,1-fv)); joint=np.clip((.1-e)/.07,0,1); tone=.9+.2*hsh(cu,rw); lit=np.clip((.24-np.minimum(fu,fv))/.16,0,1)*(1-joint)*.05
    g=np.random.default_rng(wk); gr=G(g.normal(size=(H,W)),.9); gr/=gr.std(); base=np.stack([G(a[...,i],5) for i in range(3)],-1)
    st=base*(tone*(1-.3*joint)+lit+gr*.022)[...,None]
    # 草。縦に長い細かいむらを2段重ね、濃い所と薄い所を作る
    f=G(g.normal(size=(H,W)),(2.6,.8)); f/=f.std(); f2=G(g.normal(size=(H,W)),(5,2.2)); f2/=f2.std(); big=G(g.normal(size=(H,W)),26); big/=big.std()
    gm=np.clip((a[...,1]-np.maximum(a[...,0],a[...,2])-.015)/.05,0,1); gm=G(gm,1.2)*(1-R[...,0]); gs=1+(f*.055+f2*.035)*(1+.35*big)*gm
    o=a*(1-R)+st*R; o=o*np.clip(gs,.7,1.35)[...,None]
    # 道のふちに、短い草のかげ
    ed=np.clip(G(road.astype(float),3)*(1-road)*1.6,0,1)[...,None]*gm[...,None]; o*=1-.22*ed
    Image.fromarray((o.clip(0,1)*255).astype('uint8')).save(f'{O}/wg{wk}.webp',quality=72,method=6); print(wk,H)
