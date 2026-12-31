"""水の上の名所を、背景の水になじませる。灯台は島のまわりの波の外で、橋は区画の縁で切る"""
import sys,json; A=sys.argv[sys.argv.index('--')+1:]; T=A[0]; sys.argv=['x','--',T+'/none',T+'/tmpx','10','80','60']; exec(open(T+'/pack.py',encoding='utf8').read())
for n in('m7','m3'):
    for s in('','L'):
        a=load(f'{T}/t48/{n}{s}.png')[::-1].copy(); h,w=a.shape[:2]; cy=json.load(open(f'{T}/t48/{n}.json'))['base']*h; y,x=np.mgrid[0:h,0:w]; X=(x-w/2)/(w/2); Y=(y-cy)/(w/2*.643)
        if n=='m7': k=np.clip((20.9-33.94*np.hypot(X,Y+1.414/33.94))/.7,0,1); k=np.where((y<cy)&(abs(x-w/2)<w*.2),1,k)
        else: k=np.clip((1-abs(X)-abs(Y)-.012)/.008,0,1); k=np.where((y<cy)|(a[...,2]<a[...,0]*1.4) if not s else y<cy,1,k)
        if s: a[...,:3]*=k[...,None]; a[...,3]=1
        else: a[...,3]*=k
        save(area(a[::-1],640),f'{T}/town/{n}{s}.webp',60 if s else 80,not s)
