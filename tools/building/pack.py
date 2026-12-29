"""city.py の画像を半分に縮めて WebP にする。使い方: blender --background --factory-startup --python pack.py -- 元 出力 幅 昼の質 明かりの質 [一覧.png]"""
import bpy,sys,os,glob,math
import numpy as np
A=sys.argv[sys.argv.index('--')+1:]; S,O,W,Q,QL=A[0],A[1],int(A[2]),int(A[3]),int(A[4]); os.makedirs(O,exist_ok=True); tot=0; day={}
def load(f):
    i=bpy.data.images.load(f); w,h=i.size; a=np.empty(w*h*4,np.float32); i.pixels.foreach_get(a); bpy.data.images.remove(i); return a.reshape(h,w,4)
def area(a,w):
    """面積平均で縮小（にじみを防ぐため、透明度を掛けてから）"""
    def ax(a,n):
        m=a.shape[0]; c=np.concatenate([np.zeros((1,)+a.shape[1:]),np.cumsum(a,0,dtype=np.float64)]); e=np.linspace(0,m,n+1); k=np.minimum(e.astype(int),m-1); f=(e-k)[:,None,None]; v=c[k]*(1-f)+c[k+1]*f; return (v[1:]-v[:-1])*n/m
    a=a.copy(); a[...,:3]*=a[...,3:]; h=round(a.shape[0]*w/a.shape[1]); a=ax(a,h); a=ax(a.transpose(1,0,2),w).transpose(1,0,2); a[...,:3]/=np.maximum(a[...,3:],1e-4); return np.clip(a,0,1).astype(np.float32)
def save(a,f,q,alpha=True,fmt='WEBP'):
    h,w=a.shape[:2]; i=bpy.data.images.new('o',w,h,alpha=alpha); i.pixels.foreach_set(a.ravel()); i.file_format=fmt; i.save(filepath=f,quality=q); bpy.data.images.remove(i); return os.path.getsize(f)
for f in sorted(glob.glob(S+'/*.png')):
    n=os.path.basename(f)[:-4]; L=n.endswith('L'); a=area(load(f),W); b=save(a,f'{O}/{n}.webp',QL if L else Q,not L); tot+=b; day[n]=a; print(n,a.shape[1],a.shape[0],round(b/1024,1),'KB')
print('TOTAL',round(tot/1024),'KB')
if len(A)>5:
    ks=[k for k in day if not k.endswith('L')]; c=5; g=W; rows=[ks[i:i+c] for i in range(0,len(ks),c)]; out=[]
    for r in rows:
        H=max(day[k].shape[0] for k in r); row=np.full((H,g*c,4),(.62,.72,.8,1),np.float32)
        for j,k in enumerate(r): a=day[k]; h=a.shape[0]; al=a[...,3:]; row[:h,j*g:j*g+g,:3]=a[...,:3]*al+row[:h,j*g:j*g+g,:3]*(1-al)
        out.append(row)
    save(np.concatenate(out[::-1]),A[5],90,False,'PNG')
