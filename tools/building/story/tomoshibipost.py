"""tomoshibi.py の仕上げ。python tomoshibipost.py 出力先 [名前…]。透ける絵は色だけ整える"""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));exec(open(D+'/hdpost.py').read().split("if __name__")[0])
H=D+'/hd/';S=sys.argv[1]+'/';day=(1.16,.42,.93,(.92,1,1.1),(1.08,1.01,.92));nt=(1.14,.9,1.06,(.9,.97,1.1),(1.1,1.0,.9))
N_=dict(l0='st_ln0',l1='st_ln1',l2='st_ln2',l3='st_ln3',l4='st_ln4',bk='st_bk',s0='st_sf0',s1='st_sf1',w0='st_ow0',w1='st_ow1',ka='st_ka',kb='st_kb')
G.update(l0=day,l1=day,l2=day,l4=day,bk=day,l3=nt,s0=nt,s1=nt)
for k in sys.argv[2:] or N_:
    i=Image.open(f'{H}{k}raw.png')
    if k=='s0':  # 遠い灯りは、まん中が白く飛ぶので赤く戻す（星は青白いので変わらない）
        a=np.asarray(i.convert('RGB')).astype(float); w=np.clip((a[...,0]-a[...,2]-6)/40,0,1)[...,None]; i=Image.fromarray((a*(1-w*np.array([.0,.5,.62]))).astype('uint8'))
    if k in G: fin(i,k,N_[k]); f=f'{S}{N_[k]}.webp'; Image.open(f).convert('RGB').save(f,quality=82,method=6); continue
    a=np.asarray(i.convert('RGBA')).astype(float)/255;c,al=a[...,:3],a[...,3:];c=np.clip((c-.45)*1.1+.45,0,1);g=c.mean(-1,keepdims=True);c=g+(c-g)*1.12
    Image.fromarray((np.dstack([c,al]).clip(0,1)*255).astype('uint8'),'RGBA').save(f'{S}{N_[k]}.webp',quality=86,alpha_quality=90,method=6)
