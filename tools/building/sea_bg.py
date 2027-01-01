"""街の背景を、海に囲まれた土地にする（v153 から）。celt_bg.py の絵（bg4 bg5 bg6 bgw とその明かり、空3枚）を読み、
奥の森と谷の霧を海に、海ぎわを石の堤と砂浜に描き替える。外の素材は使わない。
pip install bpy numpy pillow scipy ; python sea_bg.py 元の town 出力先   出力: 名前の最後に t を付けた webp（v155 から。1日と泉の側まで海を入れた）"""
import sys,os,math
import numpy as np
from PIL import Image,ImageFilter
from scipy.ndimage import gaussian_filter as G,distance_transform_edt as EDT,zoom,label
import bpy
from mathutils import Vector,noise as N
I,O=sys.argv[1:3]; HV=.643; U=24.; hx=lambda c:np.array([int(c[i:i+2],16)/255 for i in(0,2,4)])
fb=lambda x,y,s,o=4,sd=0:N.fractal(Vector((x/s+sd,y/s-sd,sd*1.7)),1,2,o)
def field(f,W,H,st=6):
    """ゆっくり変わる値を、粗く計算してから広げる"""
    a=np.array([[f(x*st,y*st) for x in range(W//st+2)] for y in range(H//st+2)]); return zoom(a,st,order=1)[:H,:W]
ss=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
def water(d,y,seed=3):
    """海。d=岸からの遠さ（画素） 浅い所は明るい青緑、沖は青"""
    H,W=d.shape; g=np.random.default_rng(seed); c=[hx(h) for h in('a8ece0','5fcfd2','35a9c6','2386b4','1c6fa4')]; t=np.clip(d/np.array(330.),0,1)**.7*4; i=np.clip(t.astype(int),0,3); f=(t-i)[...,None]; C=np.array(c); w=C[i]*(1-f)+C[i+1]*f
    n=G(g.normal(size=(H,W)),(2.2,9)); n/=n.std(); w=w+(n*.018)[...,None]; m=G(g.normal(size=(H,W)),(22,60)); m/=m.std(); w*=1+.045*m[...,None]
    gl=G(g.normal(size=(H,W)),(.8,4)); gl/=gl.std(); w+=(np.clip(gl-2.1,0,1.2)*.38*(.5+.5*ss(20,120,d)))[...,None]; return w
def boat(im,x,y,k=1):
    from PIL import ImageDraw
    q=im.crop((x-40,y-60,x+40,y+20)).resize((320,320),Image.LANCZOS); D=ImageDraw.Draw(q); p=lambda a:[(160+u*4*k,240+v*4*k) for u,v in a]
    D.ellipse(p([(-15,1),(17,8)]),fill=(28,110,150)); D.polygon(p([(-13,0),(14,0),(9,6),(-9,6)]),fill=(122,78,46)); D.polygon(p([(-13,0),(14,0),(13,2),(-12,2)]),fill=(168,112,68)); D.line(p([(0,0),(0,-34)]),fill=(92,62,40),width=5); D.polygon(p([(2,-33),(2,-5),(17,-6)]),fill=(252,246,232)); D.polygon(p([(-2,-29),(-2,-5),(-11,-5)]),fill=(214,120,84))
    im.paste(q.resize((80,80),Image.LANCZOS),(x-40,y-60))
def bg(nm):
    im=Image.open(f'{I}/{nm}.webp').convert('RGB'); W,H=im.size; a=np.asarray(im)/255.; big=nm!='bgw'; wk=int(nm[2]) if big else 0
    x0,x1,y0=(-wk-4/(392/(7+wk)),7+4/(392/(7+wk)),-12.5) if big else (-1.143,13.143,-6.5); s=W/(x1-x0)
    qk=lambda x,y:((y/(HV*s)+y0+x/s+x0)/2,(y/(HV*s)+y0-x/s-x0)/2)
    def front(x,y): # 手前の海岸。celt_bg.py の shore と同じ式
        q,k=qk(x,y); w=fb(q*U,k*U,60,4,3)*.55
        if big: return max(min(q-7.05,k-(wk-2.05)),min(q-8.05,k-wk+1),(q-8.2)*.75+(k-wk-1.6)*.9)+w*(0 if 6.9<q<10.2 and wk-2.1<k<wk+2.1 else 1)
        return -(q+k+.62)*.8+w*.3 # 今週の街は、奥いっぱいを海にする
    def back(x,y): # 奥の海岸。名所の立つ所（keep）の外側
        q,k=qk(x,y); w=fb(q*U,k*U,70,3,9)*.5
        return -min(q+3.0,k+2.2,9)+w*.12 if big else -9 # 1日と泉のすぐ裏まで海
    F=field(front,W,H); B=field(back,W,H); sea=(F>.03)|(B>0); lb,n=label(sea); sz=np.bincount(lb.ravel()); sea&=sz[lb]>W*12
    near=EDT(~sea); d=EDT(sea)
    # 霧を薄くして、草地を明るくする
    land=a.copy(); wet=(G(((a[...,2]>a[...,1]*1.06)&(a[...,2]>a[...,0]*1.25)).astype(float),3)>.12)&big&((np.arange(H)[:,None]<H*.55)|(F>-.7)) # 谷川の残りは草地に、船着き場のすきまは砂にする
    Y_=np.arange(H)[:,None]<H*.55; wg=G(np.where(wet,1.,0.),2)[...,None]; gn=G(np.random.default_rng(8).normal(size=(H,W)),16); gn/=gn.std(); land=land*(1-wg)+np.where(Y_[...,None],hx('7c9656')*(1+.05*gn)[...,None],hx('d9cba6'))*wg
    hz=np.clip((land.min(-1)-.42)/.35,0,1)*np.clip(1-(land.max(-1)-land.min(-1))/.14,0,1); hz=G(hz,14)*(G(land.std(-1),6)<.09)*(near>46); gr=hx('7f9a58'); land=land*(1-.5*hz[...,None])+gr*(.5*hz[...,None]); land=np.clip((land-.5)*1.06+.53,0,1); m=land.mean(-1,keepdims=True); land=m+(land-m)*1.12
    # 砂浜（手前）
    g=np.random.default_rng(5); sn=G(g.normal(size=(H,W)),1.1); sn/=sn.std(); nF=EDT(~(sea&(F>.03))); quay=field(lambda x,y:(lambda q,k:1. if big and -.1<q<7.08 and -.1<k<wk+.08 else 0.)(*qk(x,y)),W,H,3)
    b=ss(*((40,20) if big else (26,14)),nF+6*G(g.normal(size=(H,W)),9)*9)*(1-np.clip(quay,0,1)); sand=hx('f2e2bd')+(sn*.022)[...,None]; sand=sand*(1-.16*ss(9,0,nF))[...,None]; land=land*(1-b[...,None])+sand*b[...,None]
    o=np.where(sea[...,None],water(d,None),land); al=G(sea.astype(float),.8)[...,None]; o=water(d,None)*al+land*(1-al)
    foam=np.exp(-((d-5-2*np.sin(np.arange(W)/23.)[None])/2.2)**2)*.85+np.exp(-((d-17-4*np.sin(np.arange(W)/31.+1)[None])/2.)**2)*.4; foam*=sea; o=o*(1-foam[...,None])+foam[...,None]
    if big: # 奥の石の堤。上の面と、こちらを向いた石積み
        w=.17*s; h=15; db=EDT(B>0)-EDT(B<=0); band=np.abs(db+w/2)<w/2; top=np.zeros((H,W),bool); top[:-h]=band[h:]; hit=np.full((H,W),99); 
        for j in range(h-1,-1,-1): z=np.zeros((H,W),bool); z[:H-j]=band[j:]; hit[z]=j
        face=(hit<99)&~top; X,Y=np.meshgrid(np.arange(W),np.arange(H)); r=hit//5; br=((X+r*9)//18); rn=(np.sin(br*12.9+r*78.2)*43758.5)%1; st=hx('a89f8c')*(.82+.3*rn)[...,None]; st[((X+r*9)%18<1)|(hit%5==0)]*=.72
        sh=np.zeros((H,W)); sh[6:]=(hit<99)[:-6]; sh=G(sh,4)*~sea; o*=(1-.3*sh)[...,None]
        tn=(np.sin(((X+Y)//14)*3.7)*437.5)%1; tp=hx('e2d8c0')*(.92+.12*tn)[...,None]; tp[(X+Y)%14<1]*=.86
        fa=G(face.astype(float),.5)[...,None]; ta=G(top.astype(float),.5)[...,None]; o=o*(1-fa)+st*fa; o=o*(1-ta)+tp*ta
    im=Image.fromarray((o.clip(0,1)*255).astype('uint8'))
    sc=s/98
    if big: [boat(im,int(W*u),int(v),k) for u,v,k in((.2,H*.085,.8),(.72,H*.05,.6),(.9,H*.965,1))]
    else: boat(im,int(W*.62),int(H*.2),.9)
    im.save(f'{O}/{nm}t.webp',quality=80,method=6); L=Image.open(f'{I}/{nm}L.webp').convert('RGB'); k=Image.fromarray(((~sea|(d<3))*255).astype('uint8')).resize(L.size).filter(ImageFilter.GaussianBlur(2)); l=np.asarray(L)*(np.asarray(k)/255.)[...,None]; Image.fromarray(l.astype('uint8')).save(f'{O}/{nm}Lt.webp',quality=80,method=6)
def sky(t):
    """山を、水平線まで続く海に替える"""
    a=np.asarray(Image.open(f'{I}/sky{t}.webp').convert('RGB'))/255.; H,W=a.shape[:2]; hz=int(H*.535); g=np.random.default_rng(2); y=np.linspace(0,1,H-hz)[:,None]
    c={'d':('bfe2ea','58b9d4','2a8fbe'),'e':('f0b48c','a87a92','4a5688'),'n':('2c4274','17295a','0c1740')}[t]; c=[hx(v) for v in c]; f=ss(0,.18,y)[...,None]; e=ss(.1,1,y)[...,None]; w=(c[0]*(1-f)+c[1]*f)*(1-e)+c[2]*e; w=np.repeat(w,W,1)
    n=np.zeros((H-hz,W))
    for i in range(6): a0,a1=int((H-hz)*(i/6)**1.7),int((H-hz)*((i+1)/6)**1.7); q=G(g.normal(size=(H-hz,W)),(.5+i*.5,4+i*6)); n[a0:a1]=(q/q.std())[a0:a1]
    w+=(np.clip(n-1.1,0,1.5)*.13)[...,None]*hx({'d':'ffffff','e':'ffd8a8','n':'9fb8f0'}[t]); s=a.copy()
    if t=='d': m=s.mean(-1,keepdims=True); s=np.clip(m+(s-m)*1.5,0,1)**.86*np.array((.97,1.02,1.06)) # 晴れた空
    k=int(H*.045); m=s[hz-k*2:hz-k].mean((0,1)); u=ss(0,1,np.linspace(0,1,k))[:,None,None]; s[hz-k:hz]=s[hz-k:hz]*(1-u)+(m*.5+c[0]*.5)*u; s[hz:]=w; Image.fromarray((s.clip(0,1)*255).astype('uint8')).save(f'{O}/sky{t}s.webp',quality=82,method=6)
for n in (sys.argv[3].split(',') if len(sys.argv)>3 else ['bg4','bg5','bg6','bgw','d','e','n']): (sky if len(n)==1 else bg)(n); print(n)
