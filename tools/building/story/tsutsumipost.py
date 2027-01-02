"""泉の包み4枚の仕上げ（hdpost.py の続き）。水の底だけ、奥の青みと差しこむ光を足す"""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));src=open(D+'/hdpost.py').read().split("if __name__")[0]
exec(src);S=sys.argv[1]+'/'
G.update(w0=(1.2,.5,.9,(.84,1.02,1.1),(1.02,1.06,.98)),w1=(1.16,.45,.92,(.92,1,1.1),(1.08,1.01,.92)),w2=(1.16,.4,.92,(.92,1,1.1),(1.08,1.01,.92)),w3=(1.16,.4,.92,(.92,1,1.1),(1.08,1.01,.92)))
for k in ('w0','w1','w2','w3'):
    i=Image.open(f'{D}/hd/{k}raw.png').convert('RGB')
    if k=='w0':
        w,h=i.size;a=np.asarray(i).astype(float)/255;y,x=np.mgrid[0:h,0:w];u=(x/w)+(y/h)*.42
        b=sum(np.exp(-((u-c)/q)**2)*v for c,q,v in((.34,.035,.5),(.47,.06,.8),(.63,.03,.45),(.78,.07,.7),(.97,.045,.5)))*np.clip(1-y/h*1.5,0,1)**1.3
        dp=np.clip(1-y/h/.34,0,1)[...,None]**.9*.72;a=a*(1-dp)+np.array([.10,.40,.52])*dp;a=1-(1-a)*(1-b[...,None]*np.array([.30,.42,.40])*.8);i=Image.fromarray((a.clip(0,1)*255).astype('uint8'))
    fin(i,k,'st_tm'+k[1])
