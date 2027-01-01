"""play.py の絵の仕上げ。箱庭（hdpost.py）と同じ、光のにじみと色の対比。空と海はドットにする。
python playpost.py 元の絵のフォルダー 出力のフォルダー 名前...（fo_far など。出力は p_名前.webp）"""
import sys,os,math,numpy as np
from PIL import Image,ImageFilter
I,O=sys.argv[1:3]
SIZE=dict(wh_bg=(2480,1160),wh_wh=(1628,1628),wh_legB=(1144,1100),wh_legF=(1144,1100),wh_g0=(440,484),wh_g1=(440,484),wh_top=(2000,1250),lt_bgd=(2520,1372),lt_bgn=(2520,1372),lt_rk1=(832,442),lt_rk2=(832,442),lt_rk3=(832,442),lt_sha=(960,696),lt_shb=(960,696),lt_tow=(1020,1258),fo_far=(1950,1209),fo_fo=(1584,792),fo_nea=(1920,1080),bs_bg=(1800,1125),bs_clfL=(1428,1224),bs_clfR=(1428,1224),bs_towB=(510,1632),bs_towF=(510,1632),bs_girB=(468,312),bs_girF=(468,312),bs_barge=(988,520),cs_k=(1000,1000),cs_p=(450,900),cs_l0=(216,300),cs_l1=(216,300),ck_r=(2496,960),ck_1=(560,560),ck_2=(480,480),ck_3=(640,640),ck_b=(760,760),lb_p=(1080,2038),lb_w=(1800,1125))
#       対比 にじみ 明るさ 影の色 光の色 彩度
G=dict(fo=(1.14,.5,1.0,(.94,1,1.08),(1.08,1.02,.9),1.15),wh=(1.2,1.0,1.1,(.9,.96,1.16),(1.14,1,.84),1.1),lt=(1.16,.8,1.06,(.84,.96,1.2),(1.08,1.01,.9),1.15),bs=(1.18,.5,1.04,(.96,.92,1.16),(1.12,1,.88),1.15),cs=(1.18,.8,1.06,(.88,.94,1.18),(1.12,1,.86),1.15),ck=(1.16,.5,1.0,(.98,1,1),(1.12,1,.84),1.12),lb=(1.14,.6,1.0,(.96,.94,1.1),(1.1,1,.88),1.04))
hx=lambda c:np.array([[int(h[i:i+2],16)/255 for i in(0,2,4)] for h in c])
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.5
def sky(w,h,top,cols,cloud,dp=6,seed=3,cy=.5,moon=None):
    """ドットの空（hd.py の sky と同じ描き方）。top=空の下の端（画素）。下から上へ cols"""
    W,H=w//dp+1,max(2,int(top)//dp+2); g=np.random.default_rng(seed); C=hx(cols); t=np.linspace(0,1,H)[:,None]+g.normal(size=(H,W))*.004; q=np.clip(np.floor(t*22+np.tile(BAY,(H//4+1,W//4+1))[:H,:W]*.9)/22,0,1)*(len(C)-1); i=np.clip(q.astype(int),0,len(C)-2); f=(q-i)[...,None]; a=C[i]*(1-f)+C[i+1]*f
    if moon:
        mx,mz,mr,mc=moon; yy,xx=np.mgrid[0:H,0:W]; d=np.hypot(xx-mx*W,yy-mz*H); k=(np.clip(1-d/(mr*5),0,1)**2*.5)[...,None]; a=a*(1-k)+hx([mc])[0]*k; a[d<mr]=hx([mc])[0]
    P=hx(cloud)
    for _ in range(max(6,W*H//3000)):
        cx,cz=g.uniform(0,W),H*(cy+g.normal()*.18); ww=g.uniform(14,40)*min(1,H/110); L=sorted([(cx+g.normal()*ww*.5,cz+abs(g.normal())*ww*.1,g.uniform(.16,.34)*ww) for _ in range(11)],key=lambda b:-b[1])
        for bx,bz,br in L:
            for z in range(int(max(cz-2,bz-br)),int(bz+br)+1):
                for x in range(int(bx-br),int(bx+br)+1):
                    if 0<=z<H and 0<=x<W and math.hypot(x-bx,(z-bz)*1.15)<br: l=((z-bz)+(x-bx)*.35)/br+g.normal()*.12; a[z,x]=P[0 if l>.35 else 1 if l>-.25 else 2]
    m=Image.fromarray((a[::-1].clip(0,1)*255).astype('uint8')).resize((W*dp,H*dp),Image.NEAREST); o=Image.new('RGB',(w,h),tuple(int(v*255) for v in C[0])); o.paste(m,(0,int(top)-H*dp)); return o
def dotsea(a,y0,dp=6):
    """海を横長のドットにする"""
    h,w=a.shape[:2]; b=a[y0:]; H=(h-y0)//dp*dp; im=Image.fromarray((b.clip(0,1)*255).astype('uint8')); s=im.resize((w//(dp*2),(h-y0)//dp),Image.BOX); v=np.asarray(s).astype(float)/255; l=v.max(-1,keepdims=True); v=v*np.where(l>.55,(.55+(l-.55)*.5)/np.maximum(l,.01),1); n=np.tile(BAY,(v.shape[0]//4+1,v.shape[1]//4+1))[:v.shape[0],:v.shape[1],None]; v=(np.round(v*26+n*.8)/26).clip(0,1); return np.concatenate([a[:y0],np.asarray(Image.fromarray((v*255).astype('uint8')).resize((w,h-y0),Image.NEAREST)).astype(float)/255])
def fin(k):
    g=k[:2]; ct,bl,br,sh,hl,sa=G[g]; im=Image.open(f'{I}/{k}.png').convert('RGBA'); sz=SIZE.get(k) or im.size
    if im.size!=sz: im=im.resize(sz,Image.LANCZOS)
    w,h=im.size; A=np.asarray(im).astype(float)/255; a,al=A[...,:3],A[...,3:]
    if g=='lt' and 'bg' in k or k=='bs_bg': a=dotsea(a,int(h*(.452 if g=='lt' else .487)),6 if g=='lt' else 4)
    S=None
    if k in('fo_far','fo_nea'): S=sky(w,h,h*(.77 if k=='fo_far' else .5),('b4d6e6','84bce2','5a9cd8','3f84cc','3372ba'),('f2f2ee','d2e0ec','a2c0dc'),5 if k=='fo_far' else 8,cy=.26 if k=='fo_far' else .5)
    if k=='bs_bg': S=sky(w,h,h*.48,('ffd08a','ffa866','f07e5e','b0587a','5f4a86','3c3c72'),('ffd9a0','e88a6a','9a5a7e'),4,cy=.42,moon=(.22,.14,13,'fff0c4'))
    if S is not None: a=a*al+np.asarray(S)/255.*(1-al); al=np.ones_like(al)
    p=Image.fromarray((a.clip(0,1)*255).astype('uint8')).filter(ImageFilter.UnsharpMask(1.2,50,2)); a=np.asarray(p).astype(float)/255; u=a*al; l=u.max(-1,keepdims=True); hi=Image.fromarray((u*np.clip((l-.7)/.3,0,1)**1.3*255).astype('uint8')); f=max(w,h)
    for r,s in((f/160,.5),(f/50,.4),(f/18,.28)): a=1-(1-a)*(1-np.asarray(hi.filter(ImageFilter.GaussianBlur(r))).astype(float)/255*s*bl)
    a=np.clip(((a*br)-.4)*ct+.4,0,1); m=a.mean(-1,keepdims=True); a=m+(a-m)*sa; t=np.clip(m*1.5-.2,0,1); a=a*(np.array(sh)*(1-t)+np.array(hl)*t)
    o=(np.dstack([a,al]).clip(0,1)*255).astype('uint8'); im=Image.fromarray(o if al.min()<1 else o[...,:3]); n=f'{O}/p_{k}.webp'; im.save(n,quality=(70 if g=="lb" else 78) if max(w,h)>1000 else 86,method=6,alpha_quality=90); print(n,im.size,os.path.getsize(n)//1024,'KB')
if __name__=='__main__':
    for k in sys.argv[3:]:
        if k!='cs_sky': fin(k); continue
        # 城の空。日が沈んだあとの、すみれ色
        a=np.asarray(sky(1500,620,620,('e89a7a','c07088','7a5698','40407e','242a60'),('e8a8a0','a8689a','5a4a88'),4,cy=.42)).copy(); g=np.random.default_rng(4)
        for _ in range(110): x,y=g.integers(375)*4,int(g.random()**1.6*80)*4; a[y:y+4,x:x+4]=a[y:y+4,x:x+4]*.4+np.array([225,230,255])*.6*(.4+.6*g.random())
        Image.fromarray(a).save(f'{O}/p_cs_sky.webp',quality=86,method=6)
