"""街を近くで歩くとき（v164 から）の建物の、表面の模様を計算で作る。写真の素材は使わない。
python street_tex.py 出力先   出力: celt.py が読む名前の _diff _nor_gl _rough の jpg（幅1024、上下左右がつながる）"""
import sys,os
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as GF
from scipy.spatial import cKDTree
O=sys.argv[1]; os.makedirs(O,exist_ok=True); N=1024; rg=np.random.default_rng(7)
Y,X=np.mgrid[0:N,0:N]/N
def fbm(s,seed=0,oct=5,ax=(1,1)):
    r=np.random.default_rng(seed); a=np.zeros((N,N)); k=1
    for i in range(oct):
        q=GF(r.standard_normal((N,N)),(s*ax[0]/2**i,s*ax[1]/2**i),mode='wrap'); a+=q/q.std()*k; k*=.55
    return a/a.std()
def warp(a,s,amp,seed):
    dx,dy=fbm(s,seed,2)*amp,fbm(s,seed+1,2)*amp; return a[(np.arange(N)[:,None]+dy.astype(int))%N,(np.arange(N)[None]+dx.astype(int))%N]
def cells(n,jit=.5,asp=1.,seed=1):
    """石積み。1つずつの番号と、ふちまでの距離"""
    r=np.random.default_rng(seed); ny=n; nx=max(2,round(n/asp)); p=[]
    for j in range(ny):
        for i in range(nx): p.append(((i+.5*(j%2)+.5+r.uniform(-jit,jit)*.5)/nx%1,(j+.5+r.uniform(-jit,jit)*.35)/ny%1))
    p=np.array(p); q=np.concatenate([p+[a,b] for a in(-1,0,1) for b in(-1,0,1)]); sx=1/asp; t=cKDTree(q*[sx,1]); d,i=t.query(np.stack([X.ravel()*sx,Y.ravel()],1),k=2); i0=i[:,0]%len(p); return i0.reshape(N,N),((d[:,1]-d[:,0])*ny).reshape(N,N),len(p)
def bricks(rows,cols,jit=.25,seed=2,g=.05):
    r=np.random.default_rng(seed); id_=np.zeros((N,N),int); e=np.zeros((N,N)); k=0
    for j in range(rows):
        m=(Y*rows).astype(int)==j; c=np.sort((np.arange(cols)+.5*(j%2)+r.uniform(-jit,jit,cols))/cols%1); x=X[m]; i=np.searchsorted(c,x)%cols; a=c[i-1]; w=(c[i]-a)%1; u=(x-a)%1; fy=Y[m]*rows-j; id_[m]=k+i; e[m]=np.minimum(np.minimum(u,w-u)*rows,np.minimum(fy,1-fy)); k+=cols
    return id_,e,k
def out(n,col,h,rough,st=3):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*st; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*st; z=1/np.sqrt(dx*dx+dy*dy+1); nm=np.stack([-dx*z,dy*z,z],2)*.5+.5
    for k,a in(('diff',np.clip(col,0,255)),('nor_gl',nm*255),('rough',np.repeat(np.clip(rough,0,1)[...,None],3,2)*255)): Image.fromarray(a.astype('uint8')).save(f'{O}/{n}_{k}_1k.jpg',quality=93)
C=lambda *c:np.array(c,float)
def stone(n,base,ids,e,k,seed,gap=.1,var=.16,mort=.45,st=5,moss=0,rnd=.35):
    r=np.random.default_rng(seed); v=1+r.normal(0,var,k)[ids]; hue=r.normal(0,.03,(k,3))[ids]; f=fbm(14,seed+5); g=fbm(3,seed+6,2); m=np.clip((e-gap*.4)/gap,0,1); dome=np.clip(e/rnd,0,1)**.5
    c=base*(v*(1+.07*f+.05*g))[...,None]*(1+hue); c=c*(mort+(1-mort)*m)[...,None]; edge=np.clip(1-abs(e-gap*1.9)/gap,0,1); c*=(1+.12*edge)[...,None]
    if moss: q=np.clip((fbm(40,seed+9)+.5*fbm(8,seed+10)-.35)*.8+(1-m)*.5,0,1)*moss; c=c*(1-q[...,None])+C(70,84,40)*(1+.16*g)[...,None]*q[...,None]
    h=dome*6*(1+r.normal(0,.3,k)[ids]*.5)*m+f*.5+g*.35; out(n,c,h,.82+.08*g,st*.22)
i,e,k=cells(9,.75,1.6,3); stone('stone_wall_04',C(122,115,103),i,e,k,3,.11,.17,.5)
i,e,k=bricks(8,5,.22,4); stone('medieval_blocks_05',C(140,126,106),i,e,k,4,.07,.1,.55,4)
i,e,k=cells(9,.7,1.15,5); stone('mossy_cobblestone',C(124,121,108),i,e,k,5,.12,.15,.5,5,.35)
i,e,k=cells(4,.9,1.2,6); f=fbm(60,61); stone('mossy_rock',C(112,112,98),i,e,k,6,.03,.07,.8,7,.55,.9)
i,e,k=bricks(14,9,.12,8); u=(Y*14)%1; r=np.random.default_rng(8); v=1+r.normal(0,.12,k)[i]; m=np.clip(e/.05,0,1); f=fbm(10,81,4,(2,.7)); c=C(112,114,118)*(v*(1+.07*f)*(.55+.45*m)*(.82+.25*u))[...,None]*(1+r.normal(0,.03,(k,3))[i]); out('roof_slates_03',c,u*7*m+f*.35,.6+.08*f,.9)
f=fbm(22,91,5,(1,.06)); g=fbm(5,92,3,(1,.12)); q=(X*5)%1; p=np.clip(np.minimum(q,1-q)/.03,0,1); v=1+rg.normal(0,.1,5)[(X*5).astype(int)]; c=C(112,84,60)*(v*(1+.14*f+.1*g)*(.35+.65*p))[...,None]; out('medieval_wood',c,f*1.1+g*.8+p*4,.75+.05*g,.8)
g=fbm(2.2,101,3,(7,.5)); f=fbm(30,102); c=C(134,116,86)*(1+.2*g+.07*f)[...,None]; out('reed_roof_04',c,g*1.6+f*.5,.9+0*g,1)
f=fbm(50,111); g=fbm(3,112,3); c=C(206,199,186)*(1+.025*f+.02*g)[...,None]; out('white_plaster_02',c,f*.8+g*.5,.85+0*g,.5); out('beige_wall_001',c*C(.95,.9,.8),f*.8+g*.5,.85+0*g,.5); out('concrete_wall_003',c*.75,f+g*.7,.85+0*g,.7)
g=fbm(2.4,121,3,(2.2,.7)); f=fbm(45,122); c=C(92,98,50)*(1+.24*g+.12*f)[...,None]*(1+np.stack([f*.05,0*f,0*f],2)); out('sparse_grass',c,g*1.5,.95+0*g,.9)
i,e,k=bricks(6,6,.05,13); stone('large_square_pattern_01',C(170,162,150),i,e,k,13,.05,.05,.6,3); stone('large_sandstone_blocks',C(150,134,108),i,e,k,14,.05,.07,.6,3); stone('marble_01',C(215,210,200),i,e,k,15,.02,.03,.9,1); stone('grey_roof_tiles_02',C(110,110,112),i,e,k,16,.05,.08,.6,3)
